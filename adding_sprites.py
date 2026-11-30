import pygame
pygame.init()
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Add Sprites - Pygame Project")
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
RED = (255, 60, 60)
player_rect = pygame.Rect(100, 250, 60, 60)
player_speed = 5
obstacle_rect = pygame.Rect(500, 250, 80, 120)
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player_rect.y -= player_speed
    if keys[pygame.K_DOWN]:
        player_rect.y += player_speed
    if keys[pygame.K_LEFT]:
        player_rect.x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_rect.x += player_speed
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player_rect)    
    pygame.draw.rect(screen, RED, obstacle_rect)   
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
