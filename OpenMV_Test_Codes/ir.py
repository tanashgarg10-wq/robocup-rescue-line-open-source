from machine import ADC, Pin
import time

# Pico internal ADC
# A1 = GP27 = ADC1
ir = ADC(Pin(26))

while True:
    raw = (ir.read_u16())/16       # 0 to 65535
    voltage = raw * 3.3 / 65535  # Pico ADC max is 3.3V

    print("A1 / GP27 Raw:", raw, "Voltage:", round(voltage, 2), "V")

    time.sleep(0.1)