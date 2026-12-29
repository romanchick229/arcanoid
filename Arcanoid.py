import pygame
import sys
import os

pygame.init()
pygame.mixer.init()
pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

def sound(filename):
    sound1 = pygame.mixer.Sound(resource_path(filename))
    return sound1

def load_image(filename, size=None):
    image = pygame.image.load(resource_path(filename))
    if size:
        image = pygame.transform.scale(image, size)
    return image

class files:
    enemyi = load_image('Assets/enemy.png', (75, 70))
    sky = load_image('Assets/sky.png', (670, 800))
    ballm = sound('Assets/ball.wav')
    ene = sound('Assets/killmonstr.wav')
    win2 = sound('Assets/win.wav')
    lose2 = sound('Assets/lose.wav')
    cl = sound('Assets/clap.wav')

GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PADDLE_COLOR = (255, 255, 0)
BLUE = (0, 191, 255)

WIDTH, HEIGHT = 670, 800
wn = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

platform = pygame.Rect(300, 700, 90, 20)
platform_speed = 13

ball = pygame.Rect(300, 600, 30, 30)
ball_speed = [7, -7]

class Enemy():
    def __init__(self, x, y, width, height, filename=files.enemyi):
        self.rect = pygame.Rect(x, y, width, height)
        self.image = filename
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    def draw(self):
        wn.blit(self.image, (self.rect.x, self.rect.y))

enemys = []
for i in range(6):
    for j in range(10):
        enemy = Enemy(j * 65 + 5, i * 55 + 5, 60, 60)
        enemys.append(enemy)
font = pygame.font.SysFont("Arial", 48)
running = True
won = False
while running:
    wn.blit(files.sky, (0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and platform.left > 10:
        platform.move_ip(-platform_speed, 0)
    if keys[pygame.K_d] and platform.right < WIDTH-5:
        platform.move_ip(platform_speed, 0)

    ball.x += ball_speed[0]
    ball.y += ball_speed[1]

    if ball.left <= 0 or ball.right >= WIDTH:
        ball_speed[0] *= -1
        files.ballm.play()
    if ball.top <= 0:
        ball_speed[1] *= -1
        files.ballm.play()

    if ball.colliderect(platform):
        if ball.y < platform.y-9:
            ball_speed[1] *= -1
            files.ballm.play()

    for enemy in enemys[:]:
        if ball.colliderect(enemy):
            ball_speed[1] *= -1
            enemys.remove(enemy)
            files.ene.play()
            break

    if not enemys:
        won = True
        running = False

    if ball.bottom >= HEIGHT:
        running = False

    pygame.draw.rect(wn, BLACK, platform, border_radius=6)
    platform1 = pygame.Rect(platform.x + 6, platform.y + 6, platform.width - 12, platform.height - 12)
    pygame.draw.rect(wn, PADDLE_COLOR, platform1, border_radius=6)
    pygame.draw.ellipse(wn, BLACK, ball)

    for enemy in enemys:
        enemy.draw()

    pygame.display.flip()
    clock.tick(60)
if won:
    text = font.render("ПЕРЕМОГА!", True, WHITE)
    wn.fill(GREEN)
    wn.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2))
    pygame.display.flip()
    pygame.time.wait(200)
    files.win2.play()
    files.cl.play()
    pygame.time.delay(4000)
else:
    text = font.render("ПОРАЗКА!", True, WHITE)
    wn.fill(RED)
    wn.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2))
    pygame.display.flip()
    pygame.time.wait(200)
    files.lose2.play()
    pygame.time.delay(2500)

pygame.quit()