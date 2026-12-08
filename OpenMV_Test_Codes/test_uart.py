import pyb
from pyb import UART

uart = UART(1, 115200, timeout_char=1000)

while True:
    if uart.any():
        data = uart.readline()
        print("RECEIVED:", data)
    pyb.delay(100)
