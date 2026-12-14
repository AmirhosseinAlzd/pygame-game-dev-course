import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # load images and sounds from this folder
import pygame

pygame.init()

WIDTH, HEIGHT = 1024, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("نبرد در قلعه اسرارآمیز ⚔️")
clock = pygame.time.Clock()
canvas = pygame.Surface((WIDTH, HEIGHT))

def load_sprite(name, size):

    img = pygame.image.load(name)
    return pygame.transform.scale(img, size)


bg_img = pygame.image.load("backk.png")
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))


# --- کدهای جدید جلسه ۳: فریم‌ها و مشخصات قهرمان ---
hero_idle = [load_sprite(f"hero_idle_0{i}.png", (56, 56)) for i in range(1, 5)]
hero_walk = [load_sprite(f"hero_walk_0{i}.png", (56, 56)) for i in range(1, 5)]

hero = {
    "rect": pygame.Rect(95, 95, 30, 32),
    "speed": 5,
    "facing": "right"
}
frame_counter = 0

running = True
while running:
    frame_counter += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # کنترل جهت با تفریق کلیدها
    keys = pygame.key.get_pressed()
    mx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
    my = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])

    if mx > 0: hero["facing"] = "right"
    elif mx < 0: hero["facing"] = "left"
    elif my > 0: hero["facing"] = "down"
    elif my < 0: hero["facing"] = "up"

    hero["rect"].x += mx * hero["speed"]
    hero["rect"].y += my * hero["speed"]

    canvas.blit(bg_img, (0, 0))

    # رسم انیمیشن متناسب با راه رفتن یا ایستادن
    img_list = hero_walk if (mx != 0 or my != 0) else hero_idle
    img = img_list[(frame_counter // 7) % 4]
    if hero["facing"] == "left":
        img = pygame.transform.flip(img, True, False)
    canvas.blit(img, (hero["rect"].x, hero["rect"].y))

    screen.blit(canvas, (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()