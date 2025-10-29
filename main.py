import pygame
import sys
from pygame.locals import QUIT
import random

# Initialize values and setup
pygame.init()
WIDTH, HEIGHT = 288, 512
DISPLAYSURF = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Flappy Bird')
clock = pygame.time.Clock()
fps = 30
score = 0
game_speed = 4
font = pygame.font.Font(None, 36)

bg_img_path = "background-day.png"
bg_img = pygame.image.load(bg_img_path)
bg_rect = bg_img.get_rect()

base_img_path = "base.png"
base_img = pygame.image.load(base_img_path)
base_rect = base_img.get_rect()
base_rect.bottom = HEIGHT + 50

class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        bird_img_paths = ["redbird-downflap.png",
                          "redbird-midflap.png",
                          "redbird-upflap.png"
                         ]
        self.images = [pygame.image.load(image_path) for image_path in bird_img_paths]
        self.current_image = 1
        self.image = self.images[self.current_image]
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT // 2)

        self.bird_y = HEIGHT // 3
        self.bird_y_vel = 0

        self.animation_tick = 0

    def update(self, *args, **kwargs):
        self.bird_y += self.bird_y_vel
        self.bird_y_vel += 0.8
        self.rect.center = (WIDTH // 2 - 75, self.bird_y)

        self.animation_tick += 1
        if self.animation_tick % 10 == 0:
            self.current_image = (self.current_image + 1) % len(self.images)
            self.image = self.images[self.current_image]
            self.animation_tick = 0
    
    def draw(self):
        DISPLAYSURF.blit(self.image, self.rect)

class Pipe(pygame.sprite.Sprite):
    def __init__(self, pos, y_inverted=False):
        super().__init__()
        pipe_img_path = "pipe-green.png"
        self.image = pygame.image.load(pipe_img_path)
        if y_inverted:
            self.image = pygame.transform.flip(self.image, False, True)
        self.rect = self.image.get_rect()
        x, y = pos
        self.rect.x = x
        self.rect.y = 0 if y_inverted else HEIGHT
        self.rect.bottom = y if y_inverted else y + 430
    def update(self, *args, **kwargs):
        global score
        self.rect.x -= int(game_speed)
        if self.rect.right < 0:
            score += 1
            self.kill()
    def draw(self):
        DISPLAYSURF.blit(self.image, self.rect)

all_sprites_group = pygame.sprite.Group()
bird_group = pygame.sprite.Group()
all_pipes_group  = pygame.sprite.Group()
bottom_pipe_group = pygame.sprite.Group()
top_pipe_group = pygame.sprite.Group()

bird = Bird()
all_sprites_group.add(bird)
bird_group.add(bird)

def spawn_pipes(pipe_x):
    pipe_y = random.randint(100, 300)
    top_pipe = Pipe((pipe_x, pipe_y), y_inverted=True)
    all_sprites_group.add(top_pipe)
    all_pipes_group.add(top_pipe)
    top_pipe_group.add(top_pipe)

    bottom_pipe = Pipe((pipe_x, pipe_y), y_inverted=False)
    all_sprites_group.add(bottom_pipe)
    all_pipes_group.add(bottom_pipe)
    bottom_pipe_group.add(bottom_pipe)

for i in range(5):
    spawn_pipes(WIDTH + (i * 250))

def restart_game():
    global score, bird, all_pipes_group
    score = 0
    bird = Bird()
    all_sprites_group.empty()
    all_pipes_group.empty()
    bird_group.add(bird)
    all_sprites_group.add(bird)
    for i in range(5):
        spawn_pipes(WIDTH + (i * 250))

running = True
while running:
    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        bird.bird_y_vel = -7

    bird_group.update()
    all_pipes_group.update()

    if pygame.sprite.spritecollideany(bird, all_pipes_group) or bird.rect.y > HEIGHT - 50:
        running = False
        print("Collison detected!")
        print(f"Bird position: {bird.rect}")
        print(f"Number of pipes: {len(all_pipes_group)}")

    if len(all_pipes_group) < 6:
        spawn_pipes(WIDTH + 500)

    DISPLAYSURF.blit(bg_img, bg_rect)
    DISPLAYSURF.blit(base_img, base_rect)
    bird_group.draw(DISPLAYSURF)
    all_pipes_group.draw(DISPLAYSURF)

    score_text = font.render(f"{score // 2}", True, (255, 255, 255))
    DISPLAYSURF.blit(score_text, (WIDTH // 2 - 10, 50))

    pygame.display.update()
    clock.tick(fps)

    while not running:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                restart_game()
                running = True

pygame.quit()
sys.exit()
