import sensor, image, time
from pyb import Pin, Timer
import pyb, math, tf, uos, gc,ml

# =========================================================
# CAMERA
# =========================================================
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA) # 320x240
#sensor.set_windowing(96, 96)
sensor.skip_frames(time=1500)

sensor.set_vflip(True)
sensor.set_hmirror(True)

sensor.set_auto_gain(True)
sensor.set_auto_whitebal(True)

clock = time.clock()

net = None
labels = None
min_confidence = 0.65


IN1 = Pin("P3", Pin.IN, Pin.PULL_NONE)
IN2 = Pin("P4", Pin.IN, Pin.PULL_NONE)

out = Pin("P5", Pin.OUT_PP)

out.low()

try:

    # load the model, alloc the model file on the heap if we have at least 64K free after loading
    #net1 = tf.load("trained.tflite", load_to_fb=uos.stat('trained.tflite')[6] > (gc.mem_free() - (64*1024)))
    net = ml.Model("trained.tflite", load_to_fb=uos.stat('trained.tflite')[6] > (gc.mem_free() - (64*1024)))
    pass
except Exception as e:
    raise Exception('test (' + str(e) + ')')

try:
    labels = [line.rstrip('\n') for line in open("labels.txt")]
except Exception as e:
    raise Exception('Failed to load "labels.txt", did you copy the .tflite and labels.txt file onto the mass-storage device? (' + str(e) + ')')

colors = [
    (0,   0,   255),
    (  255, 0,   0),
    (0, 255,   0),
    (  120,   255, 255),
    (255,   0, 255),
    (  0, 255, 255),
    (255, 255, 255),
]

threshold_list = [(math.ceil(min_confidence * 255), 255)]

def fomo_post_process(model, inputs, outputs):
    ob, oh, ow, oc = model.output_shape[0]

    x_scale = inputs[0].roi[2] / ow
    y_scale = inputs[0].roi[3] / oh

    scale = min(x_scale, y_scale)

    x_offset = ((inputs[0].roi[2] - (ow * scale)) / 2) + inputs[0].roi[0]
    y_offset = ((inputs[0].roi[3] - (ow * scale)) / 2) + inputs[0].roi[1]

    l = [[] for i in range(oc)]

    for i in range(oc):
        img = image.Image(outputs[0][0, :, :, i] * 255)
        blobs = img.find_blobs(
            threshold_list, x_stride=1, y_stride=1, area_threshold=1, pixels_threshold=1
        )
        for b in blobs:
            rect = b.rect()
            x, y, w, h = rect
            score = (
                img.get_statistics(thresholds=threshold_list, roi=rect).l_mean() / 255.0
            )
            x = int((x * scale) + x_offset)
            y = int((y * scale) + y_offset)
            w = int(w * scale)
            h = int(h * scale)
            l[i].append((x, y, w, h, score))
    return l

ledr = pyb.LED(1)
ledg = pyb.LED(2)
ledb = pyb.LED(3)

val = "f"


while True:
    img = sensor.snapshot()
    img = img.lens_corr()

    for blob in img.find_blobs([(10, 40, -5, -40, 10, 40)], merge = True, invert = False,roi = (0, 50, 320, 190),pixels_threshold=1200):
        img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
        cx = blob.x()+blob.w()//2
        img.draw_cross(cx,blob.cy(),(0,0,255),size=10)
        if (blob.w()>blob.h()*4 or blob.w()>280) and abs(cx-160)<25:
            ledg.on()
            out.high()
        else:
            ledg.off()
            out.low()

    # elif IN1.value() and not IN2.value():
    #     for blob in img.find_blobs([(10, 40, -25, 5, 0, 25)], merge = True, invert = False,roi = (0, 50, 320, 190),pixels_threshold=1200):
    #         img.draw_rectangle(blob.rect(),color = (255,0,0),thickness = 2)
    #         cx = blob.x()+blob.w()//2
    #         img.draw_cross(cx,blob.cy(),(0,0,255),size=10)
    #         if (blob.w()>blob.h()*4 or blob.w()>280) and abs(cx-160)<25:
    #             ledg.on()
    #             out.high()
    #         else:
    #             ledg.off()
    #             out.low()

