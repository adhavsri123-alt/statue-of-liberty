import pygame, random, sys

# Initialize pygame
pygame.init()

# Window setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🗽 Catch the Stars for Liberty")

# Load background (optional — if you want your old bg, add here)
# bg = pygame.image.load("5570260e-230c-404b-aea2-abd968ec584b.jpg")
# bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

# Colors
BLUE = (20, 20, 80)
WHITE = (255, 255, 255)
YELLOW = (255, 230, 100)

# Load Statue of Liberty image
statue_img = pygame.image.load("./liberty111/image.png")
statue_img = pygame.transform.scale(statue_img, (60, 80))  # resize as needed

# Statue (player)
statue = statue_img.get_rect(center=(WIDTH // 2, HEIGHT - 40))
statue_speed = 6

# Falling stars
stars = []
star_speed = 0.2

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
    # screen.blit(bg, (0, 0))   # uncomment this line if using background image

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
    for star in stars:
        pygame.draw.circle(screen, YELLOW, star.center, 10)
    screen.blit(statue_img, statue)

    # Draw score
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    # Update display
    pygame.display.flip()
    clock.tick(30)
