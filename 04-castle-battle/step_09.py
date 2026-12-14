import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # load images and sounds from this folder
import pygame
import math

pygame.init()

WIDTH, HEIGHT = 1024, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("نبرد در قلعه اسرارآمیز ⚔️")
clock = pygame.time.Clock()

font = pygame.font.Font(None, 28)
bold_font = pygame.font.Font(None, 32)
canvas = pygame.Surface((WIDTH, HEIGHT))

def load_sprite(name, size):
    img = pygame.image.load(name)
    return pygame.transform.scale(img, size)

bg_img = pygame.image.load("backk.png")
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

snd_shoot = pygame.mixer.Sound("shoot.wav")
snd_coin = pygame.mixer.Sound("coin.wav")
snd_hit = pygame.mixer.Sound("hit.wav")
snd_door = pygame.mixer.Sound("door.wav")
snd_boss_shoot = pygame.mixer.Sound("boss_shoot.wav")

# --- کدهای جدید جلسه ۱۰: فروشگاه، پرده پایان و ریست ---
snd_buy = pygame.mixer.Sound("buy.wav")

big_font = pygame.font.Font(None, 70)
game_state = "play"

hero = {
    "rect": pygame.Rect(95, 95, 30, 32),
    "speed": 5,
    "facing": "right",
    "hp": 100,
    "lives": 4,
    "invincible": 0,
    "cooldown": 0,
    "double_shot": False,
    "speed_boost": False,
    "has_key": False
}

boss_frames = [load_sprite(f"stone_guardian_boss_0{i}.png", (84, 84)) for i in range(1, 5)]
boss = {"x": 830, "y": 280, "vy": 2.8, "hp": 14, "angle": 0.0, "timer": 0}
boss_bullets = []

player_spells = []

img_robot = load_sprite("robot_helper.png", (44, 44))
robot_rect = pygame.Rect(130, 130, 44, 44)
img_coin = load_sprite("gold_coins.png", (28, 28))
img_potion = load_sprite("potion_red.png", (26, 26))
img_key = load_sprite("magic_key.png", (30, 30))
img_heart = load_sprite("life_heart.png", (24, 24))
img_chest_close = load_sprite("chest_closed.png", (38, 38))

hero_idle = [load_sprite(f"hero_idle_0{i}.png", (56, 56)) for i in range(1, 5)]
hero_walk = [load_sprite(f"hero_walk_0{i}.png", (56, 56)) for i in range(1, 5)]
skeleton_frames = [load_sprite(f"skeleton_enemy_0{i}.png", (38, 38)) for i in range(1, 6)]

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
chest_rect = pygame.Rect(110, 580, 38, 38)
potion_rect = pygame.Rect(510, 560, 26, 26)

score = 0
door_open = False
chest_opened = False
has_potion = True
frame_counter = 0

