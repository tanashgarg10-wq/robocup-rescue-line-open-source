from machine import Pin, I2C
import time
from bno055 import BNO055

i2c = I2C(1, sda=Pin(18), scl=Pin(19), freq=100000)

print("I2C scan:", i2c.scan())

imu = BNO055(i2c)

print("Keep bot flat and still. Calibrating zero...")
time.sleep(2)

# discard startup readings
for i in range(20):
    imu.euler()
    time.sleep_ms(50)

# average offsets
samples = 50
yaw_sum = 0
roll_sum = 0
pitch_sum = 0

for i in range(samples):
    yaw, roll, pitch = imu.euler()
    yaw_sum += yaw
    roll_sum += roll
    pitch_sum += pitch
    time.sleep_ms(20)

yaw_offset = yaw_sum / samples
roll_offset = roll_sum / samples
pitch_offset = pitch_sum / samples

print("Zero set.")
print("Yaw offset:", round(yaw_offset, 1))
print("Roll offset:", round(roll_offset, 1))
print("Pitch offset:", round(pitch_offset, 1))

def angle_diff(current, zero):
    diff = current - zero

    if diff > 180:
        diff -= 360
    elif diff < -180:
        diff += 360

    return diff

while True:
    yaw, roll, pitch = imu.euler()

    yaw_cal = angle_diff(yaw, yaw_offset)
    roll_cal = roll - roll_offset
    pitch_cal = pitch - pitch_offset

    yaw_cal = round(yaw_cal, 1)
    roll_cal = round(roll_cal, 1)
    pitch_cal = round(pitch_cal, 1)

    print("Yaw:", yaw_cal, " Roll:", roll_cal, " Pitch:", pitch_cal)

    time.sleep_ms(100)