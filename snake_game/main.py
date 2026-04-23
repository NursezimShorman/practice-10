import pygame
import random

pygame.init()

# -------------------- настройки окна --------------------
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

# -------------------- цвета --------------------
white = (255, 255, 255)
black = (0, 0, 0)
red = (200, 0, 0)
green = (0, 200, 0)

# -------------------- параметры змеи --------------------
block_size = 20
speed = 10

# -------------------- шрифт --------------------
font = pygame.font.SysFont("Arial", 24)

clock = pygame.time.Clock()

# -------------------- функции --------------------
def generate_food(snake_body):
    # генерируем еду, чтобы не попадала на змейку
    while True:
        x = random.randrange(0, width, block_size)
        y = random.randrange(0, height, block_size)
        if (x, y) not in snake_body:
            return (x, y)

# -------------------- игра --------------------
def game():
    game_over = False

    x = width // 2
    y = height // 2

    dx = 0
    dy = 0

    snake = []
    length = 1

    food = generate_food(snake)

    score = 0
    level = 1
    speed = 10

    while not game_over:

        # -------------------- события --------------------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -block_size
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = block_size
                    dy = 0
                elif event.key == pygame.K_UP:
                    dx = 0
                    dy = -block_size
                elif event.key == pygame.K_DOWN:
                    dx = 0
                    dy = block_size

        # -------------------- движение --------------------
        x += dx
        y += dy

        # -------------------- wall collision --------------------
        if x < 0 or x >= width or y < 0 or y >= height:
            game_over = True

        # -------------------- змея --------------------
        snake.append((x, y))

        if len(snake) > length:
            del snake[0]

        # -------------------- self collision --------------------
        if (x, y) in snake[:-1]:
            game_over = True

        # -------------------- еда --------------------
        if (x, y) == food:
            food = generate_food(snake)
            length += 1
            score += 1

            # уровень каждые 3 еды
            if score % 3 == 0:
                level += 1
                speed += 2

        # -------------------- отрисовка --------------------
        screen.fill(black)

        # еда
        pygame.draw.rect(screen, red, (food[0], food[1], block_size, block_size))

        # змейка
        for part in snake:
            pygame.draw.rect(screen, green, (part[0], part[1], block_size, block_size))

        # текст
        text = font.render(f"Score: {score}  Level: {level}", True, white)
        screen.blit(text, (10, 10))

        pygame.display.update()

        clock.tick(speed)

    pygame.quit()
    quit()

# -------------------- запуск --------------------
game()