import sensor, image, time, os, math, uos, gc, pyb, math
from pyb import UART, LED
from os import listdir, chdir
from machine import Pin
from time import sleep_ms
import math
import random

sensor.reset()  # Reset and initialize the sensor.
sensor.set_pixformat(sensor.RGB565)  # Set pixel format to RGB565 (or GRAYSCALE)
sensor.set_framesize(sensor.QVGA)  # Set frame size to QVGA (320x240)
sensor.skip_frames(time=500)  # Wait for settings take effect.
clock = time.clock()  # Create a clock object to track the FPS.


# timer = pyb.Timer(4, freq=1000)
# enr = timer.channel(1, pyb.Timer.PWM, pin=pyb.Pin('P7'))
# r1 = pyb.Pin('P9', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
# r2 = pyb.Pin('P2', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
# enl = timer.channel(2, pyb.Timer.PWM, pin=pyb.Pin('P8'))
# l2 = pyb.Pin('P0', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
# l1 = pyb.Pin('P1', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)

timer = pyb.Timer(4, freq=1000)
enr = timer.channel(1, pyb.Timer.PWM, pin=pyb.Pin('P7'))
r1 = pyb.Pin('P2', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
r2 = pyb.Pin('P9', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
enl = timer.channel(2, pyb.Timer.PWM, pin=pyb.Pin('P8'))
l2 = pyb.Pin('P1', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)
l1 = pyb.Pin('P0', pyb.Pin.OUT_PP, pyb.Pin.PULL_NONE)

STBY = Pin("P3", Pin.OUT_PP)

uart = UART(3, 115200, timeout_char=1000)  # P4 TX, P5 RX
roll = 0
pitch = 0
tof1=1000


STBY.low()
time.sleep_ms(500)
STBY.high()

red_led = LED(1)
green_led = LED(2)
blue_led = LED(3)


BLACK_THRESHOLD = (5, 25, -15, 5, -4, 15)
BLACK_THRESHOLD2 = (10, 30, -15, 5, -15, 10)
b3=(25, 60, -5, 10, -15, 5)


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

# def tank(p1,p2):
#     if p1>50:
#         p1=50
#     if p1<-50:
#         p1=-50
#     if p2>50:
#         p2=50
#     if p2<-50:
#         p2=-50
#     if p1 > 0:
#         l1.value(0)
#         l2.value(1)
#         enl.pulse_width_percent(abs(p1))
#     elif p1 == 0:
#         l1.value(0)
#         l2.value(0)
#     else:
#         l1.value(1)
#         l2.value(0)
#         enl.pulse_width_percent(abs(p1))
#     if p2 > 0:
#         r1.value(0)
#         r2.value(1)
#         enr.pulse_width_percent(abs(p2))
#     elif p2 == 0:
#         r1.value(0)
#         r2.value(0)
#     else:
#         r1.value(1)
#         r2.value(0)
#         enr.pulse_width_percent(abs(p2))

def tank(p2,p1):
    if p1>60:
        p1=60
    if p1<-60:
        p1=-60
    if p2>60:
        p2=60
    if p2<-60:
        p2=-60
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


def tankD(p2,p1):
    if p1>30:
        p1=30
    if p1<-60:
        p1=-60
    if p2>30:
        p2=30
    if p2<-60:
        p2=-60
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

def tankU(p2,p1):
    if p1>80:
        p1=80
    if p1<-60:
        p1=-60
    if p2>80:
        p2=80
    if p2<-60:
        p2=-60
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


green_threshold = [(20, 61, -47, -5, 5, 47)]
intgrn = True

# while True:
#     tank(-50, 50)

angle = 0

last_cxF = 160

buf = bytearray()

def Gyro():
    global roll
    global pitch
    global tof1
    #global tof2
    global buf
    if uart.any():
        data = uart.read()
        if data:
            buf += data

    if len(buf)>10:
        buf = buf[-10:]

    while len(buf) >= 3:

        if buf[0] != 0xFF:
            buf = buf[1:]
            continue
        try:
            roll = buf[1]-120
            pitch = buf[2] - 120
            tof1 = buf[3]
        except:
            pass
        #print("Roll: ",roll," pitch: ",pitch," TOF:", tof1)

        buf = buf[3:]

rampState = 0


# while True:

#     tank(70, 70)

red_led.off()
green_led.off()
blue_led.off()

def rescue():
    uart.write(bytes([0x04]))
    pyb.delay(500)
    uart.write(bytes([0x05]))
    pyb.delay(100)
    uart.write(bytes([0x00]))
    #LEFT ENTER
    # tank(-50, -50)
    # pyb.delay(300)
    # tank(10,90)
    # pyb.delay(1900)
    tank(50,50)
    pyb.delay(1500)
    notfound = True
    while notfound:
        print("notfound")
        uart.write(bytes([0x04]))
        pyb.delay(500)
        #left single tank
        tank(50,-50)
        uart.write(bytes([0x01]))
        buf = []
        val1=0
        val2=0
        val3=254
        now = pyb.millis()
        while True:
            if (pyb.millis()-now)>10000:
                uart.write(bytes([0x00]))
                randomise = random.randint(0,3)
                if randomise==0:
                    tank(100,30)
                elif randomise==1:
                    tank(-100,-30)
                elif randomise==2:
                    tank(-30,-100)
                else:
                    tank(30,100)
                pyb.delay(2000)
                tank(50,-50)
                uart.write(bytes([0x01]))
                now = pyb.millis()
            if uart.any():
                data = uart.read()
                if data:
                    buf += data

            if len(buf)>10:
                buf = buf[-10:]

            while len(buf) >= 3:

                if buf[0] != 0xFF:
                    buf = buf[1:]
                    continue
                try:
                    val1 = buf[1]
                    val2 = buf[2]
                    val3 = buf[3]
                except:
                    pass
                buf = buf[3:]
            print(val1,val2,val3)
            if val2==1:
                stopMotor()
                break
            if val3<150:
                uart.write(bytes([0x00]))
                tank(-100,-100)
                pyb.delay(1000)
                tank(50,-50)
                uart.write(bytes([0x01]))
                now = pyb.millis()
        pyb.delay(200)
        uart.write(bytes([0x03]))
        pyb.delay(200)
        uart.write(bytes([0x08]))
        tank(100,100)
        val1=254
        val2=254
        val3=254
        now = pyb.millis()
        while pyb.millis()-now<5000:
            if uart.any():
                data = uart.read()
                if data:
                    buf += data

            if len(buf)>10:
                buf = buf[-10:]

            while len(buf) >= 3:

                if buf[0] != 0xFF:
                    buf = buf[1:]
                    continue
                try:
                    val1 = buf[1]
                    val2 = buf[2]
                    val3 = buf[3]
                except:
                    pass
                buf = buf[3:]
            if val1<70:
                break
        uart.write(bytes([0x06]))
        stopMotor()
        pyb.delay(500)
        tank(-100,-100)
        pyb.delay(800)
        stopMotor()
        uart.write(bytes([0x04]))
        pyb.delay(500)
        buf = []
        val1=0
        val2=0
        val3=254
        ctr = 0
        while ctr<5:
            if uart.any():
                data = uart.read()
                if data:
                    buf += data

            if len(buf)>10:
                buf = buf[-10:]

            while len(buf) >= 3:

                if buf[0] != 0xFF:
                    buf = buf[1:]
                    continue
                try:
                    val1 = buf[1]
                    val2 = buf[2]
                    val3 = buf[3]
                except:
                    pass
                buf = buf[3:]
                ctr+=1
        print("double check ",val1,val2,val3)
        if val1:
            notfound=False
        else:
            uart.write(bytes([0x03]))
            pyb.delay(500)
            uart.write(bytes([0x05]))
            pyb.delay(500)
            uart.write(bytes([0x04]))
            pyb.delay(500)


    tank(-100,-100)
    pyb.delay(1200)
    stopMotor()
    uart.write(bytes([0x04]))
    pyb.delay(500)
    drop()

def drop():
    uart.write(bytes([0x02]))
    tank(100,-100)
    buf = []
    val1=0
    val2=0
    val3=254
    while True:
        if uart.any():
            data = uart.read()
            if data:
                buf += data

        if len(buf)>10:
            buf = buf[-10:]

        while len(buf) >= 3:

            if buf[0] != 0xFF:
                buf = buf[1:]
                continue
            try:
                val1 = buf[1]
                val2 = buf[2]
                val3 = buf[3]
            except:
                pass
            buf = buf[3:]
        print(val1,val2,val3)
        if val2==1:
            stopMotor()
            break
        if val3<150:
            uart.write(bytes([0x00]))
            tank(-100,-100)
            pyb.delay(1000)
            tank(100,-100)
            uart.write(bytes([0x02]))
    pyb.delay(500)
    uart.write(bytes([0x08]))
    tank(100,100)
    buf = []
    val1=0
    val2=0
    val3=254
    ctr = 0
    while True:
        pyb.delay(1)
        ctr+=1
        if uart.any():
            data = uart.read()
            if data:
                buf += data

        if len(buf)>10:
            buf = buf[-10:]

        while len(buf) >= 3:

            if buf[0] != 0xFF:
                buf = buf[1:]
                continue
            try:
                val1 = buf[1]
                val2 = buf[2]
                val3 = buf[3]
            except:
                pass
            buf = buf[3:]
        print(val1,val2,val3)
        if val1<50 or ctr>300:
            uart.write(bytes([0x08]))
            pyb.delay(1000)
            stopMotor()
            break
    buf = []
    val1=254
    val2=254
    val3=254
    ctr = 0
    while ctr<5:
        if uart.any():
            data = uart.read()
            if data:
                buf += data

        if len(buf)>10:
            buf = buf[-10:]

        while len(buf) >= 3:

            if buf[0] != 0xFF:
                buf = buf[1:]
                continue
            try:
                val1 = buf[1]
                val2 = buf[2]
                val3 = buf[3]
            except:
                pass
            buf = buf[3:]
            ctr+=1
    print(val2)
    if val2<160:
        tank(-100,-100)
        pyb.delay(100)
        tank(-100,10)
        pyb.delay(1000)
        tank(10,-100)
        pyb.delay(1100)
        tank(100,100)
        pyb.delay(1000)
    elif val2>=254:
        tank(-100,-100)
        pyb.delay(200)
        tank(10,-100)
        pyb.delay(1000)
        tank(-100,10)
        pyb.delay(1100)
        tank(100,100)
        pyb.delay(1000)



    stopMotor()
    pyb.delay(10000)

    uart.write(bytes([0x07]))
    stopMotor()
    pyb.delay(500)
    uart.write(bytes([0x05]))
    pyb.delay(500)
    uart.write(bytes([0x04]))
    pyb.delay(500)
    exit()


def exit():
    noexit=True
    tank(-100,-100)
    pyb.delay(500)
    tank(100,-10)
    pyb.delay(950)
    stopMotor()

    uart.write(bytes([0x08]))
    buf = []
    val1=254
    val2=0
    val3=254
    ctr = 0
    while True:
        tank(100,100)
        #pyb.delay(1)
        ctr+=1
        if uart.any():
            data = uart.read()
            if data:
                buf += data

        if len(buf)>10:
            buf = buf[-10:]

        while len(buf) >= 3:

            if buf[0] != 0xFF:
                buf = buf[1:]
                continue
            try:
                val1 = buf[1]
                val2 = buf[2]
                val3 = buf[3]
            except:
                pass
            buf = buf[3:]
        print(val1,val2,val3)
        if val2 > 240 or val3 < 100:
            print("over")
            uart.write(bytes([0x00]))
            stopMotor()
            break
    tank(-100,-100)
    pyb.delay(300)
    tank(100,-5)
    pyb.delay(1000)
    while noexit:
        uart.write(bytes([0x08]))
        buf = []
        val1=254
        val2=0
        val3=254
        ctr = 0
        is_silver=False
        while True:
            tank(100,100)
            img = sensor.snapshot()
            img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
            img = img.lens_corr()

            sroi = (100, 25, 120, 25)
            stats = img.get_statistics(roi=sroi)
            #print(stats)
            img.draw_rectangle(sroi, color=(255, 0, 0), thickness=3)

            # # main silver fingerprint
            # silver_score = (
            #     abs(stats.l_mean()   - 27) +
            #     abs(stats.l_median() - 21) +
            #     abs(stats.l_mode()   - 15) +
            #     abs(stats.l_stdev()  - 15) +
            #     abs(stats.l_lq()     - 15) +
            #     abs(stats.l_uq()     - 39)
            # )

            # #print("Silver Score:", silver_score)

            # is_silver = (
            #     silver_score < 45 and

            #     stats.l_mean() < 40 and
            #     stats.l_median() < 35 and
            #     stats.l_stdev() > 8 and
            #     stats.l_lq() < 25 and
            #     stats.l_uq() < 48
            # )

            silver_score = (
                abs(stats.l_mean()   - 41) +
                abs(stats.l_median() - 38) +
                abs(stats.l_mode()   - 53) +
                abs(stats.l_stdev()  - 11) +
                abs(stats.l_lq()     - 32) +
                abs(stats.l_uq()     - 49)
            )
            print(silver_score)

            is_silver = (
                silver_score < 45 and

                # silver brightness range
                35 <= stats.l_mean() <= 51 and
                33 <= stats.l_median() <= 49 and

                # IMPORTANT: silver has texture/reflection
                8 <= stats.l_stdev() <= 16 and

                # separates from black
                stats.l_lq() > 23 and
                stats.l_uq() > 40 and

                # separates from white
                stats.l_lq() < 42 and
                stats.l_uq() < 57 and
                stats.l_mean() < 51
            )

            if is_silver:
                tank(-100,-100)
                pyb.delay(800)
                tank(100,-5)
                pyb.delay(1900)
                tank(-100,-100)
                pyb.delay(1500)
                tank(100,100)
                pyb.delay(1500)
                continue
            black_line = False
            for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = ROIF,pixels_threshold=900):
                img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                if blob.w()>80:
                    black_line = True
                    break
            #pyb.delay(1)
            ctr+=1
            if uart.any():
                data = uart.read()
                if data:
                    buf += data

            if len(buf)>10:
                buf = buf[-10:]

            while len(buf) >= 3:

                if buf[0] != 0xFF:
                    buf = buf[1:]
                    continue
                try:
                    val1 = buf[1]
                    val2 = buf[2]
                    val3 = buf[3]
                except:
                    pass
                buf = buf[3:]
            print(val1,val2,val3)
            if val2 > 240 or val1 < 50 or black_line:
                print("over")
                uart.write(bytes([0x00]))
                stopMotor()
                break
        if black_line:
            tank(100,100)
            pyb.delay(100)
            noexit = False
            print("seedha")
        elif is_silver:
            pass
        elif val2>240:
            tank(100, 100)
            pyb.delay(400)
            stopMotor()
            tank(-100,100)
            #pyb.delay(1200)
            pyb.delay(900)
            tank(100,100)
            ctr=0
            while True:
                tank(100,100)
                img = sensor.snapshot()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                img = img.lens_corr()

                sroi = (100, 25, 120, 25)
                stats = img.get_statistics(roi=sroi)
                #print(stats)
                img.draw_rectangle(sroi, color=(255, 0, 0), thickness=3)

                # main silver fingerprint
                silver_score = (
                    abs(stats.l_mean()   - 27) +
                    abs(stats.l_median() - 21) +
                    abs(stats.l_mode()   - 15) +
                    abs(stats.l_stdev()  - 15) +
                    abs(stats.l_lq()     - 15) +
                    abs(stats.l_uq()     - 39)
                )

                #print("Silver Score:", silver_score)

                is_silver = (
                    silver_score < 45 and

                    stats.l_mean() < 40 and
                    stats.l_median() < 35 and
                    stats.l_stdev() > 8 and
                    stats.l_lq() < 25 and
                    stats.l_uq() < 48
                )

                if is_silver:
                    tank(-100,-100)
                    pyb.delay(800)
                    tank(100,-5)
                    pyb.delay(1900)
                    tank(100,100)
                    pyb.delay(1500)
                    break
                black_line = False
                for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
                    img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                    if blob.w()>100:
                        black_line = True
                        break
                #pyb.delay(1)
                ctr+=1
                if black_line:
                    tank(100,100)
                    pyb.delay(300)
                    stopMotor()
                    print("exit")
                    tank(-80, -80)
                    pyb.delay(250)
                    noexit=False
                    pyb.delay(500)
                if ctr>100:
                    print("timeout")
                    tank(-100,-100)
                    pyb.delay(500)
                    tank(100,-5)
                    pyb.delay(1600)
                    break
        else:
            tank(-100,-100)
            pyb.delay(300)
            tank(100,-5)
            pyb.delay(1900)
            tank(-100,-100)
            pyb.delay(1500)


    stopMotor()
    pyb.delay(400)


#rescue()
#drop()
#exit()

uart.write(bytes([0x04]))
pyb.delay(200)

while True:
    uart.write(bytes([0x00]))
    Gyro()

    if (roll<-10 and roll > -70) or (roll>7 and roll<70):

        while((roll<-10 and roll > -70) or (pitch < -7 or pitch > 7) or (roll>7 and roll<70)):
            Gyro()
            cxF,cyF,sF,cxbF,wF, wAG, wGOAL,wL,wT,wR = 160,0,0,0,0,0, 0,0,0,0
            lg,rg=0,0
            grn = []
            #print("UPRAMP ",roll)
            img = sensor.snapshot()
            img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
            img = img.lens_corr()

            img.draw_rectangle(ROIF, color=(0, 0, 255), thickness=1)

            for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
                img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                cxbF = blob.cx()- 160 #  * blob.pixels()*0.01
                wF = blob.w()

            lineF = img.get_regression(
                [BLACK_THRESHOLD],
                roi=ROIF,
                robust=False
            )

            if lineF:
                img.draw_line(lineF.line(), color=(255, 0, 0), thickness=3)
                angle = lineF.theta()

                x1, y1, x2, y2 = lineF.line()


                dxF = x2 - x1
                dyF = y2 - y1
                cxF = (x2+x1)/2
                cyF = (y2+y1)/2
                last_cxF = cxF

                sF = 90 - math.degrees(math.atan2(abs(dyF), abs(dxF)))

                if y1>y2 and x1>x2:
                    sF*=-1
                elif y2>y1 and x2>x1:
                    sF*=-1



            print("F", cxF, cyF, sF,end=" ")


        # lineB = img.get_regression(
        #     [BLACK_THRESHOLD],
        #     roi=ROIB,
        #     robust=False
        # )

        # if lineB:
        #     img.draw_line(lineB.line(), color=(200, 100, 0), thickness=3)
        #     angle = lineB.theta()

        #     x1, y1, x2, y2 = lineB.line()


        #     dxB = x2 - x1
        #     dyB = y2 - y1
        #     cxB = (x2+x1)/2
        #     cyB = (y2+y1)/2


        #     sB = 90 - math.degrees(math.atan2(abs(dyB), abs(dxB)))

        #     if y1>y2 and x1>x2:
        #         sB*=-1
        #     elif y2>y1 and x2>x1:
        #         sB*=-1



            #img.draw_rectangle([10,40,20,70],color = (255,0,0),thickness = 2)
            for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = [10,40,20,70],pixels_threshold=400):
                img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                 #  * blob.pixels()*0.01
                wL = blob.w()

            # for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = [290,40,20,70],pixels_threshold=400):
            #     img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
            #     img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
            #      #  * blob.pixels()*0.01
            #     wR = blob.w()


            for blob in img.find_blobs(green_threshold, merge = True, invert = False,roi = (50, 50, 220, 50), pixels_threshold=1100):
                intgrn = True
                img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
                img.draw_rectangle((50, 50, 220, 50), thickness = 2, color= (255,0,0))
                img.draw_cross(blob.cx(),blob.cy(),(0,0,255),size=10)
                grn.append((blob.cx(),blob.cy()))
                tank(20,20)
                pyb.delay(50)
                img = sensor.snapshot()
                img.lens_corr()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                for blob in img.find_blobs(green_threshold, merge = True, invert = False,roi = (50, 50, 220, 50), pixels_threshold=1100):
                    img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,0,255),size=10)
                    grn.append((blob.cx(),blob.cy()))

            for f in grn:
                print(f[0],cxF)
                if f[0]<cxF:
                    lg=1
                else:
                    rg=1

            print(grn)

            if wT>0 and (wL>0 or wR>0):
                print("AGAGAGAG")
                print("AGAGAGAG")
                print("AGAGAGAG")
                print("AGAGAGAG")
                print("AGAGAGAG")
                print("AGAGAGAG")
                print("AGAGAGAG")
                print("AGAGAGAG")
                tank(50, 50)
                pyb.delay(600)
                lg, rg = 0, 0


            elif rg and lg:
                print("Double_Green")
                stopMotor()
                # pyb.delay(10000)
                tank(45,45)
                pyb.delay(1000)
                tank(45, 0)
                pyb.delay(1700)
                tank(0, -45)

                abc = True
                while abc:
                    img = sensor.snapshot()
                    img.lens_corr()
                    img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                    tank(-90,90)
                    for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = (135,40,50,50),pixels_threshold=500):
                        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                        abc = False
                tank(50,50)
                pyb.delay(150)

            elif lg:
                print("Left_Green")
                stopMotor()
                pyb.delay(100)
                leftgg = True
                while leftgg:
                    tank(60, 60)

                    img3 = sensor.snapshot()
                    img3 = img3.gamma_corr(gamma=1, contrast=1, brightness=0.1)
                    img3.lens_corr()
                    img3.draw_rectangle(ROIF, thickness = 2, color= (255,0,0))

                    img3.draw_rectangle([30,120,50,50], color=(0, 0, 255), thickness=2)
                    img3.draw_rectangle([240,120,50,50], color=(0, 0, 255), thickness=2)
                    img.draw_rectangle([135,40,50,50], thickness = 1, color = (255, 0, 0))

                    #img3.draw_rectangle(roi2, color=(255, 0, 0), thickness = 2)

                    blobs = img3.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[30,120,50,50], pixels_threshold=800)
                    blobs2 = img3.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[240,120,50,50], pixels_threshold=800)

                    for blob in blobs:
                        img3.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
                        img3.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
                        leftgg = False
                    for blob in blobs2:
                        img3.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
                        img3.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
                        leftgg = False

                pyb.delay(100)
                tank(80, 80)
                pyb.delay(300)
                tank(-30,80)
                pyb.delay(700)
                abc = True
                while abc:
                    img = sensor.snapshot()
                    img.lens_corr()
                    img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                    img.draw_rectangle([135,40,50,50], thickness = 1, color = (255, 0, 0))
                    tank(-50,50)
                    for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = (135,40,50,50),pixels_threshold=1000):
                        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                        abc = False
                tank(50, 50)
                pyb.delay(200)


            for blob in img.find_blobs([BLACK_THRESHOLD,(10,40,-20,5,-5,20)], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
                img.draw_rectangle(blob.rect(),color = (0,200,200),thickness = 2)
                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                cxbF = blob.cx()- 160 #  * blob.pixels()*0.01
                wF = blob.w()




            # if abs(sF)>80 and not wF and wB<70:
            #     tank(-50,-50)
            #     print("\nGAP\n")
            #     pyb.delay(100)
            #     abc = True
            #     while abc:
            #         img = sensor.snapshot()
            #         img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
            #         img = img.lens_corr()
            #         img.draw_rectangle(ROIB, color=(0, 0, 255), thickness=1)
            #         lineB = img.get_regression(
            #             [BLACK_THRESHOLD],
            #             roi=ROIB,
            #             robust=False
            #         )
            #         if lineB:
            #             img.draw_line(lineB.line(), color=(255, 0, 0), thickness=3)
            #             angle = lineB.theta()

            #             x1, y1, x2, y2 = lineB.line()


            #             dxB = x2 - x1
            #             dyB = y2 - y1
            #             cxB = (x2+x1)/2
            #             cyB = (y2+y1)/2
            #             last_cxB = cxB

            #             sB = 90 - math.degrees(math.atan2(abs(dyB), abs(dxB)))

            #             if y1>y2 and x1>x2:
            #                 sB*=-1
            #             elif y2>y1 and x2>x1:
            #                 sB*=-1
            #             #print("B", cxB, cyB, sB,end=" ")
            #             sB=int(3*sB)
            #             tank(sB,-sB)
            #             pyb.delay(30)
            #             if abs(sB)<15:
            #                 ghi = True
            #                 tank(60,60)
            #                 pyb.delay(300)
            #                 while ghi:
            #                     img = sensor.snapshot()
            #                     img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
            #                     img = img.lens_corr()
            #                     img.draw_rectangle(ROIF, color=(0, 0, 255), thickness=1)
            #                     for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
            #                         img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
            #                         img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
            #                         ghi = False
            #                 stopMotor()
            #                 abc=False

            if roll<0:
                corr = (cxF - 160)/2 + sF
                corr = int(corr*1.2)
                print("\ncorrUP ",corr)
                tank(70+corr, 70-corr)
            else:

                #ADD GREEN FOR DOWN RAMP HERE

                for blob in img.find_blobs([BLACK_THRESHOLD,(10,40,-20,5,-5,20)], merge = True, invert = False,roi = ROIB,pixels_threshold=1000):
                    img.draw_rectangle(blob.rect(),color = (0,200,200),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                    cxbB = blob.cx() - 160 #  * blob.pixels()*0.01
                    wB = blob.w()

                for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
                    img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                    cxbF = blob.cx()- 160 #  * blob.pixels()*0.01
                    wF = blob.w()

                if abs(sF)>80 and not wF and wB<70:
                    tank(50,50)
                    print("\nGAP\n")
                    pyb.delay(100)
                    abc = True
                    while abc:
                        img = sensor.snapshot()
                        img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                        img = img.lens_corr()
                        ghi = True
                        while ghi:
                            tank(60, 60)
                            img = sensor.snapshot()
                            img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                            img = img.lens_corr()
                            img.draw_rectangle(ROIF, color=(0, 0, 255), thickness=1)
                            for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
                                img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                                ghi = False
                                stopMotor()
                                abc=False


                corr = (cxF - 160)/1 + sF
                corr = int(corr*1.2)
                print("\ncorrDOWN ",corr)
                tankD(40+corr, 40-corr)




    else:
        cxF,cyF,sF,cxbF,wF, wAG, wGOAL,cxB,cyB,sB,cxbB,wB = 160,0,0,0,0,0, 0,160,0,0,0,0
        lg,rg=0,0
        grn = []
        ob = False

        Gyro()
        print("r ",roll," p ",pitch," tof ",tof1)
        img = sensor.snapshot()
        img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
        img = img.lens_corr()

        oroi = (40, 30, 200, 30)


        img.draw_rectangle([40, 30, 200, 30], color = (255, 0, 0), thickness = 2)
        for blob in img.find_blobs([BLACK_THRESHOLD,(10,40,-20,5,-5,20)], merge = True, invert = False,roi = oroi,pixels_threshold=1000):
            img.draw_rectangle(blob.rect(),color = (0,200,200),thickness = 2)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
            ob = False

        if tof1<60 and not ob:
            tank(-100,-100)
            pyb.delay(200)
            tank(100,-100)
            pyb.delay(1050)
            tank(5,100)
            pyb.delay(2000)
            abc = True
            while abc:
                img = sensor.snapshot()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                img = img.lens_corr()
                for blob in img.find_blobs([BLACK_THRESHOLD,(10,40,-20,5,-5,20)], merge = True, invert = False,roi = [130,90,60,60],pixels_threshold=1000):
                    img.draw_rectangle(blob.rect(),color = (0,200,200),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                    abc=False
            tank(100,-100)
            pyb.delay(500)


        img.draw_rectangle(ROIF, color=(0, 0, 255), thickness=1)
        img.draw_rectangle(ROIB, color=(0, 255, 0), thickness=1)


        for blob in img.find_blobs([BLACK_THRESHOLD,(10,40,-20,5,-5,20)], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
            img.draw_rectangle(blob.rect(),color = (0,200,200),thickness = 2)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
            cxbF = blob.cx()- 160 #  * blob.pixels()*0.01
            wF = blob.w()

        lineF = img.get_regression(
            [BLACK_THRESHOLD],
            roi=ROIF,
            robust=False
        )

        if lineF:
            img.draw_line(lineF.line(), color=(255, 0, 0), thickness=3)
            angle = lineF.theta()

            x1, y1, x2, y2 = lineF.line()


            dxF = x2 - x1
            dyF = y2 - y1
            last_cxF = cxF
            cxF = (x2+x1)/2
            cyF = (y2+y1)/2


            sF = 90 - math.degrees(math.atan2(abs(dyF), abs(dxF)))

            if y1>y2 and x1>x2:
                sF*=-1
            elif y2>y1 and x2>x1:
                sF*=-1



            print("F", cxF, cyF, sF,end=" ")

        for blob in img.find_blobs([BLACK_THRESHOLD,(10,40,-20,5,-5,20)], merge = True, invert = False,roi = ROIB,pixels_threshold=1000):
            img.draw_rectangle(blob.rect(),color = (0,200,200),thickness = 2)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
            cxbB = blob.cx() - 160 #  * blob.pixels()*0.01
            wB = blob.w()

        lineB = img.get_regression(
            [BLACK_THRESHOLD],
            roi=ROIB,
            robust=False
        )

        if lineB:
            img.draw_line(lineB.line(), color=(200, 100, 0), thickness=3)
            angle = lineB.theta()

            x1, y1, x2, y2 = lineB.line()


            dxB = x2 - x1
            dyB = y2 - y1
            last_cxB = cxB
            cxB = (x2+x1)/2
            cyB = (y2+y1)/2


            sB = 90 - math.degrees(math.atan2(abs(dyB), abs(dxB)))

            if y1>y2 and x1>x2:
                sB*=-1
            elif y2>y1 and x2>x1:
                sB*=-1



            print("B", cxB, cyB, sB,end=" ")




        # stats = img.get_statistics(roi=sroi)
        # print(stats)
        # img.draw_rectangle(sroi, color=(255, 0, 0), thickness=3)

        # silver_score = (
        #     abs(stats.l_mean()   - 40) +
        #     abs(stats.l_median() - 38) +
        #     abs(stats.l_stdev()  - 11) +
        #     abs(stats.l_lq()     - 31) +
        #     abs(stats.l_uq()     - 49) +
        #     abs(stats.b_stdev()  - 18)
        # )

        # print("Silver Score:", silver_score)

        # # if silver_score < 35 and stats.l_stdev() > 7 and stats.l_mean() > 30:
        # #     print("SILVER")
        # #     stopMotor()
        # #     pyb.delay(2000)
        # #     rescue()


        sroi = (100, 25, 120, 25)
        stats = img.get_statistics(roi=sroi)
        # print(stats)
        img.draw_rectangle(sroi, color=(255, 0, 0), thickness=3)

        # main silver fingerprint
        silver_score = (
            abs(stats.l_mean()   - 41) +
            abs(stats.l_median() - 38) +
            abs(stats.l_mode()   - 53) +
            abs(stats.l_stdev()  - 11) +
            abs(stats.l_lq()     - 32) +
            abs(stats.l_uq()     - 49)
        )

        print("Silver Score:", silver_score)

        is_silver = (
            silver_score < 35 and

            # silver brightness range
            35 <= stats.l_mean() <= 51 and
            33 <= stats.l_median() <= 49 and

            # IMPORTANT: silver has texture/reflection
            8 <= stats.l_stdev() <= 16 and

            # separates from black
            stats.l_lq() > 23 and
            stats.l_uq() > 40 and

            # separates from white
            stats.l_lq() < 42 and
            stats.l_uq() < 57 and
            stats.l_mean() < 51
        )

        if is_silver:
            print("SILVER")
            stopMotor()
            pyb.delay(2000)
            rescue()

        # silver_score = (
        #     abs(stats.l_mean()   - 27) +
        #     abs(stats.l_median() - 21) +
        #     abs(stats.l_mode()   - 15) +
        #     abs(stats.l_stdev()  - 15) +
        #     abs(stats.l_lq()     - 15) +
        #     abs(stats.l_uq()     - 39)
        # )

        # #print("Silver Score:", silver_score)

        # # is_silver = (
        # #     silver_score < 45 and

        # #     stats.l_mean() < 40 and
        # #     stats.l_median() < 35 and
        # #     stats.l_stdev() > 8 and
        # #     stats.l_lq() < 25 and
        # #     stats.l_uq() < 48
        # # )

        # if is_silver:
        #     print("SILVER")
        #     stopMotor()
        #     pyb.delay(2000)
        #     rescue()

        groi = (50, 50, 220, 50)

        #FOR RED_LINE
        for blob in img.find_blobs([(20, 60, 25, 100, 0, 60)], merge = True, invert = False,roi = groi,pixels_threshold=3000):
            img.draw_rectangle(blob.rect(),color = (0,0,0),thickness = 3)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
            wGOAL = blob.w()

        if wGOAL > 100:
            print("GOAL")
            tank(-30,-30)
            pyb.delay(200)
            stopMotor()
            red_led.on()
            green_led.off()
            blue_led.off()
            time.sleep_ms(5000)

            # Turn all three OFF
            red_led.off()
            green_led.off()
            blue_led.off()
            time.sleep_ms(5000)
            pyb.delay(10000)


        img.draw_rectangle(groi, thickness = 2, color = (255, 0, 0))
        agroi = (20, 80, 280, 50)
        img.draw_rectangle(agroi, color = (255, 0, 0), thickness = 2)
        for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = agroi,pixels_threshold=1000):
            img.draw_rectangle(blob.rect(),color = (0,0,0),thickness = 3)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
            wAG = blob.w()


        for blob in img.find_blobs(green_threshold, merge = True, invert = False,roi = (50, 50, 220, 50), pixels_threshold=950):
            intgrn = True
            img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
            img.draw_rectangle((50, 50, 220, 50), thickness = 2, color= (255,0,0))
            img.draw_cross(blob.cx(),blob.cy(),(0,0,255),size=10)
            grn.append((blob.cx(),blob.cy()))
            tank(20,20)
            pyb.delay(50)
            img = sensor.snapshot()
            img.lens_corr()
            img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
            for blob in img.find_blobs(green_threshold, merge = True, invert = False,roi = (50, 50, 220, 50), pixels_threshold=950):
                img.draw_rectangle(blob.rect(),color = (0,255,0),thickness = 2)
                img.draw_cross(blob.cx(),blob.cy(),(0,0,255),size=10)
                grn.append((blob.cx(),blob.cy()))

        for f in grn:
            print(f[0],cxF)
            if f[0]<cxF:
                lg=1
            else:
                rg=1

        print(grn)

        if wAG > 100 and (lg or rg):
            stopMotor()
            print("AGAGAGAGGAGAGAGAGAGAGAGAGAAGG")
            tank(-40,-40)
            pyb.delay(300)
            abc = True
            while abc:
                img = sensor.snapshot()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                img = img.lens_corr()
                img.draw_rectangle(ROIB, color=(0, 0, 255), thickness=1)
                lineB = img.get_regression(
                    [BLACK_THRESHOLD],
                    roi=ROIB,
                    robust=False
                )
                if lineB:
                    img.draw_line(lineB.line(), color=(255, 0, 0), thickness=3)
                    angle = lineB.theta()

                    x1, y1, x2, y2 = lineB.line()


                    dxB = x2 - x1
                    dyB = y2 - y1
                    cxB = (x2+x1)/2
                    cyB = (y2+y1)/2
                    last_cxB = cxB

                    sB = 90 - math.degrees(math.atan2(abs(dyB), abs(dxB)))

                    if y1>y2 and x1>x2:
                        sB*=-1
                    elif y2>y1 and x2>x1:
                        sB*=-1
                    #print("B", cxB, cyB, sB,end=" ")
                    sB=int(3*sB)
                    tank(sB,-sB)
                    pyb.delay(30)
                    if abs(sB)<15:
                        ghi = True
                        tank(60,60)
                        pyb.delay(300)
                        while ghi:
                            img = sensor.snapshot()
                            img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                            img = img.lens_corr()
                            img.draw_rectangle(ROIB, color=(0, 0, 255), thickness=1)
                            for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
                                img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                                ghi = False
                        stopMotor()
                        abc=False







        elif rg and lg:
            print("Double_Green")
            tank(20,20)
            pyb.delay(0)
            tank(-100, 100)
            pyb.delay(1700)
            abc = True
            while abc:
                img = sensor.snapshot()
                img.lens_corr()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                tank(-90,90)
                for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = (135,40,50,50),pixels_threshold=500):
                    img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                    abc = False
            tank(50,50)
            pyb.delay(150)

        elif lg:
            print("Left_Green")
            stopMotor()
            pyb.delay(100)
            leftgg = True
            # while leftgg:
                # tank(35, 35)

                # img3 = sensor.snapshot()
                # img3 = img3.gamma_corr(gamma=1, contrast=1, brightness=0.1)
                # img3.lens_corr()
                # img3.draw_rectangle(ROIF, thickness = 2, color= (255,0,0))

                # img3.draw_rectangle([30,120,50,50], color=(0, 0, 255), thickness=2)
                # img3.draw_rectangle([240,120,50,50], color=(0, 0, 255), thickness=2)
                # img.draw_rectangle([135,40,50,50], thickness = 1, color = (255, 0, 0))

                # img3.draw_rectangle(roi2, color=(255, 0, 0), thickness = 2)

                # blobs = img3.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[30,120,50,50], pixels_threshold=800)
                # blobs2 = img3.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[240,120,50,50], pixels_threshold=800)

                # for blob in blobs:
                    # img3.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
                    # img3.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
                    # leftgg = False
                # for blob in blobs2:
                    # img3.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
                    # img3.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
                    # leftgg = False

            tank(40, 40)
            pyb.delay(100)
            # pyb.delay(100)
            tank(-100,100)
            pyb.delay(500)
            abc = True
            while abc:
                img = sensor.snapshot()
                img.lens_corr()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                img.draw_rectangle([135,10,50,50], thickness = 1, color = (255, 0, 0))
                tank(-100,100)
                for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = (135,10,50,50),pixels_threshold=1000):
                    img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                    abc = False
            tank(50, 50)
            pyb.delay(200)

        elif rg:
            print("Right_Green")
            stopMotor()
            rightgg = True
            # while rightgg:
            #     tank(35, 35)
            #     bwgr = 0

            #     img4 = sensor.snapshot()
            #     img4 = img4.gamma_corr(gamma=1, contrast=1, brightness=0.1)
            #     img4.lens_corr()

            #     img4.draw_rectangle([0,160,50,50], color=(0, 0, 255), thickness=2)
            #     img4.draw_rectangle([270,160,50,50], color=(0, 0, 255), thickness=2)

            #     img4.draw_rectangle([135,40,50,50], thickness = 1, color = (255, 0, 0))

            #     #img3.draw_rectangle(roi2, color=(255, 0, 0), thickness = 2)

            #     blobs3 = img4.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[30,160,50,50], pixels_threshold=800)
            #     blobs4 = img4.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[240,160,50,50], pixels_threshold=800)

            #     for blob in blobs3:
            #         img4.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
            #         img4.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
            #         rightgg = False
            #     for blob in blobs4:
            #         img4.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
            #         img4.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
            #         rightgg = False

            tank(40,40)
            pyb.delay(125)
            tank(100,-100)
            pyb.delay(375)
            abc = True
            a = 0
            while abc:
                a+=1
                img = sensor.snapshot()
                img.lens_corr()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                img.draw_rectangle([135,10,50,50], thickness = 1, color = (255, 0, 0))
                tank(100,-100)
                for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = (135,10,50,50),pixels_threshold=1000):
                    img.draw_rectangle(blob.rect(),color = (0,0,255),thickness = 2)
                    img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                    abc = False
            tank(50,50)
            pyb.delay(200)

        wT,wL,wR, hL, hR = 0,0,0,0,0

        #TOPROIFLAT
        for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = [45,0,230,15],pixels_threshold=300):
            img.draw_rectangle(blob.rect(),color = (255,255,0),thickness = 2)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
             #  * blob.pixels()*0.01
            wT = blob.w()
        #img.draw_rectangle([10,40,20,70],color = (255,0,0),thickness = 2)
        #LEFTROIFLAT
        for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = [10,40,20,70],pixels_threshold=400):
            img.draw_rectangle(blob.rect(),color = (255,255,0),thickness = 2)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
             #  * blob.pixels()*0.01
            wL = blob.w()
            hL = blob.h()
        #RIGHTROIFLAT
        for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = [290,40,20,70],pixels_threshold=400):
            img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
            img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
             #  * blob.pixels()*0.01
            wR = blob.w()
            hR = blob.h()

        # if wT>0 and (wL>0 or wR>0):
        #     stopMotor()
        #     pyb.delay(500)
        #     tank(50,50)
        #     pyb.delay(300)

        # if((hL > 30 or hR > 30) and wT > 20):
        #     print("EMPTY INTER")
        #     stopMotor()
        #     pyb.delay(100)
        #     tank(50, 50)
        #     pyb.delay(300)



        if abs(sF)>80 and not wF and wB<70:
            tank(-50,-50)
            print("\nGAP\n")
            pyb.delay(100)
            abc = True
            while abc:
                img = sensor.snapshot()
                img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                img = img.lens_corr()
                img.draw_rectangle(ROIB, color=(0, 0, 255), thickness=1)
                lineB = img.get_regression(
                    [BLACK_THRESHOLD],
                    roi=ROIB,
                    robust=False
                )
                if lineB:
                    img.draw_line(lineB.line(), color=(255, 0, 0), thickness=3)
                    angle = lineB.theta()

                    x1, y1, x2, y2 = lineB.line()


                    dxB = x2 - x1
                    dyB = y2 - y1
                    cxB = (x2+x1)/2
                    cyB = (y2+y1)/2
                    last_cxB = cxB

                    sB = 90 - math.degrees(math.atan2(abs(dyB), abs(dxB)))

                    if y1>y2 and x1>x2:
                        sB*=-1
                    elif y2>y1 and x2>x1:
                        sB*=-1
                    #print("B", cxB, cyB, sB,end=" ")
                    sB=int(3*sB)
                    tank(sB,-sB)
                    pyb.delay(30)
                    if abs(sB)<15:
                        ghi = True
                        tank(60,60)
                        pyb.delay(300)
                        while ghi:
                            img = sensor.snapshot()
                            img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
                            img = img.lens_corr()
                            img.draw_rectangle(ROIF, color=(0, 0, 255), thickness=1)
                            for blob in img.find_blobs([BLACK_THRESHOLD], merge = True, invert = False,roi = ROIF,pixels_threshold=1000):
                                img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                                ghi = False
                        stopMotor()
                        abc=False


        if wF>190 and abs(sF)>80:
            tank(50,50)
            #print("full inter no green -----")
            pyb.delay(150)

        if wF:
            corr = (cxF - 160)/2 + sF
            corr = int(corr*2)
            print("\ncorr ",corr)
            tank(60+corr, 60-corr)
        else:
            corr = (cxbB)/1
            corr = int(corr*4)
            print("\ncorr ",corr)
            tank(40+corr, 40-corr)
