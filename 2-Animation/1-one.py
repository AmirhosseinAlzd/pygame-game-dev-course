# جلسه چهارم، بخش اول: ساخت شیء ثابت

import pygame, sys
from pygame.locals import *

# راه‌اندازی اولیه
pygame.init()

# تنظیمات پنجره
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 500
windowSurface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('ساخت شیء')

# تعریف رنگ‌ها
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# ## --- قسمت جدید: ساخت دیکشنری برای شیء --- ##
# با استفاده از یک دیکشنری، اطلاعات مربع را ذخیره می‌کنیم
# این کار کد را بسیار تمیزتر و مدیریت آن را راحت‌تر می‌کند
box = {
    'rect': pygame.Rect(300, 200, 50, 50), # موقعیت و اندازه با Rect
    'color': RED,
}
# ## ----------------------------------------- ##

# حلقه اصلی بازی
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    # پس‌زمینه را سیاه می‌کنیم
    windowSurface.fill(BLACK)

    # مربع را با استفاده از اطلاعات دیکشنری رسم می‌کنیم
    pygame.draw.rect(windowSurface, box['color'], box['rect'])

    # آپدیت صفحه
    pygame.display.update()