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
snd_door = pygame.mixer.Sound("door.wav")

# --- کدهای جدید جلسه ۷: سیستم جان و صدمه ---
snd_hit = pygame.mixer.Sound("hit.wav")

img_heart = load_sprite("life_heart.png", (24, 24))

hero = {
    "rect": pygame.Rect(95, 95, 30, 32),
    "speed": 5,
    "facing": "right",
    "hp": 100,
    "lives": 4,
    "invincible": 0,
    "has_key": False
}

def hurt_hero():
    hero["hp"] -= 35
    hero["invincible"] = 40
    snd_hit.play()
    if hero["hp"] <= 0:
        hero["lives"] -= 1
        hero["hp"] = 100
        hero["rect"].topleft = (95, 95)

bold_font = pygame.font.Font(None, 32)
img_robot = load_sprite("robot_helper.png", (44, 44))
robot_rect = pygame.Rect(130, 130, 44, 44)
img_coin = load_sprite("gold_coins.png", (28, 28))
img_chest_close = load_sprite("chest_closed.png", (38, 38))
img_potion = load_sprite("potion_red.png", (26, 26))
chest_rect = pygame.Rect(110, 580, 38, 38)
potion_rect = pygame.Rect(510, 560, 26, 26)

skeleton_frames = [load_sprite(f"skeleton_enemy_0{i}.png", (38, 38)) for i in range(1, 6)]

skeletons = [
    {"rect": pygame.Rect(330, 210, 36, 36), "speed": 2, "min_x": 310, "max_x": 420},
    {"rect": pygame.Rect(520, 180, 36, 36), "speed": -2, "min_x": 480, "max_x": 680},
    {"rect": pygame.Rect(320, 460, 36, 36), "speed": 2, "min_x": 300, "max_x": 420},
    {"rect": pygame.Rect(510, 520, 36, 36), "speed": -2, "min_x": 490, "max_x": 690}
]

coins = [
    {"rect": pygame.Rect(140, 260, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(370, 110, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(580, 200, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(330, 570, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(640, 570, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(880, 140, 28, 28), "active": True, "timer": 0}
]

score = 0
chest_opened = False
has_potion = True

hero_idle = [load_sprite(f"hero_idle_0{i}.png", (56, 56)) for i in range(1, 5)]
hero_walk = [load_sprite(f"hero_walk_0{i}.png", (56, 56)) for i in range(1, 5)]
img_key = load_sprite("magic_key.png", (30, 30))

walls = [
    pygame.Rect(266, 60, 26, 110),
    pygame.Rect(266, 235, 26, 135),
    pygame.Rect(440, 440, 26, 140),
    pygame.Rect(470, 280, 262, 44),
    pygame.Rect(740, 60, 26, 115),
    pygame.Rect(740, 390, 26, 145)
]
door_rect = pygame.Rect(732, 272, 34, 62)
key_rect = pygame.Rect(410, 160, 30, 30)
door_open = False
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

    active_walls = walls if door_open else walls + [door_rect]

    hero["rect"].x += mx * hero["speed"]
    for w in active_walls:
        if hero["rect"].colliderect(w): hero["rect"].x -= mx * hero["speed"]

    hero["rect"].y += my * hero["speed"]
    for w in active_walls:
        if hero["rect"].colliderect(w): hero["rect"].y -= my * hero["speed"]

    hero["rect"].clamp_ip(pygame.Rect(65, 75, WIDTH - 145, HEIGHT - 150))

    if hero["invincible"] > 0:
        hero["invincible"] -= 1

    if not hero["has_key"] and hero["rect"].colliderect(key_rect):
        hero["has_key"] = True
        snd_coin.play()

    if hero["has_key"] and not door_open and hero["rect"].colliderect(door_rect.inflate(30, 30)):
        door_open = True
        snd_door.play()

    for coin in coins:
        if coin["active"] and hero["rect"].colliderect(coin["rect"]):
            coin["active"] = False
            coin["timer"] = 250
            score += 50
            snd_coin.play()
        elif not coin["active"]:
            coin["timer"] -= 1
            if coin["timer"] <= 0: coin["active"] = True

    if not chest_opened and hero["rect"].colliderect(chest_rect):
        chest_opened = True
        score += 250
        snd_coin.play()

    if has_potion and hero["rect"].colliderect(potion_rect):
        has_potion = False
        hero["hp"] = 100
        hero["lives"] = min(5, hero["lives"] + 1)
        snd_coin.play()

    for sk in skeletons:
        sk["rect"].x += sk["speed"]
        if sk["rect"].x < sk["min_x"] or sk["rect"].x > sk["max_x"]:
            sk["speed"] = -sk["speed"]
        if hero["rect"].colliderect(sk["rect"]) and hero["invincible"] == 0:
            hurt_hero()

    canvas.blit(bg_img, (0, 0))
    canvas.blit(img_robot, robot_rect)
    if not hero["has_key"]: canvas.blit(img_key, key_rect)
    if not chest_opened: canvas.blit(img_chest_close, chest_rect)
    if has_potion: canvas.blit(img_potion, potion_rect)
    for coin in coins:
        if coin["active"]: canvas.blit(img_coin, coin["rect"])

    for sk in skeletons:
        img = skeleton_frames[(frame_counter // 8) % len(skeleton_frames)]
        canvas.blit(img, sk["rect"])

    if hero["invincible"] % 4 < 2:
        img_list = hero_walk if (mx != 0 or my != 0) else hero_idle
        img = img_list[(frame_counter // 7) % 4]
        canvas.blit(pygame.transform.flip(img, True, False) if hero["facing"] == "left" else img, (hero["rect"].x - 13, hero["rect"].y - 14))

    # رسم نوار قرمز جان (محاسبه عرض با ۲.۱۶) و قلب‌ها
    canvas.blit(bold_font.render("HP", True, (255, 255, 255)), (30, 24))
    pygame.draw.rect(canvas, (35, 40, 55), (75, 22, 220, 24), border_radius=6)
    pygame.draw.rect(canvas, (240, 50, 60), (77, 24, int((hero["hp"] / 100) * 216), 20), border_radius=4)
    for i in range(hero["lives"]):
        canvas.blit(img_heart, (75 + (i * 26), 50))

    score_box = pygame.Rect(WIDTH // 2 - 120, 18, 240, 36)
    pygame.draw.rect(canvas, (25, 28, 38), score_box, border_radius=8)
    pygame.draw.rect(canvas, (240, 180, 50), score_box, 2, border_radius=8)
    canvas.blit(img_coin, (score_box.x + 10, score_box.y + 5))
    canvas.blit(bold_font.render(f"SCORE: {score}", True, (255, 215, 70)), (score_box.x + 45, score_box.y + 6))

    screen.blit(canvas, (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()