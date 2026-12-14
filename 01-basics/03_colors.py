import pygame, sys, time
from pygame.locals import *

# Set up pygame.
pygame.init()

BLACK = (  0, 0, 0)
WHITE = (255, 255, 255)
RED   = (255, 0,0)
GREEN = ( 0, 255, 0)
BLUE  = ( 0, 0, 255)

WINDOWWIDTH = 800
WINDOWHEIGHT = 800
windowSurface = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT), 0, 32)
pygame.display.set_caption('PythonTeek_Alizadeh')

while True:
    # Check for the QUIT event.
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
        if event.type == KEYUP :
            if event.key== K_q :
                pygame.quit()
                sys.exit()
        if event.type == KEYDOWN :
            if event.key== K_q :
                pygame.quit()
                sys.exit()
    windowSurface.fill(BLUE)

    pygame.display.update()