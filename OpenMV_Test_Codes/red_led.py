import machine, neopixel
import time

# Setup: 16 LEDs on GP0
NUM_LEDS = 14
pin = machine.Pin(16, machine.Pin.OUT)
np = neopixel.NeoPixel(pin, NUM_LEDS)

# Color values: (Red, Green, Blue) from 0 to 255
RED = (0, 255, 255)

# Set all pixels to Red
for i in range(NUM_LEDS):
    np[i] = RED

# Push the colors to the actual strip
np.write()
