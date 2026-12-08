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
clock = time.clock()  # Create a clock object to track the FPS.


timer = pyb.Timer(4, freq=1000)
enr = timer.channel(1, pyb.Timer.PWM, pin=pyb.Pin('P7'))
r1 = pyb.Pin('P9', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
r2 = pyb.Pin('P2', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
enl = timer.channel(2, pyb.Timer.PWM, pin=pyb.Pin('P8'))
l2 = pyb.Pin('P0', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
l1 = pyb.Pin('P1', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)

STBY = Pin("P3", Pin.OUT_PP)


STBY.low()
time.sleep_ms(500)
STBY.high()


BLACK_THRESHOLD = (0, 15, -10, 5, -4, 10)

# x, y, w, h
ROIF = (50, 50, 220, 105)
ROIB = (50, 125, 220, 105)
ROIL = (10, 40, 30, 80)
ROIR = (280, 40, 30, 80)

frame_count = 0

def stopMotor():
    r1.value(0)
    r2.value(0)
    l1.value(0)
    l2.value(0)

def tank(p1,p2):
    if p1>50:
        p1=50
    if p1<-50:
        p1=-50
    if p2>50:
        p2=50
    if p2<-50:
        p2=-50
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

while True:
    clock.tick()
    d5,s5,cx5,w5,dR,sR,cxR,wR = 0,0,0,0,0,0,0,0
    print("-----")

    img = sensor.snapshot()

    img = img.gamma_corr(gamma=1, contrast=1, brightness=0.1)
    img = img.lens_corr()

    img.draw_rectangle(ROIF, color=(0, 0, 255), thickness=1)
    img.draw_rectangle(ROIB, color=(0, 0, 255), thickness=1)
    img.draw_rectangle(ROIL, color=(0, 0, 255), thickness=1)
    img.draw_rectangle(ROIR, color=(0, 0, 255), thickness=1)
    img.draw_rectangle([50,15,220,20], color=(0, 0, 255), thickness=1)

    lineF = img.get_regression(
        [BLACK_THRESHOLD],
        roi=ROIF,
        robust=False
    )
    lineB = img.get_regression(
        [BLACK_THRESHOLD],
        roi=ROIB,
        robust=False
    )
    # lineL = img.get_regression(
    #     [BLACK_THRESHOLD],
    #     roi=ROIL,
    #     robust=False
    # )
    lineL=False
    # lineR = img.get_regression(
    #     [BLACK_THRESHOLD],
    #     roi=ROIR,
    #     robust=False
    # )
    lineR=False

    sF = 0
    cxF = 160

    for blob in img.find_blobs([(15, 60, -40, 25, -20, 40)], merge = True, invert = False,roi = [50,10,220,20],pixels_threshold=400):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d5 = blob.cx()- 160 #  * blob.pixels()*0.01
        s5 = blob.w()/blob.h()
        cx5 = blob.cx()
        w5 = blob.w()
        p_gap = 1
    for blob in img.find_blobs([(0, 20, -40, 25, -20, 40)], merge = True, invert = False,roi = ROIR,pixels_threshold=400):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        dR = blob.cx()- 160 #  * blob.pixels()*0.01
        sR = blob.w()/blob.h()
        cxR = blob.cx()
        wR = blob.w()
        p_gap = 1
    for blob in img.find_blobs([(0, 20, -40, 25, -20, 40)], merge = True, invert = False,roi = ROIL,pixels_threshold=400):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        dL = blob.cx()- 160 #  * blob.pixels()*0.01
        sL = blob.w()/blob.h()
        cxL = blob.cx()
        wL = blob.w()
        p_gap = 1

    if lineF:
        img.draw_line(lineF.line(), color=(255, 0, 0), thickness=3)

        x1, y1, x2, y2 = lineF.line()


        dxF = x2 - x1
        dyF = y2 - y1
        cxF = (x2+x1)/2
        cyF = (y2+y1)/2

        sF = 90 - math.degrees(math.atan2(abs(dyF), abs(dxF)))

        if y1>y2 and x1>x2:
            sF*=-1
        elif y2>y1 and x2>x1:
            sF*=-1



        print("F", cxF, cyF, sF,end=" ")

    if lineB:
        img.draw_line(lineB.line(), color=(255, 0, 0), thickness=3)

        x3, y3, x4, y4 = lineB.line()

        dxB = x4 - x3
        dyB = y4 - y3
        cxB = (x3+x4)/2
        cyB = (y3+y4)/2


        sB = math.degrees(math.atan2(abs(dyB), abs(dxB)))

        # if y3>y4 and x3>x4:
        #     sB*=-1
        # elif y4>y3 and x4>x3:
        #     sB*=-1

        print("B", cxB, cyB, sB,end=" ")



    if lineL:
        img.draw_line(lineL.line(), color=(255, 0, 0), thickness=3)

        x5, y5, x6, y6 = lineL.line()

        dxL = x6 - x5
        dyL = y6 - y5
        cxL = (x5+x6)/2
        cyL = (y5+y6)/2

        sL = math.degrees(math.atan2(dyL, dxL))


        print("L", cxL, cyL, sL ,end=" ")


    if lineR:
        img.draw_line(lineR.line(), color=(255, 0, 0), thickness=3)

        x7, y7, x8, y8 = lineR.line()

        dxR = x8 - x7
        dyR = y8 - y7
        cxR = (x7 + x8)/2
        cyR = (y7 + y8)/2

        sR = math.degrees(math.atan2(dyR, dxR))

        print("R", cxR, cyR, sR)

    corr = (cxF - 160)/2 + sF
    corr = int(corr)
    print("\n",corr)

    if abs(sB)>82 and w5>0 and w5<60  and wR>0:
        print("empty inter")
        stopMotor()
        pyb.delay(3000)
        tank(25,25)
        pyb.delay(150)

    if abs(sB)>82 and w5>0 and w5<60  and wL>0:
        print("empty inter")
        stopMotor()
        pyb.delay(3000)
        tank(25,25)
        pyb.delay(150)




    tank(35 + corr, 35 - corr)



