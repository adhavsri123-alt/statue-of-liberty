import pygame, random, sys

# Initialize pygame
pygame.init()

# Window setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🗽 Catch the Stars for Liberty")

# Colors
BLUE = (20, 20, 80)
WHITE = (255, 255, 255)
YELLOW = (255, 230, 100)
GREEN = (50, 255, 100)

# Statue (player)
statue = pygame.Rect(WIDTH//2 - 25, HEIGHT - 50, 50, 50)
statue_speed = 6

# Falling stars
stars = []
star_speed = 4

# Score
score = 0
font = pygame.font.SysFont(None, 36)
clock = pygame.time.Clock()

def new_star():
    x = random.randint(0, WIDTH - 20)
    stars.append(pygame.Rect(x, 0, 20, 20))

# Main game loop
while True:
    screen.fill(BLUE)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move player
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and statue.left > 0:
        statue.x -= statue_speed
    if keys[pygame.K_RIGHT] and statue.right < WIDTH:
        statue.x += statue_speed

    # Create new stars
    if random.randint(1, 20) == 1:
        new_star()

    # Move stars
    for star in stars[:]:
        star.y += star_speed
        if star.colliderect(statue):
            stars.remove(star)
            score += 1
        elif star.y > HEIGHT:
            stars.remove(star)
            score -= 1

    # Draw everything
    pygame.draw.rect(screen, GREEN, statue)  # Statue base
    for star in stars:
        pygame.draw.circle(screen, YELLOW, star.center, 10)

    # Draw score
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    # Update display
    pygame.display.flip()
    clock.tick(30)