coins = [
    {"rect": pygame.Rect(140, 260, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(370, 110, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(580, 200, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(330, 570, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(640, 570, 28, 28), "active": True, "timer": 0},
    {"rect": pygame.Rect(880, 140, 28, 28), "active": True, "timer": 0}
]

skeletons = [
    {"rect": pygame.Rect(330, 210, 36, 36), "speed": 2, "min_x": 310, "max_x": 420, "alive": True, "timer": 0},
    {"rect": pygame.Rect(520, 180, 36, 36), "speed": -2, "min_x": 480, "max_x": 680, "alive": True, "timer": 0},
    {"rect": pygame.Rect(320, 460, 36, 36), "speed": 2, "min_x": 300, "max_x": 420, "alive": True, "timer": 0},
    {"rect": pygame.Rect(510, 520, 36, 36), "speed": -2, "min_x": 490, "max_x": 690, "alive": True, "timer": 0}
]

def hurt_hero():
    hero["hp"] -= 35
    hero["invincible"] = 40
    snd_hit.play()
    if hero["hp"] <= 0:
        hero["lives"] -= 1
        hero["hp"] = 100
        hero["rect"].topleft = (95, 95)

running = True
while running:
    frame_counter += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if game_state == "play" and event.key in [pygame.K_SPACE, pygame.K_e]:
                if hero["cooldown"] <= 0:
                    hero["cooldown"] = 15
                    snd_shoot.play()
                    spd = 9
                    vx = spd if hero["facing"] == "right" else (-spd if hero["facing"] == "left" else 0)
                    vy = spd if hero["facing"] == "down" else (-spd if hero["facing"] == "up" else 0)
                    cx, cy = hero["rect"].centerx, hero["rect"].centery
                    player_spells.append([cx, cy, vx, vy])
                    if hero["double_shot"]:
                        offset_x = 0 if vx != 0 else -10
                        offset_y = -10 if vx != 0 else 0
                        player_spells.append([cx + offset_x, cy + offset_y, vx, vy])

            # سیستم خرید از ربات با کلیدهای ۱ و ۲ و ۳
            if game_state == "play" and hero["rect"].colliderect(robot_rect.inflate(30, 30)):
                if event.key == pygame.K_1 and score >= 200:
                    score -= 200
                    hero["hp"] = 100
                    hero["lives"] = min(5, hero["lives"] + 1)
                    snd_buy.play()
                elif event.key == pygame.K_2 and score >= 300 and not hero["double_shot"]:
                    score -= 300
                    hero["double_shot"] = True
                    snd_buy.play()
                elif event.key == pygame.K_3 and score >= 250 and not hero["speed_boost"]:
                    score -= 250
                    hero["speed_boost"] = True
                    hero["speed"] = 7
                    snd_buy.play()

            # شروع مجدد بازی با کلید R
            if game_state != "play" and event.key in [pygame.K_r, pygame.K_SPACE]:
                hero["hp"] = 100
                hero["lives"] = 4
                hero["rect"].topleft = (95, 95)
                hero["has_key"] = False
                boss["hp"] = 14
                score = 0
                door_open = False
                chest_opened = False
                player_spells.clear()
                boss_bullets.clear()
                for sk in skeletons: sk["alive"], sk["timer"] = True, 0
                for c in coins: c["active"], c["timer"] = True, 0
                game_state = "play"

    if game_state == "play":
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

        if hero["invincible"] > 0: hero["invincible"] -= 1
        if hero["cooldown"] > 0: hero["cooldown"] -= 1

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
            if sk["alive"]:
                sk["rect"].x += sk["speed"]
                if sk["rect"].x < sk["min_x"] or sk["rect"].x > sk["max_x"]:
                    sk["speed"] = -sk["speed"]
                if hero["rect"].colliderect(sk["rect"]) and hero["invincible"] == 0:
                    hurt_hero()
            else:
                sk["timer"] -= 1
                if sk["timer"] <= 0: sk["alive"] = True

        boss["y"] += boss["vy"]
        if boss["y"] < 95 or boss["y"] > 510: boss["vy"] = -boss["vy"]

        boss["angle"] += 0.06
        bx_c, by_c = boss["x"] + 42, boss["y"] + 42
        orbs = [
            (bx_c + math.cos(boss["angle"]) * 70, by_c + math.sin(boss["angle"]) * 70),
            (bx_c + math.cos(boss["angle"] + math.pi) * 70, by_c + math.sin(boss["angle"] + math.pi) * 70)
        ]

        for ox, oy in orbs:
            if hero["rect"].colliderect(pygame.Rect(ox - 14, oy - 14, 28, 28)) and hero["invincible"] == 0:
                hurt_hero()
                break

        dist = math.hypot(hero["rect"].x - boss["x"], hero["rect"].y - boss["y"])
        if dist < 600:
            boss["timer"] += 1
            if boss["timer"] >= 28:
                boss["timer"] = 0
                snd_boss_shoot.play()
                vx = (hero["rect"].centerx - (boss["x"] + 35)) / max(1, dist) * 5.0
                vy = (hero["rect"].centery - (boss["y"] + 35)) / max(1, dist) * 5.0
                boss_bullets.append([boss["x"] + 35, boss["y"] + 35, vx, vy])

        for b in boss_bullets[:]:
            b[0] += b[2]
            b[1] += b[3]
            if hero["rect"].colliderect(pygame.Rect(b[0] - 6, b[1] - 6, 12, 12)) and hero["invincible"] == 0:
                boss_bullets.remove(b)
                hurt_hero()
            elif not (-50 <= b[0] <= WIDTH + 50 and -50 <= b[1] <= HEIGHT + 50):
                boss_bullets.remove(b)

        boss_box = pygame.Rect(boss["x"], boss["y"], 84, 84)
        for sp in player_spells[:]:
            sp[0] += sp[2]
            sp[1] += sp[3]
            s_rect = pygame.Rect(sp[0] - 5, sp[1] - 5, 10, 10)
            hit = False

            for sk in skeletons:
                if sk["alive"] and s_rect.colliderect(sk["rect"]):
                    sk["alive"] = False
                    sk["timer"] = 150
                    score += 100
                    hit = True
                    snd_hit.play()
                    break

            if not hit and s_rect.colliderect(boss_box) and boss["hp"] > 0:
                boss["hp"] -= 1
                score += 50
                hit = True

            if hit or any(s_rect.colliderect(w) for w in active_walls) or not (0 <= sp[0] <= WIDTH and 0 <= sp[1] <= HEIGHT):
                player_spells.remove(sp)

        if hero["lives"] <= 0: game_state = "game_over"
        elif boss["hp"] <= 0: game_state = "win"

    canvas.blit(bg_img, (0, 0))
    canvas.blit(img_robot, robot_rect)
    if not hero["has_key"]: canvas.blit(img_key, key_rect)
    if not chest_opened: canvas.blit(img_chest_close, chest_rect)
    if has_potion: canvas.blit(img_potion, potion_rect)
    for coin in coins:
        if coin["active"]: canvas.blit(img_coin, coin["rect"])

    for sk in skeletons:
        if sk["alive"]:
            img = skeleton_frames[(frame_counter // 8) % len(skeleton_frames)]
            canvas.blit(img, sk["rect"])

    if boss["hp"] > 0:
        canvas.blit(boss_frames[(frame_counter // 10) % len(boss_frames)], (boss["x"], boss["y"]))
        for ox, oy in orbs:
            pygame.draw.circle(canvas, (255, 60, 20), (int(ox), int(oy)), 14)
            pygame.draw.circle(canvas, (255, 200, 40), (int(ox), int(oy)), 9)

    for b in boss_bullets:
        pygame.draw.circle(canvas, (255, 180, 40), (int(b[0]), int(b[1])), 8)
        pygame.draw.circle(canvas, (240, 50, 20), (int(b[0]), int(b[1])), 5)

    for sp in player_spells:
        pygame.draw.circle(canvas, (100, 230, 255), (int(sp[0]), int(sp[1])), 6)

    if hero["invincible"] % 4 < 2:
        img_list = hero_walk if (mx != 0 or my != 0) else hero_idle
        img = img_list[(frame_counter // 7) % 4]
        canvas.blit(pygame.transform.flip(img, True, False) if hero["facing"] == "left" else img, (hero["rect"].x - 13, hero["rect"].y - 14))

    canvas.blit(bold_font.render("HP", True, (255, 255, 255)), (30, 24))
    pygame.draw.rect(canvas, (35, 40, 55), (75, 22, 220, 24), border_radius=6)
    pygame.draw.rect(canvas, (240, 50, 60), (77, 24, int((hero["hp"] / 100) * 216), 20), border_radius=4)
    for i in range(hero["lives"]):
        canvas.blit(img_heart, (75 + (i * 26), 50))
    if hero["has_key"]: canvas.blit(img_key, (215, 48))

    score_box = pygame.Rect(WIDTH // 2 - 120, 18, 240, 36)
    pygame.draw.rect(canvas, (25, 28, 38), score_box, border_radius=8)
    pygame.draw.rect(canvas, (240, 180, 50), score_box, 2, border_radius=8)
    canvas.blit(img_coin, (score_box.x + 10, score_box.y + 5))
    canvas.blit(bold_font.render(f"SCORE: {score}", True, (255, 215, 70)), (score_box.x + 45, score_box.y + 6))

    boss_box_ui = pygame.Rect(WIDTH - 240, 22, 210, 24)
    canvas.blit(bold_font.render("BOSS HP", True, (240, 190, 255)), (WIDTH - 355, 24))
    pygame.draw.rect(canvas, (35, 25, 45), boss_box_ui, border_radius=6)
    if boss["hp"] > 0:
        pygame.draw.rect(canvas, (190, 60, 255), (boss_box_ui.x + 2, boss_box_ui.y + 2, int((boss["hp"] / 14) * 206), 20), border_radius=4)

    # پنل تعاملی خرید از فروشگاه ربات
    if hero["rect"].colliderect(robot_rect.inflate(40, 40)):
        shop_panel = pygame.Surface((360, 100), pygame.SRCALPHA)
        shop_panel.fill((15, 22, 35, 235))
        pygame.draw.rect(shop_panel, (80, 190, 255), (0, 0, 360, 100), 2, border_radius=8)
        canvas.blit(shop_panel, (100, 200))
        canvas.blit(font.render("[1] Heal (200 pts)", True, (255, 120, 120)), (120, 215))
        canvas.blit(font.render("[2] Double Shot (300 pts)", True, (120, 200, 255)), (120, 240))
        canvas.blit(font.render("[3] Speed (250 pts)", True, (120, 255, 140)), (120, 265))

    # پرده‌های پایان پیروزی یا شکست
    if game_state in ["game_over", "win"]:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 10, 15, 200))
        canvas.blit(overlay, (0, 0))
        txt = "GAME OVER" if game_state == "game_over" else "VICTORY!"
        col = (250, 70, 70) if game_state == "game_over" else (80, 245, 120)
        msg = big_font.render(txt, True, col)
        canvas.blit(msg, (WIDTH // 2 - msg.get_width() // 2, HEIGHT // 2 - 30))

    screen.blit(canvas, (0, 0))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()