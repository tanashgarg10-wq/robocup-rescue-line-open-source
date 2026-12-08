import machine, neopixel
from machine import Pin, I2C
from bno055 import BNO055
import time
from machine import UART, Pin

# Setup: 16 LEDs on GP0
NUM_LEDS = 14
pin = machine.Pin(12, machine.Pin.OUT)
np = neopixel.NeoPixel(pin, NUM_LEDS)

# Color values: (Red, Green, Blue) from 0 to 255
RED = (100, 255, 100\
       )

# Set all pixels to Red
for i in range(NUM_LEDS):
    np[i] = RED

# Push the colors to the actual strip
np.write()

uart = UART(0, baudrate=115200, tx=Pin(0), rx=Pin(1))

# Direct BNO055 wiring
# SDA = GP18, SCL = GP19
i2c = I2C(1, sda=Pin(18), scl=Pin(19), freq=400000)

print("I2C scan:", [hex(x) for x in i2c.scan()])

if 0x28 not in i2c.scan() and 0x29 not in i2c.scan():
    print("ERROR: BNO055 not detected")
    while True:
        time.sleep(1)

bno = BNO055(i2c)

print("Keep robot still...")
time.sleep(2)

heading, roll_zero, pitch_zero = bno.euler()

print("Zero calibrated")

while True:
    heading, roll, pitch = bno.euler()

    roll_rel = round(roll - roll_zero)
    pitch_rel = round(pitch - pitch_zero)
    
    

    #print("Roll:", round(roll_rel, 1),
          #"Pitch:", round(pitch_rel, 1))
    
    
    uart.write(str(roll_rel))
    
    if (roll_rel < -20):
        led = Pin("LED", Pin.OUT)
        led.toggle()
        time.sleep_ms(500)
    
    #print("sent", roll_rel)
    #time.sleep(1)




