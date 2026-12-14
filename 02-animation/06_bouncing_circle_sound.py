import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # load images and sounds from this folder
import pygame, sys, time
from pygame.locals import *

# Init pygame
pygame.init()

# Init mixer for sound
pygame.mixer.init()

# Load sound (فایل رو توی همین پوشه بذار)
hit_sound = pygame.mixer.Sound("hit.wav")

# Window size
WINDOWWIDTH = 800
WINDOWHEIGHT = 800
windowSurface = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT), 0, 32)
pygame.display.set_caption('Bouncing Circle with Sound')

# Directions
DOWNLEFT = 'downleft'
DOWNRIGHT = 'downright'
UPLEFT = 'upleft'
UPRIGHT = 'upright'

MOVESPEED = 4

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Circle data
circle = {'pos':[300, 300], 'radius':40, 'color':RED, 'dir':UPRIGHT}

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    windowSurface.fill(WHITE)

    # Move the circle
    if circle['dir'] == DOWNLEFT:
        circle['pos'][0] -= MOVESPEED
        circle['pos'][1] += MOVESPEED
    if circle['dir'] == DOWNRIGHT:
        circle['pos'][0] += MOVESPEED
        circle['pos'][1] += MOVESPEED
    if circle['dir'] == UPLEFT:
        circle['pos'][0] -= MOVESPEED
        circle['pos'][1] -= MOVESPEED
    if circle['dir'] == UPRIGHT:
        circle['pos'][0] += MOVESPEED
        circle['pos'][1] -= MOVESPEED

    # Collision check
    if circle['pos'][1] - circle['radius'] < 0:  # Top
        hit_sound.play()
        if circle['dir'] == UPLEFT:
            circle['dir'] = DOWNLEFT
        if circle['dir'] == UPRIGHT:
            circle['dir'] = DOWNRIGHT

    if circle['pos'][1] + circle['radius'] > WINDOWHEIGHT:  # Bottom
        hit_sound.play()
        if circle['dir'] == DOWNLEFT:
            circle['dir'] = UPLEFT
        if circle['dir'] == DOWNRIGHT:
            circle['dir'] = UPRIGHT

    if circle['pos'][0] - circle['radius'] < 0:  # Left
        hit_sound.play()
        if circle['dir'] == DOWNLEFT:
            circle['dir'] = DOWNRIGHT
        if circle['dir'] == UPLEFT:
            circle['dir'] = UPRIGHT

    if circle['pos'][0] + circle['radius'] > WINDOWWIDTH:  # Right
        hit_sound.play()
        if circle['dir'] == DOWNRIGHT:
            circle['dir'] = DOWNLEFT
        if circle['dir'] == UPRIGHT:
            circle['dir'] = UPLEFT

    # Draw the circle
    pygame.draw.circle(windowSurface, circle['color'], circle['pos'], circle['radius'])

    pygame.display.update()
    time.sleep(0.02)
