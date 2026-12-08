from machine import UART, Pin
import time

uart = UART(0, baudrate=115200, tx=Pin(16), rx=Pin(17))

buf = bytearray()

while True:
    if uart.any():
        data = uart.read()
        if data:
            buf += data

    while len(buf) >= 3:
        if buf[0] != 0xAA:
            buf = buf[1:]
            continue

        value = (buf[1] << 8) | buf[2]
        print("Received:", value)

        buf = buf[3:]

    time.sleep_ms(1)