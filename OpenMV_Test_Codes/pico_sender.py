from pyb import UART
import time

uart = UART(3, 115200, timeout_char=10)

value = 123

while True:
    uart.write(bytes([0xAA, (value >> 8) & 0xFF, value & 0xFF]))
    print("Sent:", value)

    value += 1
    if value > 999:
        value = 123

    time.sleep_ms(100)
