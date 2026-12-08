import time
from machine import Pin, I2C

# ==========================================
# TCS34725 NATIVE DRIVER CLASS
# ==========================================
TCS34725_ADDR = 0x29
TCS34725_COMMAND_BIT = 0x80

# Hardware Registers
REG_ENABLE = 0x00
REG_ATIME = 0x01
REG_CONTROL = 0x0F
REG_CDATA = 0x14  # Clear channel data memory address start

class TCS34725:
    def __init__(self, i2c, address=TCS34725_ADDR):
        self.i2c = i2c
        self.address = address
        
        # Scan the physical I2C bus line to verify connection
        devices = self.i2c.scan()
        if self.address not in devices:
            raise RuntimeError(f"TCS34725 sensor not found on the I2C bus at address 0x{self.address:02x}")
            
        # Integration Time configuration: 0xFF = 2.4ms (Max sensor data count = 1024)
        self._write_register(REG_ATIME, 0xFF)
        
        # Gain Configuration: 0x00 = 1x Gain multiplier
        self._write_register(REG_CONTROL, 0x00)
        
        # System Power-up: Set Power ON (0x01) and internal ADC ON (0x02)
        self._write_register(REG_ENABLE, 0x01 | 0x02)
        time.sleep_ms(5)  # Wait for the ADC processing engines to settle safely

    def _write_register(self, reg, value):
        """Helper to write data into a specific internal register."""
        self.i2c.writeto_mem(self.address, reg | TCS34725_COMMAND_BIT, bytes([value]))

    def _read_register_word(self, reg):
        """Helper to read 2 consecutive bytes as a single 16-bit word."""
        data = self.i2c.readfrom_mem(self.address, reg | TCS34725_COMMAND_BIT, 2)
        return data[0] | (data[1] << 8)

    def read_raw(self):
        """Fetches raw 16-bit photon data arrays from the sensor hardware."""
        c = self._read_register_word(REG_CDATA)
        r = self._read_register_word(REG_CDATA + 2)
        g = self._read_register_word(REG_CDATA + 4)
        b = self._read_register_word(REG_CDATA + 6)
        return c, r, g, b

    def read_rgb(self):
        """Normalizes and translates the light frequencies to standard 8-bit RGB (0-255)."""
        c, r, g, b = self.read_raw()
        
        # Prevent division by zero errors if the sensor is in complete darkness
        if c == 0:
            return 0, 0, 0
            
        # Scale color signals against the Clear light channel baseline index
        r_norm = int((r / c) * 255)
        g_norm = int((g / c) * 255)
        b_norm = int((b / c) * 255)
        
        # Bound array elements to protect logic against standard numeric overflow variables
        return min(255, r_norm), min(255, g_norm), min(255, b_norm)

    def calculate_lux(self, r, g, b):
        """Calculates ambient illumination brightness based on human eye perception profiles."""
        lux = (-0.32466 * r) + (1.57837 * g) + (-0.73191 * b)
        return max(0, int(lux))


# ==========================================
# MAIN APPLICATION LOOP
# ==========================================

# Initialize I2C Bus Channel 1 (GP16 for SDA, GP17 for SCL)
i2c_bus = I2C(0, sda=Pin(16), scl=Pin(17), freq=400000)

try:
    # Instantiate the sensor object
    sensor = TCS34725(i2c_bus)
    print("TCS34725 initialization successful on I2C1 (GP16/GP17)!")
    print("---------------------------------------------------------")
    
    while True:
        # 1. Gather all different processed formats of color telemetry
        clear_raw, r_raw, g_raw, b_raw = sensor.read_raw()
        red, green, blue = sensor.read_rgb()
        lux_val = sensor.calculate_lux(r_raw, g_raw, b_raw)
        
        # 2. Print data output directly to the IDE Shell terminal line
        print(f"Raw Sensors    -> Clear: {clear_raw} | Red: {r_raw} | Green: {g_raw} | Blue: {b_raw}")
        print(f"Normalized RGB -> R: {red} | G: {green} | B: {blue}")
        print(f"Estimated Lux  -> {lux_val} lx")
        print("-" * 55)
        
        # 3. Read loop sampling frequency duration 
        time.sleep(1)

except Exception as error_message:
    print("Execution Error Found:", error_message)
