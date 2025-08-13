import pygame
import random

# Initialize Pygame
pygame.init()

# Set up the game window
win_width = 500
win_height = 800
win = pygame.display.set_mode((win_width, win_height))
pygame.display.set_caption("Flappy Bird")

# Define colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

# Set up the bird
bird_width = 50
bird_height = 50
bird_x = 50
bird_y = 300
bird_vel = 5

# Set up the pipes
pipe_width = 50
pipe_gap = 200
pipe_vel = 5
pipes = []

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update bird position
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        bird_y -= bird_vel * 2
    else:
        bird_y += bird_vel

    # Update pipe positions
    for pipe in pipes:
        pipe[0] -= pipe_vel
        if pipe[0] <= 0:
            pipes.remove(pipe)
        if bird_x + bird_width > pipe[0] and bird_x < pipe[0] + pipe_width:
            if bird_y < pipe[1] or bird_y + bird_height > pipe[1] + pipe_gap:
                running = False

    # Add new pipes
    if len(pipes) < 5:
        pipe_y = random.randint(0, win_height - pipe_gap)
        pipes.append([win_width, pipe_y])

    # Draw everything
    win.fill(white)
    pygame.draw.rect(win, black, (bird_x, bird_y, bird_width, bird_height))
    for pipe in pipes:
        pygame.draw.rect(win, black, (pipe[0], 0, pipe_width, pipe[1]))
        pygame.draw.rect(win, black, (pipe[0], pipe[1] + pipe_gap, pipe_width, win_height - pipe[1] - pipe_gap))
    pygame.display.update()

# Quit the game
pygame.quit()
