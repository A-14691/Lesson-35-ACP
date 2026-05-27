import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Movement Game")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

player_x = 100
player_y = 100
player_width = 60
player_height = 60
speed = 5

enemy_x = 400
enemy_y = 300
enemy_width = 80
enemy_height = 80

running = True

while running:
    pygame.time.delay(20)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= speed

    if keys[pygame.K_RIGHT]:
        player_x += speed

    if keys[pygame.K_UP]:
        player_y -= speed

    if keys[pygame.K_DOWN]:
        player_y += speed

    screen.fill(WHITE)

    pygame.draw.rect(screen, BLUE,
                     (player_x, player_y,
                      player_width, player_height))

    pygame.draw.rect(screen, RED,
                     (enemy_x, enemy_y,
                      enemy_width, enemy_height))

    pygame.display.update()

pygame.quit()