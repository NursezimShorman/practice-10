import pygame
import random

# запуск pygame
pygame.init()

# размеры окна
WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")

# цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# fps
clock = pygame.time.Clock()

# шрифт
font = pygame.font.SysFont("Verdana", 20)

player_img = pygame.image.load("player.png")
enemy_img = pygame.image.load("enemy.png")
coin_img = pygame.image.load("coin.png")

# уменьшаем размеры
player_img = pygame.transform.scale(player_img, (60, 100))
enemy_img = pygame.transform.scale(enemy_img, (60, 100))
coin_img = pygame.transform.scale(coin_img, (40, 40))

# игрок
player_x = 180
player_y = 500
player_speed = 5

# враг
enemy_x = random.randint(50, 300)
enemy_y = -100
enemy_speed = 5

# монета
coin_x = random.randint(50, 300)
coin_y = -100
coin_speed = 4

# счет
coins = 0

running = True
while running:
    screen.fill(WHITE)

    # выход
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # кнопки движения
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= player_speed

    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # границы дороги
    if player_x < 0:
        player_x = 0
    if player_x > 320:
        player_x = 320

    # движение врага
    enemy_y += enemy_speed

    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(50, 300)

    # движение монеты
    coin_y += coin_speed

    if coin_y > HEIGHT:
        coin_y = -100
        coin_x = random.randint(50, 300)

    # столкновение с монетой
    player_rect = player_img.get_rect(topleft=(player_x, player_y))
    coin_rect = coin_img.get_rect(topleft=(coin_x, coin_y))

    if player_rect.colliderect(coin_rect):
        coins += 1
        coin_y = -100
        coin_x = random.randint(50, 300)

    # столкновение с врагом
    enemy_rect = enemy_img.get_rect(topleft=(enemy_x, enemy_y))

    if player_rect.colliderect(enemy_rect):
        running = False

    # рисуем объекты
    screen.blit(player_img, (player_x, player_y))
    screen.blit(enemy_img, (enemy_x, enemy_y))
    screen.blit(coin_img, (coin_x, coin_y))

    # текст монет справа сверху
    text = font.render("Coins: " + str(coins), True, BLACK)
    screen.blit(text, (250, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()