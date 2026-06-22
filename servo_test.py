from machine import Pin, PWM
from time import sleep

servo = PWM(Pin(15))
servo.freq(50)

def set_angle(angle):
    duty = int(1638 + (angle / 180) * 6553)
    servo.duty_u16(duty)

while True:
    for a in range(0, 181, 10):
        set_angle(a)
        sleep(0.05)

    for a in range(180, -1, -10):
        set_angle(a)
        sleep(0.05)