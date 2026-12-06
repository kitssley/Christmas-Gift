import pygame
import random

pygame.init()

# размер окна
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Christmas Gift")

clock = pygame.time.Clock()

# цвета
DARK_BLUE = (15, 15, 45)
WHITE = (255, 255, 255)
PINK = (255, 105, 180)
LIGHT_PINK = (255, 182, 193)
DARK_PINK = (219, 80, 140)
RED = (220, 30, 50)
BLACK = (30, 30, 30)

# шрифт

font = pygame.font.SysFont("Arial", 58, bold=True)

# звезды
stars = []

for i in range(60):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    stars.append((x, y))

# снежинки
snowflakes = []

for i in range(40):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    snowflakes.append([x, y])

# положение котика
cat_y = 390

# положение крышки
lid_x = 400
lid_y = 335

# этапы анимации
animation_stage = "peek"

# счетчик маленьких прыжков
hop_count = 0
hop_direction = -1

# главный цикл
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # анимация

    # котик выглядывает и крышка поднимается
    if animation_stage == "peek":

        cat_y -= 0.5
        lid_y -= 0.35

        if cat_y <= 330:
            cat_y = 330
            animation_stage = "hops"

    # котик и крышка вместе
    elif animation_stage == "hops":

        if hop_direction == -1:
            cat_y -= 0.5
            lid_y -= 0.35

            if cat_y <= 315:
                cat_y = 315
                hop_direction = 1

        else:
            cat_y += 0.5
            lid_y += 0.35

            if cat_y >= 330:
                cat_y = 330
                hop_count += 1
                hop_direction = -1

                if hop_count >= 3:
                    animation_stage = "lid_fly"

    # крышка улетает вверх
    elif animation_stage == "lid_fly":

        lid_y -= 7
        lid_x += 2

        if lid_y < -70:
            animation_stage = "jump"

    # котик полностью выпрыгивает
    elif animation_stage == "jump":

        cat_y -= 2

        if cat_y <= 250:
            cat_y = 250
            animation_stage = "done"

    # фон

    screen.fill(DARK_BLUE)

    # звезды
    for x, y in stars:
        pygame.draw.rect(screen, WHITE, (x, y, 3, 3))

    # снег
    for snow in snowflakes:

        pygame.draw.rect(
            screen,
            WHITE,
            (snow[0], snow[1], 3, 3)
        )

        snow[1] += 1

        if snow[1] > HEIGHT:
            snow[1] = 0
            snow[0] = random.randint(0, WIDTH)

    # коробка

    pygame.draw.rect(
        screen,
        PINK,
        (300, 350, 200, 150)
    )

    # котик

    # голова
    pygame.draw.rect(
        screen,
        WHITE,
        (350, cat_y, 100, 100)
    )

    # левое ушко
    pygame.draw.polygon(
        screen,
        WHITE,
        [
            (350, cat_y + 20),
            (350, cat_y - 20),
            (385, cat_y + 10)
        ]
    )

    # правое ушко
    pygame.draw.polygon(
        screen,
        WHITE,
        [
            (415, cat_y + 10),
            (450, cat_y - 20),
            (450, cat_y + 20)
        ]
    )

    # розовая часть ушек
    pygame.draw.polygon(
        screen,
        LIGHT_PINK,
        [
            (357, cat_y - 8),
            (357, cat_y + 15),
            (376, cat_y + 11)
        ]
    )

    pygame.draw.polygon(
        screen,
        LIGHT_PINK,
        [
            (424, cat_y + 11),
            (443, cat_y - 8),
            (443, cat_y + 15)
        ]
    )

    # новогодняя шапочка
    pygame.draw.polygon(
        screen,
        RED,
        [
            (350, cat_y + 5),
            (375, cat_y - 65),
            (430, cat_y + 5)
        ]
    )

    # полоска шапочки
    pygame.draw.rect(
        screen,
        WHITE,
        (350, cat_y - 2, 80, 12)
    )

    # помпон
    pygame.draw.circle(
        screen,
        WHITE,
        (375, cat_y - 60),
        9
    )

    # глазки
    pygame.draw.rect(
        screen,
        BLACK,
        (375, cat_y + 35, 8, 8)
    )

    pygame.draw.rect(
        screen,
        BLACK,
        (417, cat_y + 35, 8, 8)
    )

    # щечки
    pygame.draw.circle(
        screen,
        LIGHT_PINK,
        (370, cat_y + 60),
        9
    )

    pygame.draw.circle(
        screen,
        LIGHT_PINK,
        (430, cat_y + 60),
        9
    )

    # носик
    pygame.draw.rect(
        screen,
        DARK_PINK,
        (397, cat_y + 54, 7, 6)
    )

    # ротик
    pygame.draw.line(
        screen,
        BLACK,
        (400, cat_y + 60),
        (400, cat_y + 67),
        2
    )

    pygame.draw.line(
        screen,
        BLACK,
        (400, cat_y + 67),
        (394, cat_y + 72),
        2
    )

    pygame.draw.line(
        screen,
        BLACK,
        (400, cat_y + 67),
        (406, cat_y + 72),
        2
    )

    # передня стенка коробки

    # эффект появления из коробки
    pygame.draw.rect(
        screen,
        PINK,
        (300, 350, 200, 150)
    )

    # ленточки поверх передней стенки
    pygame.draw.rect(
        screen,
        LIGHT_PINK,
        (380, 350, 40, 150)
    )

    pygame.draw.rect(
        screen,
        LIGHT_PINK,
        (300, 405, 200, 30)
    )

    #  крышка и бантик

    lid_surface = pygame.Surface(
        (240, 60),
        pygame.SRCALPHA
    )

    # основа крышки
    pygame.draw.rect(
        lid_surface,
        DARK_PINK,
        (0, 25, 240, 35)
    )

    # ленточка 
    pygame.draw.rect(
        lid_surface,
        LIGHT_PINK,
        (100, 25, 40, 35)
    )

    # бантик
    pygame.draw.ellipse(
        lid_surface,
        LIGHT_PINK,
        (90, 5, 35, 25)
    )

    pygame.draw.ellipse(
        lid_surface,
        LIGHT_PINK,
        (120, 5, 35, 25)
    )

    pygame.draw.circle(
        lid_surface,
        PINK,
        (120, 17),
        7
    )

    # крышка не вращается
    lid_rect = lid_surface.get_rect(
        center=(lid_x, lid_y)
    )

    screen.blit(lid_surface, lid_rect)

        # искорки вокруг крышки
    if animation_stage == "hops":

        sparkle_positions = [
            (lid_x - 90, lid_y - 20),
            (lid_x + 90, lid_y - 25),
            (lid_x - 65, lid_y + 35),
            (lid_x + 75, lid_y + 30)
        ]

        for x, y in sparkle_positions:

            pygame.draw.line(
                screen, LIGHT_PINK,
                (int(x - 5), int(y)),
                (int(x + 5), int(y)), 2
            )

            pygame.draw.line(
                screen, LIGHT_PINK,
                (int(x), int(y - 5)),
                (int(x), int(y + 5)), 2
            )

    # MERRY CHRISTMAS

    if animation_stage == "done":

        greeting = font.render(
            "Merry Christmas!",
            True,
            LIGHT_PINK
        )

        greeting_rect = greeting.get_rect(
            center=(WIDTH // 2, 125)
        )

        screen.blit(greeting, greeting_rect)

    # oбновление экрана
    pygame.display.flip()

    clock.tick(60)

pygame.quit()