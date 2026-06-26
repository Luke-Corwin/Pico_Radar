from machine import Pin, PWM, I2C
import utime
from ssd1306 import SSD1306_I2C

# ── Existing ──────────────────────────────────────────────────────
servo = PWM(Pin(15))
servo.freq(50)
trigger = Pin(3, Pin.OUT)
echo    = Pin(2, Pin.IN)

# ── New ───────────────────────────────────────────────────────────
pir       = Pin(16, Pin.IN)
led_green = Pin(12, Pin.OUT)
led_red   = Pin(13, Pin.OUT)
buzzer    = Pin(14, Pin.OUT)
i2c       = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
oled      = SSD1306_I2C(128, 64, i2c)

MAX_DIST = 80   # cm — detections beyond this are ignored

# ─────────────────────────────────────────────────────────────────
def set_angle(angle):
    duty = int(1638 + (angle / 180) * 6553)
    servo.duty_u16(duty)

def read_distance():
    trigger.low();  utime.sleep_us(2)
    trigger.high(); utime.sleep_us(10); trigger.low()

    timeout = utime.ticks_us()
    while echo.value() == 0:
        if utime.ticks_diff(utime.ticks_us(), timeout) > 30000:
            return -1
        pulse_start = utime.ticks_us()

    timeout = utime.ticks_us()
    while echo.value() == 1:
        if utime.ticks_diff(utime.ticks_us(), timeout) > 30000:
            return -1
        pulse_end = utime.ticks_us()

    duration = utime.ticks_diff(pulse_end, pulse_start)
    return round(duration * 0.0343 / 2, 1)

def update_oled(angle, distance, pir_active):
    oled.fill(0)
    detected = (0 < distance <= MAX_DIST) or pir_active

    if detected:
        oled.text("!! MOTION !!", 16, 4, 1)
        if pir_active and not (0 < distance <= MAX_DIST):
            oled.text("PIR triggered", 8, 20, 1)
        if 0 < distance <= MAX_DIST:
            oled.text("{} cm away".format(distance), 16, 20, 1)
            oled.text("at {}deg".format(angle), 28, 32, 1)
    else:
        oled.text("-- CLEAR --", 20, 4, 1)
        if distance > 0:
            oled.text("{} cm".format(distance), 44, 20, 1)
        oled.text("{}deg".format(angle), 48, 32, 1)

    oled.show()

def handle_alert(detected):
    led_red.value(1 if detected else 0)
    led_green.value(0 if detected else 1)
    if detected:
        buzzer.value(1); utime.sleep_ms(60); buzzer.value(0)

# ── Startup ───────────────────────────────────────────────────────
led_green.value(1)
oled.fill(0)
oled.text("Radar online", 14, 28, 1)
oled.show()
set_angle(90)
utime.sleep(2)

# ── Main loop ─────────────────────────────────────────────────────
while True:
    for angle in range(0, 181, 5):
        set_angle(angle)
        utime.sleep_ms(50)
        distance  = read_distance()
        pir_active = pir.value()
        detected  = (0 < distance <= MAX_DIST) or pir_active

        if distance > 0:
            print("{},{}".format(angle, distance))   # feeds radar.py

        handle_alert(detected)
        update_oled(angle, distance, pir_active)

    for angle in range(180, -1, -5):
        set_angle(angle)
        utime.sleep_ms(50)
        distance  = read_distance()
        pir_active = pir.value()
        detected  = (0 < distance <= MAX_DIST) or pir_active

        if distance > 0:
            print("{},{}".format(angle, distance))

        handle_alert(detected)
        update_oled(angle, distance, pir_active)
