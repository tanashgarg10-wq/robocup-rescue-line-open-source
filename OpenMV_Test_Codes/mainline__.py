# =========================================
# OPENMV H7+ LINE FOLLOWING
# FINAL MOTOR MAPPING
# =========================================

import sensor, image, time
from pyb import Pin, Timer, UART

# =========================================
# CAMERA
# =========================================

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.set_windowing((320, 240))

sensor.skip_frames(time=2000)

sensor.set_vflip(True)
sensor.set_hmirror(True)

sensor.set_auto_gain(True)
sensor.set_auto_whitebal(True)

clock = time.clock()

# =========================================
# UART FROM PICO
# U = UPHILL
# D = DOWNHILL
# F = FLAT
# =========================================

uart = UART(1, 115200, timeout_char=10)

ramp_state = "F"

# =========================================
# MOTOR PINS
# =========================================

AIN1 = Pin("P2", Pin.OUT_PP)
AIN2 = Pin("P9", Pin.OUT_PP)

BIN1 = Pin("P4", Pin.OUT_PP)
BIN2 = Pin("P5", Pin.OUT_PP)

STBY = Pin("P3", Pin.OUT_PP)

# =========================================
# PWM
# =========================================

timer = Timer(4, freq=1000)

PWMA = timer.channel(1, Timer.PWM, pin=Pin("P7"))
PWMB = timer.channel(2, Timer.PWM, pin=Pin("P8"))

# =========================================
# SPEEDS
# =========================================

BASE_SPEED_FLAT = 45
BASE_SPEED_UP   = 65
BASE_SPEED_DOWN = 31

MAX_SPEED = 60
KP = 1

# =========================================
# THRESHOLD
# =========================================

THRESHOLD = [(0, 20, -20, 5, -5, 20)]

# =========================================
# ROIS
# =========================================

roi1 = (0,   0, 320, 48)
roi2 = (0,  48, 320, 48)
roi3 = (0,  96, 320, 48)
roi4 = (0, 144, 320, 48)
roi5 = (0, 192, 320, 48)

# =========================================
# UTILS
# =========================================

def clamp(v, lo, hi):
    if v < lo:
        return lo
    if v > hi:
        return hi
    return v

# =========================================
# MOTOR CONTROL
# =========================================

def stop():

    PWMA.pulse_width_percent(0)
    PWMB.pulse_width_percent(0)

    AIN1.low()
    AIN2.low()

    BIN1.low()
    BIN2.low()

    STBY.low()

# -----------------------------------------
# A MOTOR = RIGHT
# B MOTOR = LEFT
# -----------------------------------------

def right_motor(speed):

    speed = int(speed)

    if speed > 0:
        AIN1.low()
        AIN2.high()

    elif speed < 0:
        AIN1.high()
        AIN2.low()

    else:
        AIN1.low()
        AIN2.low()

    PWMA.pulse_width_percent(abs(speed))

def left_motor(speed):

    speed = int(speed)

    # YOUR FIXED DIRECTION
    if speed > 0:
        BIN1.high()
        BIN2.low()

    elif speed < 0:
        BIN1.low()
        BIN2.high()

    else:
        BIN1.low()
        BIN2.low()

    PWMB.pulse_width_percent(abs(speed))

def drive(left, right):

    STBY.high()

    left_motor(left)
    right_motor(right)

# =========================================
# UART RAMP READING
# =========================================

def read_ramp_state():

    global ramp_state

    if uart.any():

        try:
            msg = uart.readline()

            if msg:

                msg = msg.decode().strip()

                if msg in ["U", "D", "F"]:
                    ramp_state = msg

        except:
            pass

# =========================================
# BASE SPEED
# =========================================

def get_base_speed():

    if ramp_state == "U":
        return BASE_SPEED_UP

    elif ramp_state == "D":
        return BASE_SPEED_DOWN

    else:
        return BASE_SPEED_FLAT

# =========================================
# LINE DETECTION
# =========================================

def get_error(img, roi):

    blobs = img.find_blobs(
        THRESHOLD,
        roi=roi,
        merge=True,
        pixels_threshold=120,
        area_threshold=120
    )

    if blobs:

        b = max(blobs, key=lambda x: x.pixels())

        img.draw_rectangle(b.rect(), color=(255,0,0))
        img.draw_cross(b.cx(), b.cy(), color=(0,255,0))

        return b.cx() - 160

    else:
        return None

# =========================================
# MAIN LOOP
# =========================================

while True:

    clock.tick()

    read_ramp_state()

    img = sensor.snapshot()

    # DEBUG ROIS
    img.draw_rectangle(roi1, color=(0,0,255))
    img.draw_rectangle(roi2, color=(0,0,255))
    img.draw_rectangle(roi3, color=(0,0,255))
    img.draw_rectangle(roi4, color=(0,0,255))
    img.draw_rectangle(roi5, color=(0,0,255))

    # GET ERRORS
    e1 = get_error(img, roi1)
    e2 = get_error(img, roi2)
    e3 = get_error(img, roi3)
    e4 = get_error(img, roi4)
    e5 = get_error(img, roi5)

    total = 0
    weight = 0

    if e1 is not None:
        total += e1 * 1
        weight += 1

    if e2 is not None:
        total += e2 * 2
        weight += 2

    if e3 is not None:
        total += e3 * 3
        weight += 3

    if e4 is not None:
        total += e4 * 4
        weight += 4

    if e5 is not None:
        total += e5 * 5
        weight += 5

    # =====================================
    # FOLLOW LINE
    # =====================================

    if weight > 0:

        error = total / weight

        turn = error * KP

        base_speed = get_base_speed()

        left_speed  = -(base_speed - turn)
        right_speed = -(base_speed + turn)

        left_speed  = clamp(left_speed, -MAX_SPEED, MAX_SPEED)
        right_speed = clamp(right_speed, -MAX_SPEED, MAX_SPEED)

        drive(left_speed, right_speed)

        print(
            "RAMP:", ramp_state,
            "ERR:", error,
            "L:", left_speed,
            "R:", right_speed,
            "FPS:", clock.fps()
        )

    else:

        stop()

        print(
            "NO LINE",
            "RAMP:", ramp_state,
            "FPS:", clock.fps()
        )
