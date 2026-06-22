from machine import Pin, PWM
import utime

# Servo
servo = PWM(Pin(15))
servo.freq(50)

def set_angle(angle):
    duty = int(1638 + (angle / 180) * 6553)
    servo.duty_u16(duty)

# Ultrasonic
trigger = Pin(3, Pin.OUT)
echo = Pin(2, Pin.IN)

def read_distance():

    trigger.low()
    utime.sleep_us(2)

    trigger.high()
    utime.sleep_us(10)
    trigger.low()

    timeout = utime.ticks_us()

    while echo.value() == 0:
        if utime.ticks_diff(utime.ticks_us(), timeout) > 30000:
            return -1
        start = utime.ticks_us()

    timeout = utime.ticks_us()

    while echo.value() == 1:
        if utime.ticks_diff(utime.ticks_us(), timeout) > 30000:
            return -1
        end = utime.ticks_us()

    duration = utime.ticks_diff(end, start)
    return round(duration * 0.0343 / 2, 1)


while True:

    for angle in range(0, 181, 5):

        set_angle(angle)
        utime.sleep_ms(50)

        d = read_distance()

        print(angle, d)

    for angle in range(180, -1, -5):

        set_angle(angle)
        utime.sleep_ms(50)

        d = read_distance()

        print(angle, d)