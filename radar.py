import pygame
import serial
import math

# Window settings
WIDTH = 900
HEIGHT = 900

CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2

RADAR_RADIUS = 350
MAX_DISTANCE = 100

# Start pygame
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pico Radar")

clock = pygame.time.Clock()

# Serial port — keeps retrying until Pico is plugged in
ser = None
while ser is None:
    try:
        ser = serial.Serial("COM5", 115200, timeout=1)
        print("Connected to Pico on COM5")
    except serial.SerialException:
        print("Waiting for Pico... plug it in")
        pygame.time.wait(1000)

# Stores detected points
points = []

current_angle = 0

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

    # Read serial data
    try:

        line = ser.readline().decode().strip()

        if "," in line:

            angle_str, distance_str = line.split(",")

            current_angle = float(angle_str)
            distance = float(distance_str)

            if distance > 0 and distance < MAX_DISTANCE:

                points.append((current_angle, distance))

                if len(points) > 300:

                    points.pop(0)

    except:

        pass


    # Background
    screen.fill((0,0,0))


    # Radar rings
    for r in [RADAR_RADIUS//4,
              RADAR_RADIUS//2,
              3*RADAR_RADIUS//4,
              RADAR_RADIUS]:

        pygame.draw.circle(
            screen,
            (0,255,0),
            (CENTER_X,CENTER_Y),
            r,
            1
        )


    # Radar crosshairs

    pygame.draw.line(
        screen,
        (0,255,0),
        (CENTER_X-RADAR_RADIUS,CENTER_Y),
        (CENTER_X+RADAR_RADIUS,CENTER_Y),
        1
    )

    pygame.draw.line(
        screen,
        (0,255,0),
        (CENTER_X,CENTER_Y-RADAR_RADIUS),
        (CENTER_X,CENTER_Y+RADAR_RADIUS),
        1
    )


    # Detection points

    for angle,distance in points:

        radius = (distance / MAX_DISTANCE) * RADAR_RADIUS

        rad = math.radians(angle)

        x = CENTER_X + radius * math.cos(rad - math.pi)

        y = CENTER_Y + radius * math.sin(rad - math.pi)

        pygame.draw.circle(
            screen,
            (0,255,0),
            (int(x),int(y)),
            4
        )


    # Sweeping radar line

    rad = math.radians(current_angle)

    x = CENTER_X + RADAR_RADIUS * math.cos(rad - math.pi)

    y = CENTER_Y + RADAR_RADIUS * math.sin(rad - math.pi)

    pygame.draw.line(
        screen,
        (0,255,0),
        (CENTER_X,CENTER_Y),
        (int(x),int(y)),
        3
    )


    pygame.display.flip()

    clock.tick(60)


ser.close()

pygame.quit()