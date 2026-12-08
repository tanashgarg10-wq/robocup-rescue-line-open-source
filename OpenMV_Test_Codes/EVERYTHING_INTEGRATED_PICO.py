import machine, neopixel
from machine import Pin, I2C, UART
from bno055 import BNO055
from vl53l1x import VL53L1X
import time

NUM_LEDS1 = 14
NUM_LEDS2 = 14
NUM_LEDS3 = 5

pin1 = machine.Pin(15, machine.Pin.OUT)
pin2 = machine.Pin(14, machine.Pin.OUT)
pin3 = machine.Pin(2, machine.Pin.OUT)

np1 = neopixel.NeoPixel(pin1, NUM_LEDS1)
np2 = neopixel.NeoPixel(pin2, NUM_LEDS2)
np3 = neopixel.NeoPixel(pin3, NUM_LEDS3)

col = (255, 255, 255)

for i in range(NUM_LEDS1):
    np1[i] = col
for i in range(NUM_LEDS2):
    np2[i] = col
for i in range(NUM_LEDS3):
    np3[i] = col

np1.write()
np2.write()
np3.write()


uart = UART(1, baudrate=115200, tx=Pin(4), rx=Pin(5))


# Gyro on GP16 / GP17
i2c_gyro = I2C(0, sda=Pin(16), scl=Pin(17), freq=400000)

# MUX + TOF on GP18 / GP19
i2c_mux = I2C(1, sda=Pin(18), scl=Pin(19), freq=400000)


MUX_ADDR = 0x70
BNO_ADDR = 0x28
TOF_ADDR = 0x29

F_TOF_CH = 0   # Front TOF
S_TOF_CH = 1   # Side/Left TOF


def select_mux_channel(channel):
    if channel < 0 or channel > 7:
        raise ValueError("MUX channel must be 0 to 7")

    i2c_mux.writeto(MUX_ADDR, bytes([1 << channel]))
    time.sleep_ms(10)


def scan_mux_channel(channel):
    select_mux_channel(channel)
    devices = i2c_mux.scan()
    print("MUX channel", channel, "devices:", [hex(d) for d in devices])

    if TOF_ADDR not in devices:
        raise RuntimeError("TOF not found on MUX channel " + str(channel))


print("GYRO I2C scan:", [hex(x) for x in i2c_gyro.scan()])
print("MUX I2C scan:", [hex(x) for x in i2c_mux.scan()])


if BNO_ADDR not in i2c_gyro.scan() and 0x29 not in i2c_gyro.scan():
    print("ERROR: BNO055 not detected on GP16/GP17")
    while True:
        time.sleep(1)

if MUX_ADDR not in i2c_mux.scan():
    print("ERROR: TCA9548A MUX not detected on GP18/GP19")
    while True:
        time.sleep(1)


bno = BNO055(i2c_gyro)
led = Pin("LED", Pin.OUT)

led.high()
print("Keep robot still...")
time.sleep(2)

heading, roll_zero, pitch_zero = bno.euler()

print("BNO zero calibrated")
led.low()
time.sleep(0.5)

led.high()
time.sleep(1)

scan_mux_channel(F_TOF_CH)
scan_mux_channel(S_TOF_CH)

print("Initializing F_TOF...")
select_mux_channel(F_TOF_CH)
F_TOF = VL53L1X(i2c_mux, address=TOF_ADDR)
led.low()
time.sleep(0.5)

led.high()
time.sleep(1)
print("Initializing S_TOF...")
select_mux_channel(S_TOF_CH)
S_TOF = VL53L1X(i2c_mux, address=TOF_ADDR)

print("Both TOFs ready!")

led.low()



while True:
    heading, roll, pitch = bno.euler()

    roll_rel = round(roll - roll_zero)
    pitch_rel = round(pitch - pitch_zero)

    select_mux_channel(F_TOF_CH)
    F_TOF_distance = F_TOF.read()

    select_mux_channel(S_TOF_CH)
    S_TOF_distance = S_TOF.read()

    uart.write(
        str(roll_rel) + "." +
        str(pitch_rel) + "." +
        str(F_TOF_distance) + "." +
        str(S_TOF_distance) + ","
    )

    #print("t1: ", F_TOF_distance, "t2: ", S_TOF_distance, "R: ", roll_rel, "P: ", pitch_rel)


    if roll_rel < -20 or F_TOF_distance < 100:
        led.high()
    else:
        led.low()

    #time.sleep_ms(50)

