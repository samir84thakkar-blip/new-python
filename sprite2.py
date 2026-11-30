import random
import pygame
pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Add Custom Event - Change Sprite Color")
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
COLORS = [
    RED,
    BLUE,
    (0, 255, 0),
    (255, 255, 0),
    (255, 0, 255),
    (0, 255, 255),
    (255, 165, 0),]
CHANGE_COLOR_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(CHANGE_COLOR_EVENT, 1000)
class ColorSprite(pygame.sprite.Sprite):
  def __init__(self, color, x, y):
    super().__init__()
    self.image = pygame.Surface((80, 80))
    self.image.fill(color)
    self.rect = self.image.get_rect()
    self.rect.center = (x, y)
  def change_color(self):
    new_color = random.choice(COLORS)
    self.image.fill(new_color)
sprite1 = ColorSprite(RED, 200, 200)
sprite2 = ColorSprite(BLUE, 400, 200)
all_sprites = pygame.sprite.Group()
all_sprites.add(sprite1, sprite2)
running = True
clock = pygame.time.Clock()
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == CHANGE_COLOR_EVENT:
      sprite1.change_color()
      sprite2.change_color()
  screen.fill(WHITE)
  all_sprites.draw(screen)
  pygame.display.flip()
  clock.tick(60)
pygame.quit()
