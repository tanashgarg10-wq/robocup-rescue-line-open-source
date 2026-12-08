import machine, neopixel
import time

NUM_LEDS = 10
pin = machine.Pin(14, machine.Pin.OUT)
np = neopixel.NeoPixel(pin, NUM_LEDS)

col = (100, 255, 100)

for i in range(NUM_LEDS):
    np[i] = col

np.write()
