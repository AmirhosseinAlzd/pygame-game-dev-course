import pygame, sys, time
from pygame.locals import *

# Set up pygame.
pygame.init()

WHITE = (255,255,255)

# Set up the window.
WINDOWWIDTH = 800
WINDOWHEIGHT = 800
windowSurface = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT), 0, 32)
pygame.display.set_caption('Alizadeh')

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYDOWN:
            if event.key == K_q:
                pygame.quit()
                sys.exit()
    windowSurface.fill(WHITE)
    pygame.display.update()




