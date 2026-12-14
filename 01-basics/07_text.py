import pygame, sys, time
from pygame.locals import *

# Set up pygame.
pygame.init()

# تعریف رنگ‌ها
BLACK = (  0,   0,   0)
WHITE = (255, 255, 255)
RED   = (255,   0,   0)
GREEN = (  0, 255,   0)
BLUE  = (  0,   0, 255)

# تنظیمات پنجره
WINDOWWIDTH = 800
WINDOWHEIGHT = 800
windowSurface = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT), 0, 32)
pygame.display.set_caption('PythonTeek_Alizadeh')

# --- آماده‌سازی متن ---
# 1. ساخت فونت
basicFont = pygame.font.SysFont(None, 48)

# 2. آماده کردن متن و گرفتن مستطیل آن
text = basicFont.render('Hello Python!', True, WHITE)
textRect = text.get_rect()

# ## --- بخش اصلاح شده و ساده‌تر --- ##
# 3. موقعیت‌دهی متن با مشخص کردن گوشه بالا-چپ
#    با تغییر این دو عدد، جای متن را عوض کنید!
textRect.topleft = (320, 380)
# ## ------------------------------ ##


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

    # 1. پس‌زمینه را رنگ می‌کنیم
    windowSurface.fill(BLUE)

    # 2. مستطیل قرمز را رسم می‌کنیم
    #pygame.draw.rect(windowSurface, RED, (300, 200, 200, 100))

    # 3. متنی که آماده کرده بودیم را روی صفحه می‌چسبانیم
    windowSurface.blit(text, textRect)

    # 4. صفحه را آپدیت می‌کنیم
    pygame.display.update()