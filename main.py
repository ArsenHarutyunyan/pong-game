import pygame, sys, random

pygame.init()
W, H = 700, 500
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()
font = pygame.font.SysFont("couriernew", 48, bold=True)
font_sm = pygame.font.SysFont("couriernew", 22)

BG    = (10, 10, 10)
WHITE = (240, 240, 240)
CYAN  = (80, 220, 255)
RED   = (233, 69, 96)

PAD_W, PAD_H = 12, 80
BALL_R = 9
SPEED  = 5

def reset():
    angle = random.choice([-1, 1])
    return {
        "p1y": H//2 - PAD_H//2,
        "p2y": H//2 - PAD_H//2,
        "bx": float(W//2), "by": float(H//2),
        "vx": SPEED * angle,
        "vy": SPEED * random.choice([-1, 1]),
        "score1": 0, "score2": 0,
        "state": "wait"
    }

g = reset()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if g["state"] == "wait":
                g["state"] = "play"
            elif g["state"] == "score":
                g["state"] = "play"
                g["bx"] = float(W//2)
                g["by"] = float(H//2)
                angle = random.choice([-1, 1])
                g["vx"] = SPEED * angle
                g["vy"] = SPEED * random.choice([-1, 1])

    keys = pygame.key.get_pressed()

    if g["state"] == "play":
        if keys[pygame.K_w]: g["p1y"] = max(0, g["p1y"] - 6)
        if keys[pygame.K_s]: g["p1y"] = min(H - PAD_H, g["p1y"] + 6)

        # AI for player 2
        if g["p2y"] + PAD_H//2 < g["by"] - 4:
            g["p2y"] = min(H - PAD_H, g["p2y"] + 5)
        elif g["p2y"] + PAD_H//2 > g["by"] + 4:
            g["p2y"] = max(0, g["p2y"] - 5)

        g["bx"] += g["vx"]
        g["by"] += g["vy"]

        if g["by"] - BALL_R < 0 or g["by"] + BALL_R > H:
            g["vy"] *= -1

        p1 = pygame.Rect(20, g["p1y"], PAD_W, PAD_H)
        p2 = pygame.Rect(W - 20 - PAD_W, g["p2y"], PAD_W, PAD_H)
        ball = pygame.Rect(g["bx"]-BALL_R, g["by"]-BALL_R, BALL_R*2, BALL_R*2)

        if ball.colliderect(p1) and g["vx"] < 0:
            g["vx"] = abs(g["vx"]) * 1.05
            offset = (g["by"] - (g["p1y"] + PAD_H//2)) / (PAD_H//2)
            g["vy"] = SPEED * offset * 1.5
        if ball.colliderect(p2) and g["vx"] > 0:
            g["vx"] = -abs(g["vx"]) * 1.05
            offset = (g["by"] - (g["p2y"] + PAD_H//2)) / (PAD_H//2)
            g["vy"] = SPEED * offset * 1.5

        g["vx"] = max(-12, min(12, g["vx"]))
        g["vy"] = max(-12, min(12, g["vy"]))

        if g["bx"] < 0:
            g["score2"] += 1
            g["state"] = "score"
        if g["bx"] > W:
            g["score1"] += 1
            g["state"] = "score"

    screen.fill(BG)

    for i in range(0, H, 20):
        pygame.draw.rect(screen, (40, 40, 40), (W//2 - 2, i, 4, 12))

    pygame.draw.rect(screen, CYAN, (20, g["p1y"], PAD_W, PAD_H), border_radius=4)
    pygame.draw.rect(screen, RED,  (W - 20 - PAD_W, g["p2y"], PAD_W, PAD_H), border_radius=4)
    pygame.draw.circle(screen, WHITE, (int(g["bx"]), int(g["by"])), BALL_R)

    s1 = font.render(str(g["score1"]), True, CYAN)
    s2 = font.render(str(g["score2"]), True, RED)
    screen.blit(s1, (W//2 - 80, 20))
    screen.blit(s2, (W//2 + 40, 20))

    if g["state"] == "wait":
        t = font_sm.render("PONG  -  W/S to move  -  Press SPACE", True, WHITE)
        screen.blit(t, t.get_rect(center=(W//2, H//2)))
    elif g["state"] == "score":
        t = font_sm.render("Press SPACE to continue", True, WHITE)
        screen.blit(t, t.get_rect(center=(W//2, H - 40)))

    pygame.display.flip()
    clock.tick(60)
