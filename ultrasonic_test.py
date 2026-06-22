from machine import Pin
import utime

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
    distance = duration * 0.0343 / 2

    return round(distance, 1)

while True:
    print(read_distance())
    utime.sleep(0.2)