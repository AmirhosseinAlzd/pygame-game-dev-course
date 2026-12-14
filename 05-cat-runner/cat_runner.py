import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # load images and sounds from this folder
import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Initialize screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  
pygame.display.set_caption("Cat Runner")

# Clock for controlling frame rate
clock = pygame.time.Clock()

# Load assets
cat_image = pygame.image.load("cat.png")  # Replace with your cat image path
cat_image = pygame.transform.scale(cat_image, (50, 50))  # Resize cat image
obstacle_image = pygame.image.load("obstacle.png")  # Replace with your obstacle image path
obstacle_image = pygame.transform.scale(obstacle_image, (50, 50))  # Resize obstacle image

# Cat properties
cat_x = 100
cat_y = SCREEN_HEIGHT - 70
cat_velocity_y = 0
gravity = 1
is_jumping = False

# Obstacle properties
obstacles = []
obstacle_speed = 5
spawn_timer = 0
spawn_interval = 7  # Spawn an obstacle every 10 seconds

# Score
score = 0
font = pygame.font.Font(None, 36)

# Function to display score
def display_score():
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

# Main game loop
running = True
while running:
    screen.fill(WHITE)  # Clear screen

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not is_jumping:
                cat_velocity_y = -15  # Jump velocity
                is_jumping = True

    # Update cat position
    cat_y += cat_velocity_y
    cat_velocity_y += gravity

    # Prevent cat from falling below ground
    if cat_y >= SCREEN_HEIGHT - 70:
        cat_y = SCREEN_HEIGHT - 70
        is_jumping = False

    # Spawn obstacles
    spawn_timer += clock.get_time() / 1000  # Convert milliseconds to seconds
    if spawn_timer >= spawn_interval:
        obstacles.append([SCREEN_WIDTH, SCREEN_HEIGHT - 70])  # Spawn at right edge
        spawn_timer = 0

    # Move obstacles
    for obstacle in obstacles:
        obstacle[0] -= obstacle_speed

    # Remove off-screen obstacles
    obstacles = [obstacle for obstacle in obstacles if obstacle[0] > -50]

    # Check for collisions
    cat_rect = pygame.Rect(cat_x, cat_y, 50, 50)
    for obstacle in obstacles:
        obstacle_rect = pygame.Rect(obstacle[0], obstacle[1], 50, 50)
        if cat_rect.colliderect(obstacle_rect):
            print("Game Over!")
            running = False

    # Draw cat
    screen.blit(cat_image, (cat_x, cat_y))

    # Draw obstacles
    for obstacle in obstacles:
        screen.blit(obstacle_image, (obstacle[0], obstacle[1]))

    # Update score
    score += 1
    display_score()

    # Update display
    pygame.display.flip()

    # Control frame rate
    clock.tick(30)

# Quit pygame
pygame.quit()
sys.exit()