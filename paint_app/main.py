import pygame
import sys

pygame.init()

# ---------------- WINDOW ----------------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint App")

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)
YELLOW = (255, 255, 0)

colors = [BLACK, RED, GREEN, BLUE, YELLOW]

current_color = BLACK
brush_size = 5

# ---------------- MODE ----------------
mode = "brush"  # brush, rect, circle, eraser

drawing = False
start_pos = (0, 0)

screen.fill(WHITE)

# ---------------- UI PANEL ----------------
def draw_ui():
    for i, color in enumerate(colors):
        pygame.draw.rect(screen, color, (10 + i * 40, 10, 30, 30))

    font = pygame.font.SysFont("Arial", 18)
    text = font.render(f"Mode: {mode}", True, BLACK)
    screen.blit(text, (10, 50))

# ---------------- MAIN LOOP ----------------
running = True
while running:

    draw_ui()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # ---------------- MOUSE DOWN ----------------
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            # color selection
            for i in range(len(colors)):
                rect = pygame.Rect(10 + i * 40, 10, 30, 30)
                if rect.collidepoint(x, y):
                    current_color = colors[i]

            drawing = True
            start_pos = event.pos

            # ERASER mode
            if mode == "eraser":
                pygame.draw.circle(screen, WHITE, event.pos, 20)

        # ---------------- MOUSE UP ----------------
        if event.type == pygame.MOUSEBUTTONUP:
            if mode == "rect":
                end_pos = event.pos
                x1, y1 = start_pos
                x2, y2 = end_pos
                rect = pygame.Rect(min(x1,x2), min(y1,y2),
                                   abs(x2-x1), abs(y2-y1))
                pygame.draw.rect(screen, current_color, rect, 2)

            if mode == "circle":
                end_pos = event.pos
                radius = int(((end_pos[0]-start_pos[0])**2 +
                              (end_pos[1]-start_pos[1])**2) ** 0.5)
                pygame.draw.circle(screen, current_color, start_pos, radius, 2)

            drawing = False

        # ---------------- KEYBOARD ----------------
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_b:
                mode = "brush"

            if event.key == pygame.K_r:
                mode = "rect"

            if event.key == pygame.K_c:
                mode = "circle"

            if event.key == pygame.K_e:
                mode = "eraser"

            if event.key == pygame.K_x:
                screen.fill(WHITE)

    # ---------------- DRAWING ----------------
    if drawing and mode == "brush":
        pygame.draw.circle(screen, current_color, pygame.mouse.get_pos(), brush_size)

    if drawing and mode == "eraser":
        pygame.draw.circle(screen, WHITE, pygame.mouse.get_pos(), 20)

    pygame.display.update()

pygame.quit()
sys.exit()