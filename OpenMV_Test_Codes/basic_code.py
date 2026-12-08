import sensor, image, time
from pyb import Pin, Timer

# =========================================================
# CAMERA
# =========================================================
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)      # 320x240
sensor.skip_frames(time=1500)

sensor.set_vflip(True)
sensor.set_hmirror(True)

sensor.set_auto_gain(False)
sensor.set_auto_whitebal(False)

clock = time.clock()

while True:

    clock.tick()
    img = sensor.snapshot()
    img = img.crop(roi=[93,93,134,134])
    print("FPS:", clock.fps())
