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

led_r = pyb.LED(1)
led_r.off()
led_g = pyb.LED(2)
led_g.off()
led_b = pyb.LED(3)
led_b.off()

roi7 = [0,18,320,30]
roi6 = [0,48,320,30]
roi5 = [0,78,320,30]
roi4 = [0,108,320,30]
roi3 = [0,138,320,30]
roi2 = [0,168,320,30]
roi1 = [10,198,300,30]
roif = [135,40,50,50]

uart = UART(3, 115200, timeout_char=1000)  # P4 TX, P5 RX
roll = 0
pitch = 0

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

def tankD(p1,p2):
    if p1>10:
        p1=10
    if p1<-50:
        p1=-50
    if p2>10:
        p2=10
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


def steer(s):
    if s<-50:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(100)
        l1.value(1)
        l2.value(0)
        enl.pulse_width_percent(int((s+50)*-2))
    elif s<0:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(100)
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(int((s+50)*2))
    elif s==0:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(100)
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(100)
    elif s<51:
        r1.value(0)
        r2.value(1)
        enr.pulse_width_percent(int((50-s)*2))
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(100)
    else:
        r1.value(1)
        r2.value(0)
        enr.pulse_width_percent(int((s-50)*2))
        l1.value(0)
        l2.value(1)
        enl.pulse_width_percent(100)

def Gyro():
    global roll
    global pitch
    if uart.any():
        data = uart.readline()
        if data:

            #datstr = datstr.split(".")[0]
            try:
                datstr = data.decode().strip().split(",")
                datstr2 = datstr[1].split(".")

                roll = int(datstr2[0])
                pitch = int(datstr2[1])
            except:
                pass
            print(roll)


d1, d2, d3, d4, d5, s1, s2, s3, s4, s5, w1, w2, w3, w4, w5, cx1, cx2, cx3, cx4, cx5, cxg = 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0

rampState = 0

STBY.low()
time.sleep_ms(100)
STBY.high()

while True:
    Gyro()
    time.sleep_ms(1)
    if(50>roll and roll>15) and rampState!=1:
        tank(-5,-5)
        print("Dramp",roll)
        time.sleep(1)
        rampState = 1
    if (roll<1) and rampState==1:
        rampState=0
    print("r",roll, "p", pitch)



    d1, d2, d3, d4, d5, w1, w2, w3, w4, w5, cx1, cx2, cx3, cx4, cx5, cxg = 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
    s1, s2, s3, s4, s5 = 1,1,1,1,1
    clock.tick()
    img = sensor.snapshot()
    img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
    img.lens_corr()
    #img.draw_rectangle(roif,color=(255,0,0),thickness=4)
    img.draw_rectangle(roi7,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi6,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi5,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi4,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi3,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi2,color = (0,0,255),thickness = 2)
    img.draw_rectangle(roi1,color = (0,0,255),thickness = 2)
    cxg,lg,rg, p_gap, w5 = 0,0,0,0,0
    grn = []

    for blob in img.find_blobs([(10, 55, -40, 25, -20, 40)], merge = True, invert = False,roi = roi7,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d7 = blob.cx()- 160 #  * blob.pixels()*0.01
        s7 = blob.w()/blob.h()
        cx7 = blob.cx()
        w7 = blob.w()
        p_gap = 1
    for blob in img.find_blobs([(10, 55, -40, 25, -20, 40)], merge = True, invert = False,roi = roi6,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d6 = blob.cx()- 160 #  * blob.pixels()*0.01
        s6 = blob.w()/blob.h()
        cx6 = blob.cx()
        w6 = blob.w()
        p_gap = 1
    for blob in img.find_blobs([(10, 55, -40, 25, -20, 40)], merge = True, invert = False,roi = roi5,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d5 = blob.cx()- 160 #  * blob.pixels()*0.01
        s5 = blob.w()/blob.h()
        cx5 = blob.cx()
        w5 = blob.w()
        p_gap = 1
    for blob in img.find_blobs([(0, 35, -40, 25, -20, 40)], merge = True, invert = False,roi = roi4,pixels_threshold=1000):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d4 = blob.cx()- 160 #  * blob.pixels()*0.01
        s4 = blob.w()/blob.h()
        w4 = blob.w()
        cx4 = blob.cx()
        p_gap = 1
    for blob in img.find_blobs([(0, 20, -10, 10, -10, 10)], merge = True, invert = False,roi = roi3,pixels_threshold=1200):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d3 = blob.cx()- 160 #  * blob.pixels()*0.01
        s3 = blob.w()/blob.h()
        cx3 = blob.cx()
        w3 = blob.w()
        p_gap=1
    for blob in img.find_blobs([(0, 20, -40, 25, -20, 40)], merge = True, invert = False,roi = roi2,pixels_threshold=1200):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d2 = blob.cx()- 160 #  * blob.pixels()*0.01
        w2 = blob.w()
        s2 = blob.w()/blob.h()
        cx2 = blob.cx()
        p_gap = 1
    for blob in img.find_blobs([(0, 35, -40, 25, -20, 40)], merge = True, invert = False,roi = roi1, pixels_threshold=1200):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d1 = blob.cx()- 160 #  * blob.pixels()*0.01
        s1 = blob.w()/blob.h()
        w1 = blob.w()
        cx1 = blob.cx()
        p_gap = 1

    for blob in img.find_blobs([(25, 80, -50, 0, 0, 50)], merge = True, invert = False,roi = roi4, pixels_threshold=1200):
        img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,0,255),size=10)
        grn.append((blob.cx(),blob.cy()))
        tank(20,20)
        pyb.delay(100)
        img = sensor.snapshot()
        img.lens_corr()
        img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
        for blob in img.find_blobs([(25, 80, -50, 0, 0, 50)], merge = True, invert = False,roi = roi4, pixels_threshold=1000):
            img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
            img.draw_cross(blob.cx(),blob.cy(),(0,0,255),size=10)
            grn.append((blob.cx(),blob.cy()))



    for blob in img.find_blobs([(50, 70, 45, 80, 25, 50)], merge = True, invert = False,roi = roi4,pixels_threshold=1200):
        img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
        pyb.delay(200)
        tank(10,10)
        time.sleep_ms(100)
        stopMotor()
        time.sleep(10)


    # for blob in img.find_blobs([(19,48,16,52,0,40)], merge = True, invert = False,roi = roi2, pixels_threshold=2000):
    #     img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
    #     img.draw_cross(blob.cx(),blob.cy(),(0,0,255),size=10)
    #     if blob.w()>200:
    #         led_r.on()
    #         stopMotor()
    #         pyb.delay(123456789)

    print(grn)
    for f in grn:
        print(f[0],cx4)
        if f[0]<cx4:
            lg=1
        else:
            rg=1

    motf = ((d5 - d4) + (d4-d3) + (d3-d2) +(d2 - d1)) + (d4+d3+d2)/4

    motf = int(motf)
    tank(35+motf,35-motf)
    print(motf)
