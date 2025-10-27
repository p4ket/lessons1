import pygame
from pygame import *
from random import *

pygame.init()
screen = pygame.display.set_mode((1600, 1200))
ezh = pygame.image.load('ezh.png').convert_alpha()
rect = ezh.get_rect(center=(700, 500))



x = 1300
x1 = 1300
y = 500

run = True
while run:
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 255, 0), (x, 0, 200, y))
    pygame.draw.rect(screen, (0, 255, 0), (x1+500, 0, 200, y+100))
    screen.blit(ezh, rect)
    x -= 0.7
    # x1 -= 0.7
    pygame.display.update()
    if x < -200:
        x = 1600
        y = randint(200, 800)

    if x1 < -200:
        x1 = 1600
        y = randint(200, 800)



    for e in pygame.event.get():

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                print('space pressed')

        if e.type == pygame.QUIT:
            run = False
            pygame.quit()

# max = плохой мессанджер