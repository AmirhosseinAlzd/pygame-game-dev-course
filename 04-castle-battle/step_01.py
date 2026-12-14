import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # load images and sounds from this folder
import pygame

# ۱. بیدارباش عمومی
pygame.init()

# ۲. دروازه ۱۰۲۴ در ۷۲۰ و بوم نقاشی
WIDTH, HEIGHT = 1024, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("نبرد در قلعه اسرارآمیز ⚔️")
clock = pygame.time.Clock()
canvas = pygame.Surface((WIDTH , HEIGHT))

# ۳. تابع هوشمند لود تصاویر
def load_sprite(name, size):
    
    img = pygame.image.load(name)
    return pygame.transform.scale(img, size)

bg_img = pygame.image.load("backk.png")
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))


# ۴. حلقه تپش زمان (قلب تپنده بازی)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    canvas.blit(bg_img, (0, 0))

    screen.blit(canvas, (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()