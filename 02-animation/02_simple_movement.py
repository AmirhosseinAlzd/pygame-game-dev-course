# جلسه چهارم، بخش دوم: حرکت ساده

import pygame, sys
from pygame.locals import *

pygame.init()

# تنظیمات پنجره
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 500
windowSurface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('حرکت ساده')

# تعریف رنگ‌ها
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# ## --- قسمت جدید: افزودن سرعت و جهت --- ##
MOVESPEED = 4 # سرعت حرکت: 4 پیکسل در هر فریم
DOWNRIGHT = 'downright' # یک ثابت رشته‌ای برای نام جهت

box = {
    'rect': pygame.Rect(50, 50, 50, 50), # موقعیت اولیه را تغییر دادیم
    'color': RED,
    'dir': DOWNRIGHT, # جهت حرکت اولیه
}
# ## ------------------------------------- ##

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    # ## --- قسمت جدید: منطق حرکت --- ##
    # قبل از رسم، موقعیت مربع را بر اساس جهت و سرعتش آپدیت می‌کنیم
    if box['dir'] == DOWNRIGHT:
        box['rect'].left += MOVESPEED
        box['rect'].top += MOVESPEED
    # ## --------------------------- ##

    # پس‌زمینه را سیاه می‌کنیم
    windowSurface.fill(BLACK)

    # مربع را در موقعیت جدیدش رسم می‌کنیم
    pygame.draw.rect(windowSurface, box['color'], box['rect'])

    pygame.display.update()