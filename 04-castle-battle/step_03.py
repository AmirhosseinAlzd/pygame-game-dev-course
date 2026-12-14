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

snd_coin = pygame.mixer.Sound("coin.wav")

hero_idle = [load_sprite(f"hero_idle_0{i}.png", (56, 56)) for i in range(1, 5)]
hero_walk = [load_sprite(f"hero_walk_0{i}.png", (56, 56)) for i in range(1, 5)]

# تصاویر صندوقچه و معجون (منتقل شده از جلسه ۵ برای تعادل حجم)
img_chest_close = load_sprite("chest_closed.png", (38, 38))
img_potion = load_sprite("potion_red.png", (26, 26))
chest_rect = pygame.Rect(110, 580, 38, 38)
potion_rect = pygame.Rect(510, 560, 26, 26)

chest_opened = False
has_potion = True

# دیوارهای سنگی قلعه
walls = [
    pygame.Rect(266, 60, 26, 110),
    pygame.Rect(266, 235, 26, 135),
    pygame.Rect(440, 440, 26, 140),
    pygame.Rect(470, 280, 262, 44),
    pygame.Rect(740, 60, 26, 115),
    pygame.Rect(740, 390, 26, 145)
]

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

    keys = pygame.key.get_pressed()
    mx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
    my = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])

    if mx > 0: hero["facing"] = "right"
    elif mx < 0: hero["facing"] = "left"
    elif my > 0: hero["facing"] = "down"
    elif my < 0: hero["facing"] = "up"

    # حرکت افقی و برخورد با دیوارها
    hero["rect"].x += mx * hero["speed"]
    for w in walls:
        if hero["rect"].colliderect(w):
            hero["rect"].x -= mx * hero["speed"]

    # حرکت عمودی و برخورد با دیوارها
    hero["rect"].y += my * hero["speed"]
    for w in walls:
        if hero["rect"].colliderect(w):
            hero["rect"].y -= my * hero["speed"]

    # مهار شوالیه در مرزهای صفحه
    hero["rect"].clamp_ip(pygame.Rect(65, 75, WIDTH - 145, HEIGHT - 150))

    # منطق باز کردن صندوقچه و برداشتن معجون
    if not chest_opened and hero["rect"].colliderect(chest_rect):
        chest_opened = True
        snd_coin.play()

    if has_potion and hero["rect"].colliderect(potion_rect):
        has_potion = False
        snd_coin.play()

    canvas.blit(bg_img, (0, 0))
    if not chest_opened: canvas.blit(img_chest_close, chest_rect)
    if has_potion: canvas.blit(img_potion, potion_rect)

    img_list = hero_walk if (mx != 0 or my != 0) else hero_idle
    img = img_list[(frame_counter // 7) % 4]
    canvas.blit(pygame.transform.flip(img, True, False) if hero["facing"] == "left" else img, (hero["rect"].x - 13, hero["rect"].y - 14))

    screen.blit(canvas, (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()