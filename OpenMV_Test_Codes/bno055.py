from machine import I2C
import struct
import time

class BNO055:

    BNO055_ADDRESS = 0x28

    CHIP_ID = 0x00
    OPR_MODE = 0x3D
    PWR_MODE = 0x3E
    SYS_TRIGGER = 0x3F

    EULER_H_LSB = 0x1A

    CONFIGMODE = 0x00
    NDOF_MODE = 0x0C

    def __init__(self, i2c):
        self.i2c = i2c

        chip = self._read8(self.CHIP_ID)
        if chip != 0xA0:
            raise RuntimeError("BNO055 not found! Chip ID: {}".format(chip))

        self._write8(self.OPR_MODE, self.CONFIGMODE)
        time.sleep(0.05)

        self._write8(self.PWR_MODE, 0x00)
        time.sleep(0.01)

        self._write8(self.SYS_TRIGGER, 0x00)
        time.sleep(0.01)

        self._write8(self.OPR_MODE, self.NDOF_MODE)
        time.sleep(0.1)

    def _write8(self, reg, val):
        self.i2c.writeto_mem(self.BNO055_ADDRESS, reg, bytes([val]))

    def _read8(self, reg):
        return self.i2c.readfrom_mem(self.BNO055_ADDRESS, reg, 1)[0]

    def _read_len(self, reg, length):
        return self.i2c.readfrom_mem(self.BNO055_ADDRESS, reg, length)

    def euler(self):
        data = self._read_len(self.EULER_H_LSB, 6)

        heading = struct.unpack("<h", data[0:2])[0] / 16.0
        roll    = struct.unpack("<h", data[2:4])[0] / 16.0
        pitch   = struct.unpack("<h", data[4:6])[0] / 16.0

        return heading, roll, pitch


