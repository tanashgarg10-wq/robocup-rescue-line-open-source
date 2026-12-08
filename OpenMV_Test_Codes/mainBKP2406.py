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


BLACK_THRESHOLD = (5, 20, -15, 5, -4, 15)
BLACK_THRESHOLD2 = (5, 50, -15, 5, -4, 15)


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
    if p1>35:
        p1=35
    if p1<-35:
        p1=-35
    if p2>35:
        p2=35
    if p2<-35:
        p2=-35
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

green_threshold = [(18, 60, -50, -12, 12, 50)]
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
        print("Roll: ",roll," pitch: ",pitch," TOF:", tof1)

        buf = buf[3:]

rampState = 0


# while True:

#     tank(70, 70)
while True:
    Gyro()
    time.sleep_ms(1)
    print("1: ", tof1)

    if (50 > roll and roll > 15) and rampState != 1:
        tank(-5, -5)
        time.sleep(1)
        print("Dramp", roll)
        rampState = 1

    if (-3 < roll < 3) and rampState == 1:
        rampState = 0

    if (roll < -8 and roll > -50) and rampState != 2:
        print("Uramp", roll)
        rampState = 2

    if (-3 < roll < 3) and rampState == 2:
        rampState = 0

    #print("r",roll, "p", pitch)
    clock.tick()
    d5,s5,cx5,w5,dR,sR,cxR,wR,dL,sL,cxL,wL,wG, lg, rg = 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
    grn = []
    print("-----")

    img = sensor.snapshot()

    img = img.gamma_corr(gamma=1, contrast=1, brightness=0.1)
    img = img.lens_corr()

    sroi = (100,70,120,25)

    stats = img.get_statistics(roi = sroi)
    img.draw_rectangle(sroi, color = (255, 0, 0), thickness = 3)
    #print(stats)
    silver_score = (abs(stats.l_mean()   - 92) +abs(stats.l_median() - 98) +abs(stats.l_mode()   - 100) + abs(stats.l_lq()     - 86) + abs(stats.l_uq()     - 100))
    print("Silver Score: ", silver_score)

    if silver_score < 50:
        print("SILVER")
        stopMotor()
        pyb.delay(10000)

    # if(abs(stats.l_mode()-31)<7 and abs(stats.stdev()-13)<5 and abs(stats.l_min()-24)<7):
    #     print("SILVER")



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
    sB = 0
    cxF = 160


    if((tof1 < 100) and not (wR>0 or wL>0)):
        tank(-40,-40)
        pyb.delay(200)
        tank(-70,70)
        pyb.delay(1000)
        tank(70,12)
        pyb.delay(3000)
        abc = True
        while abc:
            tank(70,10)
            img = sensor.snapshot()
            img = img.gamma_corr(gamma=1, contrast=1, brightness=0.1)
            img = img.lens_corr()
            img.draw_rectangle([255,130,50,50], color=(0, 0, 255), thickness=2)
            for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = [255,130,50,50],pixels_threshold=400):
                img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                abc = False

        tank(-50,50)
        pyb.delay(800)
        stopMotor()
        if uart.any():
            uart.read()



    # img.draw_rectangle(([50,10,220,20]), thickness = 2, color=(255,0,0))
    # img.draw_rectangle(([50,50,220,20]), thickness = 2, color=(255,0,0))
    #FOR T_INTER
    for blob in img.find_blobs([(5, 15, -10, 5, -4, 10)], merge = True, invert = False,roi = [50,10,220,20],pixels_threshold=400):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        d5 = blob.cx()- 160 #  * blob.pixels()*0.01
        s5 = blob.w()/blob.h()
        cx5 = blob.cx()
        w5 = blob.w()
        p_gap = 1

    #FOR RED_LINE
    for blob in img.find_blobs([(20, 65, 40, 100, 0, 60)], merge = True, invert = False,roi = ROIF,pixels_threshold=3000):
        img.draw_rectangle(blob.rect(),color = (0,0,0),thickness = 3)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        dG = blob.cx()- 160 #  * blob.pixels()*0.01
        sG = blob.w()/blob.h()
        cxG = blob.cx()
        wG = blob.w()
        p_gap = 1
    for blob in img.find_blobs([(0, 40, -40, 25, -20, 40)], merge = True, invert = False,roi = ROIR,pixels_threshold=400):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        dR = blob.cx()- 160 #  * blob.pixels()*0.01
        sR = blob.w()/blob.h()
        cxR = blob.cx()
        wR = blob.w()
        p_gap = 1
    # for blob in img.find_blobs([(20, 60, -10, 25, -20, 20)], merge = True, invert = False,roi = ROIL,pixels_threshold=400):
    #     img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
    #     img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
    #     print("SILVERSILVERSILVERSILVER")
    #     print("SILVERSILVERSILVERSILVER")
    #     print("SILVERSILVERSILVERSILVER")
    #     print("SILVERSILVERSILVERSILVER")
    #     print("SILVERSILVERSILVERSILVER")
    #     print("SILVERSILVERSILVERSILVER")
    #     print("SILVERSILVERSILVERSILVER")
    #     print("SILVERSILVERSILVERSILVER")
    #     stopMotor()
    #     time.sleep(10)

    for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = ROIL,pixels_threshold=700):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
        dL = blob.cx()- 160 #  * blob.pixels()*0.01
        sL = blob.w()/blob.h()
        cxL = blob.cx()
        wL = blob.w()
        p_gap = 1

    if wG>0:
        print("GOAL")
        stopMotor()
        pyb.delay(10000)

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
    corr = int(corr*2)
    print("\n",corr)

   # img.draw_rectangle(roi=(50, 50, 220, 50), color=(255, 0, 0), thickness=2)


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


    #print(grn)
    for f in grn:
        print(f[0],cxF)
        if f[0]<cxF:
            lg=1
        else:
            rg=1
    if rg and lg:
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
        tank(20,20)
        pyb.delay(150)

    elif lg:
        print("Left_Green")
        stopMotor()
        pyb.delay(100)
        leftgg = True
        while leftgg:
            tank(35, 35)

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

        # tank(20, 20)
        # pyb.delay(300)
        # pyb.delay(100)
        tank(-50,50)
        pyb.delay(500)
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
        tank(30, 30)
        pyb.delay(200)



    elif rg:
        print("Right_Green")
        stopMotor()
        rightgg = True
        while rightgg:
            tank(35, 35)
            bwgr = 0

            img4 = sensor.snapshot()
            img4 = img4.gamma_corr(gamma=1, contrast=1, brightness=0.1)
            img4.lens_corr()

            img4.draw_rectangle([0,160,50,50], color=(0, 0, 255), thickness=2)
            img4.draw_rectangle([270,160,50,50], color=(0, 0, 255), thickness=2)

            img4.draw_rectangle([135,40,50,50], thickness = 1, color = (255, 0, 0))

            #img3.draw_rectangle(roi2, color=(255, 0, 0), thickness = 2)

            blobs3 = img4.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[30,160,50,50], pixels_threshold=800)
            blobs4 = img4.find_blobs([BLACK_THRESHOLD2], merge=True, invert=False, roi=[240,160,50,50], pixels_threshold=800)

            for blob in blobs3:
                img4.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
                img4.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
                rightgg = False
            for blob in blobs4:
                img4.draw_rectangle(blob.rect(), color=(255, 0, 0), thickness=2)
                img4.draw_cross(blob.cx(), blob.cy(), color=(0, 255, 0), size=10)
                rightgg = False

        pyb.delay(0)
        tank(50,-50)
        pyb.delay(800)
        abc = True
        a = 0
        while abc:
            a+=1
            img = sensor.snapshot()
            img.lens_corr()
            img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)
            img.draw_rectangle([135,40,50,50], thickness = 1, color = (255, 0, 0))
            tank(50,-50)
            for blob in img.find_blobs([BLACK_THRESHOLD2], merge = True, invert = False,roi = (135,40,50,50),pixels_threshold=1000):
                img.draw_rectangle(blob.rect(),color = (0,0,255),thickness = 2)
                img.draw_cross(blob.cx(),blob.cy(),(0,255,0),size=10)
                abc = False
        tank(40,40)
        pyb.delay(220)






    # if not lg and not rg and abs(sB)>82 and w5>0 and w5<60  and wR>0:
    #     print("empty inter")
    #     stopMotor()
    #     pyb.delay(500)
    #     tank(25,25)
    #     pyb.delay(250)


    # if not lg and not rg and abs(sB)>82 and w5>0 and w5<60  and wL>0:
    #     print("empty inter")
    #     stopMotor()
    #     pyb.delay(500)
    #     tank(25,25)
    #     pyb.delay(250)

    if(angle<91 and angle > 87):
        tank(40, 40)
        pyb.delay(100)


    if not lg and not rg and abs(sB)>82 and w5>0 and w5<60 and (wR>0 or wL>0):

        print("EMPTY INTERSECTION")
        stopMotor()
        pyb.delay(300)
        tank(35,35)
        pyb.delay(300)

        # green_after_inter = False
        # start = pyb.millis()

        # while pyb.elapsed_millis(start) < 300:
        #     tank(35,35)

        #     img2 = sensor.snapshot()
        #     img2 = img2.gamma_corr(gamma=1, contrast=1, brightness=0.1)
        #     img2 = img2.lens_corr()

        #     greens = img2.find_blobs(
        #         green_threshold,
        #         roi=(50,50,220,50),
        #         pixels_threshold=1300,
        #         merge=True
        #     )

        #     if greens:
        #         green_after_inter = True
        #         break

        # if green_after_inter:
        #     print("GREEN AFTER EMPTY INTERSECTION")

        #     while True:
        #         tank(35,35)

        #         img2 = sensor.snapshot()
        #         img2 = img2.gamma_corr(gamma=1, contrast=1, brightness=0.1)
        #         img2 = img2.lens_corr()

        #         greens = img2.find_blobs(
        #             green_threshold,
        #             roi=(50,50,220,50),
        #             pixels_threshold=1300,
        #             merge=True
        #         )

        #         if not greens:
        #             break

        #     tank(35,35)
        #     pyb.delay(150)

        # continue


    # if not lineF:
    #     stopMotor()
    #     pyb.delay(500)
    #     while True:
    #         tank(50, 50)

    #         img_gap = sensor.snapshot()
    #         img_gap = img_gap.gamma_corr(gamma=1, contrast=1, brightness=0.1)
    #         img_gap = img_gap.lens_corr()

    #         img_gap.draw_rectangle(ROIF, color=(0, 0, 255), thickness=2)

    #         front_line = img_gap.get_regression(
    #             [BLACK_THRESHOLD],
    #             roi=ROIF,
    #             robust=False
    #         )

    #         if front_line:
    #             img_gap.draw_line(front_line.line(), color=(255, 0, 0), thickness=3)
    #             print("LINE FOUND - GAP CLEARED")
    #             break

    #     tank(30, 30)
    #     pyb.delay(100)

    # # if not lineF:
    # #     print("GAP DETECTED")

    # #     gap_error = 0

    # #     while True:

    # #         tank(-30, -30)   # ONLY GO BACK

    # #         img_gap = sensor.snapshot()
    # #         img_gap = img_gap.gamma_corr(gamma=1, contrast=1, brightness=0.1)
    # #         img_gap = img_gap.lens_corr()

    # #         blobs = img_gap.find_blobs(
    # #             [BLACK_THRESHOLD2],
    # #             roi=ROIB,
    # #             pixels_threshold=700,
    # #             merge=True
    # #         )

    # #         if blobs:
    # #             biggest = max(blobs, key=lambda b: b.pixels())

    # #             img_gap.draw_rectangle(biggest.rect(), color=(255,0,0), thickness=2)
    # #             img_gap.draw_cross(biggest.cx(), biggest.cy(), color=(0,255,0), size=10)

    # #             gap_error = biggest.cx() - 160

    # #             print("GAP ERROR =", gap_error)

    # #             break

    # #     stopMotor()
    # else:

    #     if rampState==0:
    #         tank(60+corr,60 - corr)
    #     elif rampState == 1:
    #         tankD(20+corr,20-corr)
    #     else:
    #         tank(80 + int(corr*0.6), 80 - int(corr*0.6))


    # if (not lineF) or (angle < 91 and angle > 87):


    #     print("GAP")
    #     corr_gap = int(sB * 1.2)
    #     print("BOTTOM ANGLE:", sB, "CORR:", corr_gap)

    #     if abs(sB) > 5:
    #         tank(corr_gap, -corr_gap)
    #         pyb.delay(250)

    #     stopMotor()
    #     pyb.delay(100)

    #     continue
    # else:
    #     if rampState == 0:
    #         tank(60+corr, 60-corr)
    #     elif rampState == 1:
    #         tankD(20+corr,20-corr)
    #     else:
    #         tank(70 + int(corr*0.8), 70 - int(corr*0.8))

    # if (not lineF) or (angle < 91 and angle > 87):

    #     print("GAP ALIGN")

    #     while True:
    #         img = sensor.snapshot()
    #         img.lens_corr()
    #         img = img.gamma_corr(gamma=1,contrast=1,brightness=0.1)

    #         # get bottom ROI regression again every frame
    #         lineB = img.get_regression([(0, 35, -40, 25, -20, 40)],roi=ROIB,robust=True)

    #         if lineB:
    #             img.draw_line(lineB.line(), color=(255, 0, 0), thickness=3)

    #             x3, y3, x4, y4 = lineB.line()

    #             dxB = x4 - x3
    #             dyB = y4 - y3
    #             cxB = (x3+x4)/2
    #             cyB = (y3+y4)/2


    #             sB = math.degrees(math.atan2(abs(dyB), abs(dxB)))

    #             if y3>y4 and x3>x4:
    #                 sB*=-1
    #             elif y4>y3 and x4>x3:
    #                 sB*=-1

    #             # convert angle to error around 90
    #             sB = sB - 90
    #             print(sB)



    #             corr_gap = int(sB * 1.2)

    #             print("BOTTOM ERROR:", sB, "CORR:", corr_gap)

    #             # exit when almost straight
    #             if abs(sB) <= 3:
    #                 stopMotor()
    #                 pyb.delay(100)
    #                 break

    #             tank(corr_gap, -corr_gap)
    #             pyb.delay(50)

    #     continue
    #else:
    if rampState == 0:
        tank(60+corr, 60-corr)
    elif rampState == 1:
        tankD(20+corr,20-corr)
    else:
        tank(70 + int(corr*0.8), 70 - int(corr*0.8))


    # if (not lineF) or (angle < 91 and angle > 87):

    #     print("GAP ALIGN")

    #     while True:
    #         img = sensor.snapshot()
    #         img.lens_corr()
    #         img = img.gamma_corr(gamma=1, contrast=1, brightness=0.1)

    #         lineB = img.get_regression(
    #             [(0, 35, -40, 25, -20, 40)],
    #             roi=ROIB,
    #             robust=True
    #         )

    #         if lineB:
    #             img.draw_line(lineB.line(), color=(255, 0, 0), thickness=3)

    #             x1, y1, x2, y2 = lineB.line()

    #             dx = x2 - x1
    #             dy = y2 - y1

    #             if abs(dy) < 5:
    #                 stopMotor()
    #                 pyb.delay(50)
    #                 break

    #             error = int((dx * 100) / dy)

    #             print("GAP ERROR:", error)

    #             if abs(error) <= 5:
    #                 stopMotor()
    #                 pyb.delay(100)
    #                 break

    #             corr_gap = int(error * 0.8)

    #             if corr_gap > 35:
    #                 corr_gap = 35
    #             elif corr_gap < -35:
    #                 corr_gap = -35

    #             tank(-corr_gap, corr_gap)
    #             pyb.delay(40)

    #         else:
    #             stopMotor()
    #             pyb.delay(50)
    #             break

    #     continue

    # else:
    #     if rampState == 0:
    #         tank(60+corr, 60-corr)
    #     elif rampState == 1:
    #         tankD (20+corr,20-corr)
    #     else:
    #         tank(70 + int(corr*0.8), 70 - int(corr*0.8))
