import pygame, sys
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
pygame.display.set_caption('چرخش متن!')

# --- آماده‌سازی متن ---
# 1. ساخت فونت
basicFont = pygame.font.SysFont(None, 48)

# 2. آماده کردن متن به صورت عادی و افقی
text = basicFont.render('Hello Python!', True, WHITE)

# ## --- قسمت جدید: چرخش متن --- ##
# 3. یک نسخه چرخانده شده از متن با زاویه 90 درجه می‌سازیم
#    زاویه مثبت، در جهت خلاف عقربه‌های ساعت می‌چرخاند
rotated_text = pygame.transform.rotate(text, 90)
# ## -------------------------- ##

# 4. حالا از متن چرخانده شده مستطیل می‌گیریم
textRect = rotated_text.get_rect()

# 5. موقعیت مرکز مستطیل را مشخص می‌کنیم
textRect.center = (400, 400) # در مرکز صفحه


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
    pygame.draw.rect(windowSurface, RED, (300, 200, 200, 100))

    # 3. متن چرخانده شده را روی صفحه می‌چسبانیم
    windowSurface.blit(rotated_text, textRect)

    # 4. صفحه را آپدیت می‌کنیم
    pygame.display.update()