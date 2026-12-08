from pyb import UART
import time

import sensor, image, time, os, math, uos, gc, pyb, math
from pyb import UART
from os import listdir, chdir
from machine import Pin
from time import sleep_ms
import math

sensor.reset()  # Reset and initialize the sensor.
sensor.set_pixformat(sensor.RGB565)  # Set pixel format to RGB565 (or GRAYSCALE)
sensor.set_framesize(sensor.QVGA)  # Set frame size to QVGA (320x240)
sensor.skip_frames(time=500)  # Wait for settings take effect.
clock = time.clock()

uart = UART(3, 115200, timeout_char=1000)  # P4 TX, P5 RX
roll = 0
pitch = 0
tof1=1000

while True:
    img  = sensor.snapshot()
    if uart.any():
        data = uart.readline()
        if data:

            #datstr = datstr.split(".")[0]
            try:
                datstr = data.decode().strip().split(",")
                datstr2 = datstr[1].split(".")
                print(datstr)
                roll = int(datstr2[0])
                pitch = int(datstr2[1])
                tof1 = int(datstr2[2])
                #tof2 = int(datstr2[3])
            except:
                pass
