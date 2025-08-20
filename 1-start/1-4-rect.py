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

# برای رسم چند ضلعی
triangle_points = [(146, 0), (291, 106), (0, 106)]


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

    # ## --- قسمت جدید درس چهارم --- ##
    # 2. یک مستطیل قرمز رسم می‌کنیم
    #              کجا؟   چه رنگی؟  (شروع از x=300, y=200, با عرض 200 و ارتفاع 100)
    pygame.draw.rect(windowSurface, RED, (300, 200, 200, 100))
    # ## --------------------------- ##
  # ## رسم دایره ##
    # دستور رسم دایره:
    # 1. کجا؟ (windowSurface)
    # 2. چه رنگی؟ (BLUE)
    # 3. مختصات مرکز دایره به صورت (x, y)
    # 4. شعاع دایره
    pygame.draw.circle(windowSurface, BLUE, (100, 100), 30)


    # ## رسم خط ##
    # دستور رسم خط:
    # 1. کجا؟ (windowSurface)
    # 2. چه رنگی؟ (GREEN)
    # 3. نقطه شروع خط به صورت (x, y)
    # 4. نقطه پایان خط به صورت (x, y)
    # 5. ضخامت خط (اختیاری)
    pygame.draw.line(windowSurface, GREEN, (60, 60), (120, 60), 4)


    # ## رسم چندضلعی ##
    # دستور رسم چندضلعی:
    # 1. کجا؟ (windowSurface)
    # 2. چه رنگی؟ (BLACK)
    # 3. لیستی از نقاط گوشه‌های شکل
    pygame.draw.polygon(windowSurface, BLACK, triangle_points)

    
    # 3. صفحه را آپدیت می‌کنیم تا همه چیز نمایش داده شود
    pygame.display.update()