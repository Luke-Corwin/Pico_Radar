import pygame
import serial
import math

WIDTH = 1000
HEIGHT = 1000

CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2

MAX_DISTANCE = 100

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pico Radar")

clock = pygame.time.Clock()

ser = serial.Serial("COM4",115200,timeout=1)

points=[]

angle=0

running=True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running=False

    try:

        line=ser.readline().decode().strip()

        if "," in line:

            angle_str,distance_str=line.split(",")

            angle=float(angle_str)

            distance=float(distance_str)

            if distance < MAX_DISTANCE:

                points.append((angle,distance))

                if len(points)>250:

                    points.pop(0)

    except:
        pass


    screen.fill((0,0,0))


    for r in [100,200,300]:

        pygame.draw.arc(
            screen,
            (0,255,0),
            (CENTER_X-r,CENTER_Y-r,r*2,r*2),
            math.pi,
            2*math.pi,
            1
        )


    for p_angle,p_dist in points:

        radius=(p_dist/MAX_DISTANCE)*300

        rad=math.radians(p_angle)

        x=CENTER_X+radius*math.cos(rad-math.pi)

        y=CENTER_Y+radius*math.sin(rad-math.pi)

        pygame.draw.circle(
        screen,
        (0,255,0),
        (CENTER_X,CENTER_Y),
        r,
        1
    )


    rad=math.radians(angle)

    x=CENTER_X+300*math.cos(rad-math.pi)

    y=CENTER_Y+300*math.sin(rad-math.pi)

    pygame.draw.line(
        screen,
        (0,255,0),
        (CENTER_X,CENTER_Y),
        (int(x),int(y)),
        3
    )


    pygame.display.flip()

    clock.tick(60)

line=ser.readline().decode().strip()

print(line)

pygame.quit()