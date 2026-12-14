# جلسه چهارم، بخش سوم: برخورد با لبه‌ها

import pygame, sys
from pygame.locals import *

pygame.init()

WINDOW_WIDTH = 600
WINDOW_HEIGHT = 500
windowSurface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('برخورد با لبه‌ها')

BLACK = (0, 0, 0)
RED = (255, 0, 0)

MOVESPEED = 1

# ## --- قسمت جدید: تعریف تمام جهت‌ها --- ##
DOWNRIGHT = 'downright'
DOWNLEFT = 'downleft'
UPRIGHT = 'upright'
UPLEFT = 'upleft'
# ## ---------------------------------- ##

box = {
    'rect': pygame.Rect(50, 50, 50, 50),
    'color': RED,
    'dir': DOWNRIGHT,
}


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    # --- منطق حرکت (کامل شده برای تمام جهت‌ها) ---
    if box['dir'] == DOWNRIGHT:
        box['rect'].left += MOVESPEED
        box['rect'].top += MOVESPEED
    if box['dir'] == DOWNLEFT:
        box['rect'].left -= MOVESPEED
        box['rect'].top += MOVESPEED
    if box['dir'] == UPRIGHT:
        box['rect'].left += MOVESPEED
        box['rect'].top -= MOVESPEED
    if box['dir'] == UPLEFT:
        box['rect'].left -= MOVESPEED
        box['rect'].top -= MOVESPEED

    # ## --- قسمت جدید: منطق بازگشت از لبه‌ها --- ##
    # اگر جعبه به لبه پایین خورد
    if box['rect'].bottom > WINDOW_HEIGHT:
        if box['dir'] == DOWNLEFT: box['dir'] = UPLEFT
        if box['dir'] == DOWNRIGHT: box['dir'] = UPRIGHT
    # اگر جعبه به لبه بالا خورد
    if box['rect'].top < 0:
        if box['dir'] == UPLEFT: box['dir'] = DOWNLEFT
        if box['dir'] == UPRIGHT: box['dir'] = DOWNRIGHT
    # اگر جعبه به لبه راست خورد
    if box['rect'].right > WINDOW_WIDTH:
        if box['dir'] == DOWNRIGHT: box['dir'] = DOWNLEFT
        if box['dir'] == UPRIGHT: box['dir'] = UPLEFT
    # اگر جعبه به لبه چپ خورد
    if box['rect'].left < 0:
        if box['dir'] == DOWNLEFT: box['dir'] = DOWNRIGHT
        if box['dir'] == UPLEFT: box['dir'] = UPRIGHT
    # ## --------------------------------------- ##

    windowSurface.fill(BLACK)
    pygame.draw.rect(windowSurface, box['color'], box['rect'])
    pygame.display.update()