import pygame
import random

#  конец для выхода нажмите любую кнопку
pygame.init()
#1
done = False
#2
MAX_WIDTH = 1000
MAX_HEIGHT = 800
#3
screen = pygame.display.set_mode((MAX_WIDTH, MAX_HEIGHT)) #2
#4
EZIK_WIDTH = 170
EZIK_HEIGHT = 200
Ezik_image = pygame.transform.scale(pygame.image.load('ezik2.png'), (EZIK_WIDTH, EZIK_HEIGHT))
ezikX = MAX_WIDTH / 2 - EZIK_WIDTH / 2
ezikY = MAX_HEIGHT - EZIK_HEIGHT
MOVE_STEP = 10
ezik = Ezik_image.get_rect()
law = pygame.image.load("law.jpg")
ezikRect = Ezik_image.get_rect(center=(int(ezikX + (EZIK_WIDTH / 2)) - 2, int(ezikY + (EZIK_HEIGHT / 2))))
#------------------------
#APPLE OBJ:
APPLE_WIDTH = 100
APPLE_HEIGHT = 100
apple = pygame.transform.scale(pygame.image.load("apple.png"), (APPLE_WIDTH, APPLE_HEIGHT))
aplleX = MAX_WIDTH / 2 - APPLE_WIDTH / 2
appleY = MAX_HEIGHT - APPLE_HEIGHT
#----------------------------------------
#bad_apple obj:
BAD_APPLE_WIDTH = 150
BAD_APPLE_HEIGHT = 100
bad_apple = pygame.transform.scale(pygame.image.load('badapple.png'), (BAD_APPLE_WIDTH, BAD_APPLE_HEIGHT))
bad_aplleX = MAX_WIDTH / 2 - BAD_APPLE_WIDTH / 2
bad_appleY = MAX_HEIGHT - BAD_APPLE_HEIGHT
#---------------------
startGame = True
kolvopoints = 0
##############################################
def image_control():
    global ezikRect #!!!!!ВАЖНО
    ezikRect = Ezik_image.get_rect(center=(int(ezikX + (EZIK_WIDTH / 2)) - 2, int(ezikY + (EZIK_HEIGHT / 2))))
    screen.blit(Ezik_image, ezikRect)
def move_ezik(direction):
    global ezikX, ezikY
    if direction == 'left':
        ezikX -= MOVE_STEP
        if ezikX <= 0:
            ezikX = 0

    if direction == 'right':
        ezikX += MOVE_STEP
        if ezikX >= (MAX_WIDTH - EZIK_WIDTH):
            ezikX = MAX_WIDTH - EZIK_WIDTH
    if direction == 'down':
        ezikY += MOVE_STEP
        if ezikY >= MAX_HEIGHT - EZIK_WIDTH:
            ezikY = MAX_HEIGHT -EZIK_WIDTH
    if direction == 'up':
        ezikY -= MOVE_STEP
        if ezikY <= 0:
            ezikY = 0
def processingKeyPressed(pressed):
    if pressed[pygame.K_LEFT]:
        move_ezik('left')
    if pressed[pygame.K_RIGHT]:
        move_ezik('right')
    if pressed[pygame.K_DOWN]:
        move_ezik('down')
    if pressed[pygame.K_UP]:
        move_ezik('up')
def Apple():
    global aplleX, appleY
    global ezikRect #!!!!ВАЖНО
    global appleRect
    appleRect = apple.get_rect(center=(int(aplleX - (APPLE_WIDTH / 2)) + 2, int(appleY - (APPLE_HEIGHT / 2))- 150))
    #print("appleRect=", appleRect, "---", "ezikRect=", ezikRect)
    screen.blit(apple, appleRect)
def Bad_apple():
    global bad_apple_Rect
    global bad_aplleX, bad_appleY
    global ezikRect
    bad_apple_Rect = bad_apple.get_rect(center=(int(bad_aplleX - (BAD_APPLE_WIDTH / 2)) + 2, int(bad_appleY - (BAD_APPLE_HEIGHT / 2)) - 170))
    screen.blit(bad_apple, bad_apple_Rect)
def random_position():
    global aplleX, appleY, bad_aplleX, bad_appleY, kolvopoints
    global appleRect, bad_apple_Rect
    global ezikRect  # !!!!ВАЖНО
    if ezikRect.colliderect(appleRect):
        aplleX = random.randint(200, 800)
        appleY = random.randint(200, 900)
        kolvopoints += 1
    elif ezikRect.colliderect(bad_apple_Rect):
        bad_aplleX = random.randint(250, 700)
        bad_appleY = random.randint(250, 800)
        kolvopoints -= 1
