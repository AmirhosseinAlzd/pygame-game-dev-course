import pygame
import random

# Initialize Pygame
pygame.init()

# Game Variables
screen_width = 800
screen_height = 400
ground_height = screen_height-60
dino_height = 40
dino_width = 70
dino_pos = [50, ground_height - dino_height]
cactus_dimensions = [(20, 40), (15, 30)]  # (width, height) for each cactus image
jump_height = 150
game_speed = 7
jumping = False
game_over = False
score = 0
jump_sound = pygame.mixer.Sound('for teachers\pickup.wav')

# Set up the display
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Dino Game with Multiple Cacti")

# Load images
dino_img = pygame.transform.scale(pygame.image.load('for teachers\Dino game\Dino.png'), (dino_width, dino_height))
cactus_imgs = [
    pygame.transform.scale(pygame.image.load('for teachers/Dino game/LargeCactus1.png'), cactus_dimensions[0]),
    pygame.transform.scale(pygame.image.load('for teachers/Dino game/LargeCactus2.png'), cactus_dimensions[1])
]
track_img = pygame.transform.scale(pygame.image.load('for teachers/Dino game/Track.png'), (screen_width, 30))
game_over_img = pygame.image.load('for teachers/Dino game/GameOver.png')


# Font for score
font = pygame.font.Font(None, 36)

# Function to draw ground
def draw_ground():
    screen.blit(track_img, (0, ground_height))

# Function to draw cacti
def draw_cacti(cacti):
    for cactus in cacti:
        screen.blit(cactus['image'], (cactus['pos_x'], cactus['pos_y']))

# Function to show score
def show_score():
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))

    
# Main game loop
running = True
cactus_list = []  # List to keep track of cacti

while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and not jumping and not game_over:
            jumping = True
            jump_peak = dino_pos[1] - jump_height
            jump_sound.play()

    # Dino jump logic
    if jumping:
        if dino_pos[1] > jump_peak:
            dino_pos[1] -= 15
        else:
            jumping = False
    else:
        if dino_pos[1] < ground_height - dino_height:
            dino_pos[1] += 15

    # Cactus movement logic
    if not game_over:
        score +=1
        if not cactus_list or cactus_list[-1]['pos_x'] < screen_width - 250:  # Add a new cactus
            cactus_type = random.choice([0, 1])
            new_cactus = {
                'image': cactus_imgs[cactus_type],
                'pos_x': screen_width,
                'pos_y': ground_height - cactus_dimensions[cactus_type][1],
                'width': cactus_dimensions[cactus_type][0],
                'height': cactus_dimensions[cactus_type][1]
            }
            cactus_list.append(new_cactus)

        # Move cacti
        for cactus in cactus_list:
            cactus['pos_x'] -= game_speed

        # Remove cacti that have moved off screen
        cactus_list = [cactus for cactus in cactus_list if cactus['pos_x'] > -cactus['width']]

    # Check for collisions
    for cactus in cactus_list:
        if dino_pos[0] < cactus['pos_x'] + cactus['width'] and cactus['pos_x'] < dino_pos[0] + dino_width:
            if dino_pos[1] + dino_height > cactus['pos_y']:
                game_over = True  # End game on collision

    # Drawing
    screen.fill((255, 255, 255))
    draw_ground()
    draw_cacti(cactus_list)
    show_score()  # Display the current score
    screen.blit(dino_img, dino_pos)
    if game_over:
        screen.blit(game_over_img, (screen_width // 2 - game_over_img.get_width() // 2, screen_height // 2 - game_over_img.get_height() // 2))
    pygame.display.flip()

    # Cap the frame rate
    pygame.time.Clock().tick(30)

pygame.quit()
