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
pillar_coords = [[[900, 0, 200, 594], [900, 1094, 200, 106]],  # first pillar #list structure pillar_coords[0][0][0]
                 [[1500, 0, 200, 529], [1500, 1029, 200, 371]],  # second pillar
                 [[2100, 0, 200, 569], [2100, 1069, 200, 331]]]  # third pillar
pillar_weight = 200


colors_list = [[235, 117, 39], #morning
                [12, 238, 246], #day
                [235, 117, 39], #evening
                [0,0,0]] #night

clock = pygame.time.Clock()
red = 0
green = 0
blue = 0
grade = 0.1
mode = 1
count = 1
fps = 10
current_id = 0

R = colors_list[0][0]
G = colors_list[0][1]
B = colors_list[0][2]

colors_delta = [0,0,0]
current_color = [R, G, B]
step_per_tick = [0,0,0]

# Изменяем физику для плавного прыжка
ezh_velocity = 0   # вертикальная скорость
gravity = 0.027   # гравитация
jump_strength = -2  # сила прыжка (отрицательная, так как ось Y направлена вниз)
ezh_y = 500


lose = False
run = True
while run:

    screen.fill(current_color)


    # all be okay
    if not lose:
        #background calculating   
        for fragment in range(fps):
            for color_id in range(0, len(colors_list)-1):
                if current_color[0] == colors_list[color_id][0] and current_color[1] == colors_list[color_id][1] and current_color[2] == colors_list[color_id][2]:
                    step_per_tick, colors_delta = [0,0,0], [0,0,0]
                    colors_delta[color_id] = [
                        colors_list[(color_id + 1) % (len(colors_list))][color_id] - colors_list[color_id][color_id]]
                    step_per_tick[color_id] = (colors_delta[color_id][color_id%2] / fps) / 10
                    print(step_per_tick)


                else:
                    if R <= 255 or R >= 0 or G <= 255 or G >= 0 or B <= 255 or B >= 0:
                        R += step_per_tick[color_id]
                        G += step_per_tick[color_id]
                        B += step_per_tick[color_id]

            clock.tick(fps)







        # Движение ежа с физикой
        ezh_velocity += gravity  # применяем гравитацию
        ezh_y += ezh_velocity  # обновляем позицию по Y

        # Проверка столкновения с землей
        if ezh_y > 1027:
            ezh_y = 1027
            ezh_velocity = 0


        ezh_rect = pygame.Rect(200, ezh_y, 200, 173)

        # Отрисовка и движение столбов
        for pillar in range(0, 3):


            # pillars calculating
            pillar_up = pygame.draw.rect(screen, (255, 255, 0),
                                         [pillar_coords[pillar][0][0], pillar_coords[pillar][0][1],
                                          pillar_coords[pillar][0][2], pillar_coords[pillar][0][3]])
            pillar_down = pygame.draw.rect(screen, (255, 255, 0), (
            pillar_coords[pillar][1][0], pillar_coords[pillar][1][1], pillar_coords[pillar][1][2],
            pillar_coords[pillar][1][3]))


            # Создаем объекты для проверки коллизий
            class EzhObject:
                def __init__(self):
                    self.rect = ezh_rect
                    self.mask = ezh_mask
                    self.size = ezh.get_size()


            class PillarObject:
                def __init__(self, rect):
                    self.rect = rect
                    self.size = (rect.width, rect.height)
                    self.mask = pygame.mask.Mask(self.size, True)


            ezh_obj = EzhObject()
            pillar_up_obj = PillarObject(pillar_up)
            pillar_down_obj = PillarObject(pillar_down)

            # Проверяем коллизии
            collision_up = collide_mask_rect(ezh_obj, pillar_up_obj)
            collision_down = collide_mask_rect(ezh_obj, pillar_down_obj)

            # Если есть коллизия - игра заканчивается
            if collision_up or collision_down:
                lose = True
                print('Collision detected! Game over')

            # Перемещение столбов
            if pillar_coords[pillar][0][0] < -200:
                h_down = randint(max(h_min, h_last - step), min(600, h_last + step))
                pillar_coords[pillar][0][0] = 1600
                pillar_coords[pillar][1][0] = 1600
                pillar_up_coords = [1600, 0, pillar_weight, h_down]
                pillar_down_coords = [1600, h_down + h_to_fly, pillar_weight, screen_height - (h_down + h_to_fly)]
                pillar_coords[pillar] = [pillar_up_coords, pillar_down_coords]
                h_last = h_down
            else:
                pillar_coords[pillar][0][0] -= 2
                pillar_coords[pillar][1][0] = pillar_coords[pillar][0][0]

        # Отрисовка ежа после столбов (чтобы он был поверх)
        screen.blit(ezh, ezh_rect)

    else:
        # Если игра проиграна, показываем экран паузы
        screen.blit(dota_pause, pause_rect)

    pygame.display.update()

    for e in pygame.event.get():
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                if lose:
                    # Рестарт игры при нажатии пробела после проигрыша
                    lose = False
                    ezh_y = 500
                    ezh_velocity = 0
                    # Сброс позиций столбов
                    pillar_coords = [[[900, 0, 200, 594], [900, 1094, 200, 106]],  # first pillar #list structure pillar_coords[0][0][0]
                                     [[1500, 0, 200, 529], [1500, 1029, 200, 371]],  # second pillar
                                     [[2100, 0, 200, 569], [2100, 1069, 200, 331]]]
                else:
                    # Плавный прыжок при нажатии пробела
                    ezh_velocity = jump_strength
                    print('space pressed - jump!')

        if e.type == pygame.QUIT:
            run = False
            pygame.quit()