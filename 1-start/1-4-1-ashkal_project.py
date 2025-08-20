# جلسه سوم، پروژه نهایی: ساخت صورتک خندان

import pygame, sys
from pygame.locals import *

pygame.init()

# تنظیمات پنجره
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 500
windowSurface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('پروژه صورتک!')

# تعریف رنگ‌ها
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)

# حلقه اصلی بازی
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    # 1. پس‌زمینه را سفید می‌کنیم
    windowSurface.fill(WHITE)

    # 2. صورت: یک دایره بزرگ زرد و توپر در مرکز صفحه
    # مرکز صفحه: (300, 250)
    pygame.draw.circle(windowSurface, YELLOW, (300, 250), 150)

    # 3. چشم چپ: یک دایره کوچک سیاه و توپر
    pygame.draw.circle(windowSurface, BLACK, (240, 200), 25)

    # 4. چشم راست: یک دایره کوچک سیاه و توپر دیگر
    pygame.draw.circle(windowSurface, BLACK, (360, 200), 25)

    # 5. دهان خندان: یک مستطیل قرمز و توپر
    # شروع از (x=250, y=320) با عرض 100 و ارتفاع 30
    pygame.draw.rect(windowSurface, RED, (250, 320, 100, 30))

    # آپدیت نهایی صفحه
    pygame.display.update()