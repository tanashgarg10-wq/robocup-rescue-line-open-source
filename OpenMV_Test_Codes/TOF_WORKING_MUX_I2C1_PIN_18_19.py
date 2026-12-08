from machine import Pin, I2C
import time
from vl53l1x import VL53L1X

# =========================
# I2C SETUP
# =========================
i2c = I2C(0, sda=Pin(16), scl=Pin(17), freq=100000)

MUX_ADDR = 0x70
TOF_ADDR = 0x29
TOF_CHANNEL = 0


# =========================
# MUX FUNCTIONS
# =========================
def mux_off():
    i2c.writeto(MUX_ADDR, b'\x00')
    time.sleep_ms(100)


def mux_select(channel):
    if channel < 0 or channel > 7:
        raise ValueError("MUX channel must be 0 to 7")

    i2c.writeto(MUX_ADDR, bytes([1 << channel]))
    time.sleep_ms(100)


def safe_scan():
    try:
        return i2c.scan()
    except OSError as e:
        print("I2C scan error:", e)
        return []


# =========================
# START
# =========================
print("\n===== VL53L1X MUX TEST =====")

time.sleep_ms(500)

print("Turning all mux channels OFF...")
mux_off()

print("Scanning main bus with mux OFF...")
devices = safe_scan()
print("Main bus:", [hex(d) for d in devices])

if MUX_ADDR not in devices:
    raise RuntimeError("MUX 0x70 not found. Check power/SDA/SCL/GND.")

if TOF_ADDR in devices:
    print("WARNING: TOF visible even when mux is OFF.")
    print("This means mux channel was not actually isolated or TOF is connected directly.")

print("\nSelecting mux channel", TOF_CHANNEL)
mux_select(TOF_CHANNEL)

print("Scanning selected channel...")
devices = safe_scan()
print("Selected channel devices:", [hex(d) for d in devices])

if TOF_ADDR not in devices:
    raise RuntimeError("TOF 0x29 not found on selected mux channel.")

print("\nTesting model ID...")
model_id = i2c.readfrom_mem(TOF_ADDR, 0x010F, 2, addrsize=16)
model_id_value = (model_id[0] << 8) | model_id[1]
print("Model ID:", hex(model_id_value))

if model_id_value != 0xEACC:
    raise RuntimeError("Wrong model ID. Sensor may not be VL53L1X.")

time.sleep_ms(500)

print("\nInitializing VL53L1X...")
tof = VL53L1X(i2c, address=TOF_ADDR)

print("VL53L1X initialized successfully.")
print("Reading distance...\n")


# =========================
# MAIN LOOP
# =========================
while True:
    mux_select(TOF_CHANNEL)

    try:
        distance = tof.read()
        print("Distance:", distance, "mm")

    except OSError as e:
        print("Read error:", e)

    time.sleep_ms(200)