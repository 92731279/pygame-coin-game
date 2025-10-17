import pygame
import random
pygame.init()

# ---------------- Fenêtre ----------------
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Attrape les pièces !")

# ---------------- Couleurs ----------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
YELLOW = (255, 255, 0)

# ---------------- Fonts ----------------
font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 36)

# ---------------- Clock ----------------
clock = pygame.time.Clock()
FPS = 60

# ---------------- Classes ----------------
class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.speed = 5

    def handle_keys(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]: self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]: self.rect.x += self.speed
        if keys[pygame.K_UP]: self.rect.y -= self.speed
        if keys[pygame.K_DOWN]: self.rect.y += self.speed

    def draw(self, win):
        pygame.draw.rect(win, GREEN, self.rect)

class Enemy:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.base_speed = 3
        self.speedx = random.choice([-self.base_speed, self.base_speed])
        self.speedy = random.choice([-self.base_speed, self.base_speed])

    def move(self):
        self.rect.x += self.speedx
        self.rect.y += self.speedy
        if self.rect.left <= 0 or self.rect.right >= WIDTH: self.speedx *= -1
        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT: self.speedy *= -1

    def increase_speed(self, factor=1.05):
        self.speedx *= factor
        self.speedy *= factor

    def draw(self, win):
        pygame.draw.rect(win, RED, self.rect)

class Coin:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 20, 20)
        self.color_toggle = True

    def draw(self, win):
        color = YELLOW if self.color_toggle else (200, 200, 0)
        pygame.draw.rect(win, color, self.rect)
        self.color_toggle = not self.color_toggle

# ---------------- Fonctions UI ----------------
def draw_text_center(text, font, color, y):
    rendered = font.render(text, True, color)
    rect = rendered.get_rect(center=(WIDTH//2, y))
    win.blit(rendered, rect)

def draw_button(text, x, y, w, h, color, hover_color):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x + w > mouse[0] > x and y + h > mouse[1] > y:
        pygame.draw.rect(win, hover_color, (x, y, w, h))
    else:
        pygame.draw.rect(win, color, (x, y, w, h))
    text_render = font.render(text, True, WHITE)
    win.blit(text_render, (x + w//2 - text_render.get_width()//2, y + h//2 - text_render.get_height()//2))

# ---------------- Menus ----------------
def start_menu():
    run = True
    while run:
        win.fill(BLACK)
        draw_text_center("Attrape les pièces !", font, WHITE, 150)
        draw_button("Start Game", 300, 250, 200, 60, GREEN, (0, 255, 0))
        draw_button("Quitter", 300, 350, 200, 60, RED, (255, 0, 0))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                # Start Game
                if 300 <= mx <= 500 and 250 <= my <= 310:
                    run = False
                # Quitter
                if 300 <= mx <= 500 and 350 <= my <= 410:
                    pygame.quit()
                    exit()

def game_over_screen(score):
    run = True
    choice = None
    while run:
        win.fill(BLACK)
        draw_text_center("GAME OVER", font, RED, 150)
        draw_text_center(f"Score final: {score}", small_font, WHITE, 250)
        draw_button("Rejouer", 250, 350, 120, 50, GREEN, (0, 255, 0))
        draw_button("Quitter", 430, 350, 120, 50, RED, (255, 0, 0))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                # Rejouer
                if 250 <= mx <= 370 and 350 <= my <= 400:
                    choice = "rejouer"
                    run = False
                # Quitter
                if 430 <= mx <= 550 and 350 <= my <= 400:
                    choice = "quitter"
                    run = False
    return choice

# ---------------- Boucle du jeu ----------------
def game_loop():
    player = Player(WIDTH//2, HEIGHT//2)
    enemies = []
    for _ in range(3):
        while True:
            x = random.randint(0, WIDTH-30)
            y = random.randint(0, HEIGHT-30)
            e = Enemy(x, y)
            if not e.rect.colliderect(player.rect):
                enemies.append(e)
                break

    coins = []
    for _ in range(5):
        x = random.randint(0, WIDTH-20)
        y = random.randint(0, HEIGHT-20)
        coins.append(Coin(x, y))

    score = 0
    run = True
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        player.handle_keys()
        for enemy in enemies:
            enemy.move()

        # Collision joueur <-> pièces
        for coin in coins[:]:
            if player.rect.colliderect(coin.rect):
                coins.remove(coin)
                coins.append(Coin(random.randint(0, WIDTH-20), random.randint(0, HEIGHT-20)))
                score += 1
                for enemy in enemies:
                    enemy.increase_speed(1.05)

        # Collision joueur <-> ennemis
        for enemy in enemies:
            if player.rect.colliderect(enemy.rect):
                run = False

        # Rendu
        win.fill(BLACK)
        player.draw(win)
        for coin in coins:
            coin.draw(win)
        for enemy in enemies:
            enemy.draw(win)
        score_text = small_font.render(f"Score: {score}", True, WHITE)
        win.blit(score_text, (10, 10))

        pygame.display.update()

    return score

# ---------------- Programme principal ----------------
while True:
    start_menu()
    final_score = game_loop()
    action = game_over_screen(final_score)
    if action == "rejouer":
        continue
    else:
        break