def points():
    global done
    font = pygame.font.SysFont("comicsansms", 32)
    text = font.render("Ваши очки:" + str(kolvopoints), True, (255, 255, 255))
    screen.blit(text, (120 - text.get_width() // 2, 20 - text.get_height() // 2))
    if str(kolvopoints) == '10':
        screen.fill((0, 0, 0))
        font = pygame.font.SysFont("comicsansms", 100)
        text = font.render("Выигрыш", True, (255, 255, 255))
        screen.blit(text, (500 - text.get_width() // 2, 400 - text.get_height() // 2))
        done = True
    elif str(kolvopoints) == '-10':
            screen.fill((0, 0, 0))
            font = pygame.font.SysFont("comicsansms", 100)
            text = font.render("Проигрыш", True, (255, 255, 255))
            screen.blit(text, (500 - text.get_width() // 2, 400 - text.get_height() // 2))
            done = True
def rules(pressed):
    global startGame
    text_rule1 = "ПРАВИЛА:"
    text_rule2 = "Вы играете за ёжика."
    text_rule3 = "Ваша задача кормить ёжика -"
    text_rule3_2 ="- красными яблоками"
    text_rule4 = "Красные яблоки -"
    text_rule4_2 = "- дают одно очко."
    text_rule5 = "Зеленые же - "
    text_rule5_2 = "- отнимают одно очко"
    text_rule6 = "Набери 10 очков - "
    text_rule6_2 = "- чтобы выиграть"
    text_rule7 = "Чтобы начать нажми пробел"
    #text_rule5 = f"{text_rule3}\n + {text_rule4}"
    if startGame:
        screen.fill((0,0,0))
        font = pygame.font.SysFont("comicsansms", 70)
        text = font.render(text_rule1, True, (255, 255, 255))
        text2 = font.render(text_rule2, True, (255, 255, 255))
        text3 = font.render(text_rule3, True, (255, 255, 255))
        text3_2 = font.render(text_rule3_2, True, (255, 255, 255))
        text4 = font.render(text_rule4, True, (255, 255, 255))
        text4_2 = font.render(text_rule4_2, True, (255, 255, 255))
        text5 = font.render(text_rule5, True, (255, 255, 255))
        text5_2 = font.render(text_rule5_2, True, (255, 255, 255))
        text6 = font.render(text_rule6, True, (255, 255, 255))
        text6_2 = font.render(text_rule6_2, True, (255, 255, 255))
        text7 = font.render(text_rule7, True, (255, 255, 255))

        text_rect = text.get_rect(center=(MAX_WIDTH// 2, MAX_HEIGHT// 2 - 310))
        text_rect2 = text2.get_rect(center=(MAX_WIDTH // 2 , MAX_HEIGHT // 2 - 220))
        text_rect3 = text3.get_rect(center=(MAX_WIDTH // 2 , MAX_HEIGHT // 2 - 160))
        text_rect3_2 = text3_2.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 - 100))
        text_rect4 = text4.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 - 45))
        text_rect4_2 = text4_2.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 + 13))
        text_rect5 = text5.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 + 70))
        text_rect5_2 = text5_2.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 + 120))
        text_rect6 = text6.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 + 200))
        text_rect6_2 = text6_2.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 + 260))
        text_rect7 = text7.get_rect(center=(MAX_WIDTH // 2, MAX_HEIGHT // 2 + 340))

        screen.blit(text, text_rect)
        screen.blit(text2, text_rect2)
        screen.blit(text3, text_rect3)
        screen.blit(text3_2, text_rect3_2)
        screen.blit(text4, text_rect4)
        screen.blit(text4_2, text_rect4_2)
        screen.blit(text5, text_rect5)
        screen.blit(text5_2, text_rect5_2)
        screen.blit(text6, text_rect6)
        screen.blit(text6_2, text_rect6_2)
        screen.blit(text7, text_rect7)
    else:
        processingKeyPressed(pressed)
        Apple()
        Bad_apple()
        image_control()
        points()
        random_position()
    if pressed[pygame.K_SPACE]:
        startGame = False


while not done: #1
    screen.blit(law, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pressed = pygame.key.get_pressed()
    rules(pressed)
    #Apple()
    #Bad_apple()
    #image_control()
    #points()
    #random_position()
    pygame.display.flip()
    pygame.time.Clock().tick(30)