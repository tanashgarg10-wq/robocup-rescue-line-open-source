import sensor, image, time, os, math, uos, gc, pyb, math
from pyb import UART
#from MPU6050 import MPU6050
from os import listdir, chdir
from machine import Pin
from time import sleep_ms
import math

#mpu = MPU6050()


sensor.reset()  # Reset and initialize the sensor.
sensor.set_pixformat(sensor.RGB565)  # Set pixel format to RGB565 (or GRAYSCALE)
sensor.set_framesize(sensor.QVGA)  # Set frame size to QVGA (320x240)
sensor.skip_frames(time=1000)  # Wait for settings take effect.
clock = time.clock()  # Create a clock object to track the FPS.
sensor.set_vflip(True)
sensor.set_hmirror(True)
def stopMotor():
    r1.value(0)
    r2.value(0)
    l1.value(0)
    l2.value(0)

def tank(p1,p2):
    if p1 > 0:
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(abs(p1))
    elif p1 == 0:
        l1.value(0)
        l2.value(0)
    else:
        l1.value(1)
        l2.value(0)
        enl.pulse_width_percent(abs(p1))
    if p2 > 0:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(abs(p2))
    elif p2 == 0:
        r1.value(0)
        r2.value(0)
    else:
        r1.value(1)
        r2.value(0)
        enr.pulse_width_percent(abs(p2))
def steer(s):
    if s< -100:
        s=-100
    if s> 100:
        s=100
    if s<-50:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(50)
        l1.value(1)
        l2.value(0)
        enl.pulse_width_percent(int((s+25)*-2))
    elif s<0:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(50)
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(int((s+25)*2))
    elif s==0:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(50)
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(50)
    elif s<51:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(int((25-s)*2))
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(50)
    else:
        r1.value(1)
        r2.value(0)
        enr.pulse_width_percent(int((s-25)*2))
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(50)

timer = pyb.Timer(4, freq=1000)
enr = timer.channel(1, pyb.Timer.PWM, pin=pyb.Pin('P7'))
r1 = pyb.Pin('P9', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
r2 = pyb.Pin('P2', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
enl = timer.channel(2, pyb.Timer.PWM, pin=pyb.Pin('P8'))
l2 = pyb.Pin('P5', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
l1 = pyb.Pin('P4', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
STBY = Pin("P3", Pin.OUT_PP)

STBY.high()

roi1 = [0,0,320,48]
roi2 = [0,48,320,48]
roi3 = [0,96,320,48]
roi4 = [0,144,320,48]
roi5 = [0,192,320,48]

c1=0
c2=0
c3=0
c4=0
c5=0

while True:
    img = sensor.snapshot()
    img.draw_rectangle(roi1,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi2,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi3,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi4,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi5,color = (0,0,255),thickness = 2)



    for blob in img.find_blobs([(0,10,-10,0,0,10)], merge = True, invert = False,roi = roi1,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        c1 = blob.cx() - 160

    for blob in img.find_blobs([(0,50,-40,0,0,40)], merge = True, invert = False,roi = roi2,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        c2 = blob.cx() - 160

    for blob in img.find_blobs([(0,50,-40,0,0,40)], merge = True, invert = False,roi = roi3,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        c3 = blob.cx() - 160

    for blob in img.find_blobs([(0,50,-40,0,0,40)], merge = True, invert = False,roi = roi4,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        c4 = blob.cx() - 160


    for blob in img.find_blobs([(0,50,-40,0,0,40)], merge = True, invert = False,roi = roi5,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        c5 = blob.cx() - 160

    strval = int((5*c1+4*c2+3*c3+2*c4+1*c5)/12)
    print(strval)
    steer(strval)
