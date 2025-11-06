import pygame
import random

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
BIRD_WIDTH = 34
BIRD_HEIGHT = 24
PIPE_WIDTH = 52
PIPE_HEIGHT = 320
GRAVITY = 0.25
JUMP_STRENGTH = 6
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

# Load assets
bird_image = pygame.image.load('zQTISb3-white-dove-wallpaper.jpg')
pipe_image = pygame.image.load('image2.png')
pygame.mixer.music.load("song.mpeg")
jump_sound = pygame.mixer.Sound('jump.wav')
score_sound = pygame.mixer.Sound('scro.png.png')

# Game variables
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 30)

class Bird:
    def __init__(self):
        self.x = 50
        self.y = SCREEN_HEIGHT // 2
        self.velocity = 0

    def jump(self):
        self.velocity = -JUMP_STRENGTH
        jump_sound.play()

    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity

    def draw(self):
        screen.blit(bird_image, (self.x, self.y))

class Pipe:
    def __init__(self):
        self.x = SCREEN_WIDTH
        self.height = random.randint(100, 400)
        self.passed = False

    def update(self):
        self.x -= 3

    def draw(self):
        screen.blit(pipe_image, (self.x, self.height - PIPE_HEIGHT))
        screen.blit(pipe_image, (self.x, self.height + 150))

def main():
    bird = Bird()
    pipes = []
    score = 0
    high_score = 0
    pygame.mixer.music.play(-1)

    while True:
        screen.fill(WHITE)
        bird.update()
        bird.draw()

        if len(pipes) == 0 or pipes[-1].x < SCREEN_WIDTH - 200:
            pipes.append(Pipe())

        for pipe in pipes:
            pipe.update()
            pipe.draw()
            if pipe.x < bird.x < pipe.x + PIPE_WIDTH and not pipe.passed:
                if bird.y > pipe.height or bird.y < pipe.height - PIPE_HEIGHT:
                    pygame.quit()
                    return
                if bird.x > pipe.x + PIPE_WIDTH:
                    pipe.passed = True
                    score += 1
                    score_sound.play()

        pipes = [pipe for pipe in pipes if pipe.x > -PIPE_WIDTH]
        score_text = font.render(f'Score: {score}', True, BLACK)
        screen.blit(score_text, (10, 10))

        if score > high_score:
            high_score = score

        high_score_text = font.render(f'High Score: {high_score}', True, BLACK)
        screen.blit(high_score_text, (10, 50))

        bird.draw()
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()