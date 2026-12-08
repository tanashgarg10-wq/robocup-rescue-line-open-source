from pyb import UART
import time

uart = UART(3, 9600)  # P4 TX, P5 RX

while True:
    if uart.any():
        # b = uart.readchar()
        # print(b)
        data = uart.read()
        print(data)
    time.sleep_ms(10)
