import pygame
from pygame import *
from random import *


def collide_mask_rect(left, right):
    xoffset = right.rect[0] - left.rect[0]
    yoffset = right.rect[1] - left.rect[1]
    try:
        leftmask = left.mask
    except AttributeError:
        leftmask = pygame.mask.Mask(left.size, True)
    try:
        rightmask = right.mask
    except AttributeError:
        rightmask = pygame.mask.Mask(right.size, True)
    return leftmask.overlap(rightmask, (xoffset, yoffset))


pygame.init()
screen = pygame.display.set_mode((1600, 1200))
ezh = pygame.image.load('ezh.png').convert_alpha()
ezh_mask = pygame.mask.from_surface(ezh)
ezh_rect = ezh.get_rect(center=(200, 500))
dota_pause = pygame.image.load('dota_pause.png').convert_alpha()
pause_rect = dota_pause.get_rect(center=(800, 600))


pygame.display.set_caption('fluppy еж')

screen_height = screen.get_height()
screen_width = screen.get_width()

h_down = 0
h_min = 100
h_max = screen_height - h_min
step = 200
h_bird = 100
h_to_fly = h_bird * 5
h_last = 500
list = []
pillar_coords = [[[900, 0, 200, 594], [900, 1094, 200, 106]],  # first pillar #list structure pillar_coords[0][0][0]
                 [[1500, 0, 200, 529], [1500, 1029, 200, 371]],  # second pillar
                 [[2100, 0, 200, 569], [2100, 1069, 200, 331]]]# third pillar


colors_codes = [[235, 117, 39], #morning
                [12, 238, 246], #day
                [235, 117, 39], #evening
                [0,0,0]] #night

lose = False
run = True
while run:
    screen.fill((0, 150, 0))
    pygame.display.update()
    print(len(colors_codes))


    for e in pygame.event.get():
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                print('space!')

        if e.type == pygame.QUIT:
            run = False
            pygame.quit()