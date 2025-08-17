# جلسه سوم، بخش پنجم: شکل توپر و توخالی

import pygame, sys
from pygame.locals import *

pygame.init()
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 400
windowSurface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('توپر در برابر توخالی')

# تعریف رنگ‌ها
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    windowSurface.fill(WHITE)

    # ## درک پارامتر ضخامت (width) ##

    # دایره توپر: پارامتر ضخامت ندارد یا مقدار آن 0 است.
    pygame.draw.circle(windowSurface, BLUE, (150, 150), 60, 0) # 0 یعنی توپر

    # مستطیل توخالی: پارامتر ضخامت یک عدد بزرگتر از 0 است.
    # این عدد ضخامت حاشیه را مشخص می‌کند.
    pygame.draw.rect(windowSurface, RED, (300, 100, 100, 100), 5) # حاشیه با ضخامت 5 پیکسل

    pygame.display.update()