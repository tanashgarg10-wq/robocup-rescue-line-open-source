from machine import UART, Pin
import time

uart = UART(0, baudrate=9600, tx=Pin(0))

while True:
    uart.write(str(10)+"."+str(-10)+"."+str(350)+",")
    time.sleep_ms(1)