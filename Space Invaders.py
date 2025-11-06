import pygame
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ALIEN_COLOR = (0, 255, 0)
PLAYER_COLOR = (0, 0, 255)
BULLET_COLOR  = (255, 0, 0)

# Setup the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders")

# Load sounds
shoot_sound = pygame.mixer.Sound("song.mpeg")
explosion_sound = pygame.mixer.Sound("song1.mpeg")

# Classes
class Player:
    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2, HEIGHT - 50, 50, 50)
        self.speed = 5

    def move(self, dx):
        self.rect.x += dx
        self.rect.x = max(0, min(WIDTH - self.rect.width, self.rect.x))

    def draw(self):
        pygame.draw.rect(screen, PLAYER_COLOR, self.rect)

class Alien:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.speed = random.randint(1, 3)

    def move(self):
        self.rect.y += self.speed

    def draw(self):
        pygame.draw.rect(screen, ALIEN_COLOR, self.rect)

class Bullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 5, 10)
        self.speed = -10

    def move(self):
        self.rect.y += self.speed

    def draw(self):
        pygame.draw.rect(screen, BULLET_COLOR, self.rect)

# Game loop
def main():
    clock = pygame.time.Clock()
    player = Player()
    aliens = [Alien(random.randint(0, WIDTH - 40), random.randint(-100, -40)) for _ in range(5)]
    bullets = []
    score = 0
    high_score = 0

    running = True
    while running:
        clock.tick(FPS)
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.move(-player.speed)
        if keys[pygame.K_RIGHT]:
            player.move(player.speed)
        if keys[pygame.K_SPACE]:
            bullet = Bullet(player.rect.centerx, player.rect.top)
            bullets.append(bullet)
            shoot_sound.play()

        for bullet in bullets[:]:
            bullet.move()
            if bullet.rect.y < 0:
                bullets.remove(bullet)

        for alien in aliens[:]:
            alien.move()
            if alien.rect.y > HEIGHT:
                aliens.remove(alien)
                aliens.append(Alien(random.randint(0, WIDTH - 40), random.randint(-100, -40)))
            for bullet in bullets[:]:
                if bullet.rect.colliderect(alien.rect):
                    bullets.remove(bullet)
                    aliens.remove(alien)
                    explosion_sound.play()
                    score += 0
                    aliens.append(Alien(random.randint(0, WIDTH - 40), random.randint(-100, -40)))

        player.draw()
        for alien in aliens:
            alien.draw()
        for bullet in bullets:
            bullet.draw()

        # Draw score
        font = pygame.font.Font(None, 36)
        score_text = font.render(f'Score: {score}', True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()