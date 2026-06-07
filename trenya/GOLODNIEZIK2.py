import pygame
import random
pygame.init()
WHITE = (255, 255, 255)
GREEN = (0, 200, 64)
MAX_WIDTH = 1000
MAX_HEIGHT = 800
WAIT_TIME = 5
done = False
screen = pygame.display.set_mode((MAX_WIDTH, MAX_HEIGHT))
x1 = 100
width = 20
y1 = 200
height = 20
x = random.randint(100, 900)
y = random.randint(100, 700)
w = 15
h = 15
x2 = random.randint(100, 895)
y2 = random.randint(100, 695)
# время 5 сек и несколько квадратиков
#правила игры: отрицательные элементы отнимают очки. сложность эл от 5 до 10 с каждым разом исчезание обьекта уменьшает кол-времени появления элементов. (ежик и две группы элементов плохих элементов еды и хороших элементов игры).
##########цвета1
#colors = {'green' : (0, 255, 0), 'blue' : (0,0,255), 'purple' : (240,0,255), 'lblue' : (0,255,255), 'yellow' : (255,255,0)}

colors = [WHITE, GREEN]

# color1 = ( random.randint(0, 255), random.randint(0, 255), random.randint(0, 255) )

isEating = random.randint(1, 2)

apple = {'eating' : random.choice([True, False]), }  

print(type(color1))
print(color1)

kolvopoints = 0
########## обрабатывам события (например нажатие мыши, клвиш от пользователя)
time = 0
while not done:
    time += 1
    ##########настройка окна
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # закрытие программы
            done = True
    pressed = pygame.key.get_pressed()
    if pressed[pygame.K_UP]:
        y1 -= 3
    if y1 <= 0:
        y1 = 0
    if pressed[pygame.K_DOWN]:
        y1 += 3
    if y1 >= MAX_HEIGHT - height:
        y1 = MAX_HEIGHT - height
    if pressed[pygame.K_LEFT]:
        x1 -= 3
    if x1 <= 0:
        x1 = 0
    if pressed[pygame.K_RIGHT]:
        x1 += 3
    if x1 >= MAX_WIDTH - width:
        x1 = MAX_WIDTH - width

##########настройка окна и фпс
    pygame.time.wait(WAIT_TIME)
    screen.fill((0, 0, 0))
    run = True

##########настройка игрок и элемент color1
    point1 = pygame.draw.rect(screen, color1, (x, y, w, h))
    square = pygame.draw.rect(screen, GREEN, (x1, y1, width, height))
    if square.colliderect(point1):
        color1 = random.choice(list(s))

        if color1 == yellow:
            x = random.randint(100, 900)
            y = random.randint(100, 700)
            kolvopoints -= 1
        if color1 != yellow:
            x = random.randint(100, 900)
            y = random.randint(100, 700)
            kolvopoints += 1

# if square.colliderect(point2):
#     x2 = random.randint(100, 900)
#     y2 = random.randint(100, 700)
#     if color2 == (255, 255, 0):
#         kolvopoints -= 1
#     x = random.randint(100, 900)
#     y = random.randint(100, 700)
#     if time > 500:
#         color1 = random.choice(colors1)
#         x = random.randint(100, 900)
#         y = random.randint(100, 700)
#         kolvopoints += 1
#         time = 0
##########настройка надписей
    font1 = pygame.font.SysFont("comicsansms", 32)
    text1 = font1.render("Наберите 10 очков", True, (230, 50, 230))
    screen.blit(text1, (800 - text1.get_width() // 2, 20 - text1.get_height() // 2))
    font = pygame.font.SysFont("comicsansms", 32)
    text = font.render("Ваши очки:" + str(kolvopoints), True, (255, 255, 255))
    screen.blit(text, (120 - text.get_width() // 2, 20 - text.get_height() // 2))
    if kolvopoints == 10:
        screen.fill((0, 0, 0))
        font = pygame.font.SysFont("comicsansms", 100)
        text = font.render("Выигрыш", True, (255, 255, 255))
        screen.blit(text, (500 - text.get_width() // 2, 400 - text.get_height() // 2))
    if kolvopoints <= -5:
        screen.fill((0, 0, 0))
        font2 = pygame.font.SysFont("comicsansms", 100)
        text2 = font2.render("Проигрыш", True, (255, 255, 255))
        screen.blit(text2, (500 - text2.get_width() // 2, 400 - text2.get_height() // 2))
    pygame.display.flip()