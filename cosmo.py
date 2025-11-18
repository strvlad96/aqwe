#pip install pyinstaller
#pyinstaller --onefile <название файла>
import pygame
import sys
import random
width = 800
heigth = 600
window = pygame.display.set_mode((width, heigth))
pygame.display.set_caption('Cosmo-Shooter')
background = pygame.transform.scale(pygame.image.load('cosmos.jfif'), (width, heigth))

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, sprite_image, width, height, x, y, speed_x, speed_y):
        pygame.sprite.Sprite.__init__(self)
        self.width = width
        self.height = height
        self.image = pygame.transform.scale(pygame.image.load(sprite_image), (self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed_x = speed_x
        self.speed_y = speed_y

    def draw_image(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, sprite_image, width, height, x, y, speed_x, speed_y, hp):
        super().__init__(sprite_image, width, height, x, y, speed_x, speed_y)
        self.hp = hp

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.x > 5:
            self.rect.x -= self.speed_x
        if keys[pygame.K_d] and self.rect.x < width - 80:
            self.rect.x += self.speed_x
        
    def fire(self):
        bullet = Bullet('bomb.png', 20, 20, self.rect.centerx, self.rect.top, 0, 5)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed_y
        if self.rect.y > 600:
            self.rect.y = -40
            self.rect.x = random.randint(0, 700)

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed_y
        self.rect.x += self.speed_x
        if self.rect.y > 600 or self.rect.x < 0:
            self.rect.y = random.randint(-40, 40)
            self.rect.x = random.randint(700, 800)

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed_y
        if self.rect.y < 0:
            self.kill()

score = 0

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('music.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.7)
fire_sound = pygame.mixer.Sound('fire.ogg')
boom_sound = pygame.mixer.Sound('boom.ogg')


RED = (255, 0, 0)
WHITE = (255, 255, 255)

font_win = pygame.font.SysFont('Georgia', 32)
enemy_win = font_win.render('Enemy WIN', True, RED)
font_hp = pygame.font.SysFont('Arial', 32)
font_enemy = pygame.font.SysFont('Arial', 32)

player = Player('space.png', 100, 100, 100, 500, 5, 0, 3)
font_hp_ren = font_hp.render(f'Оставшиеся жизни: {player.hp}', True, WHITE)
font_enemy_ren = font_enemy.render(f'Убитые враги: {score}', True, WHITE)

enemies = pygame.sprite.Group()
for i in range(5):  
    enemy = Enemy('ufo.png', 70, 70, random.randint(0, 700), -40, 0, random.randint(2, 4))
    enemies.add(enemy)

bullets = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
for i in range(2):
    asteroid = Asteroid('asteroid.png', 70, 70, random.randint(500,800), random.randint(-40, 40), -5, 5)
    asteroids.add(asteroid)
health_point = GameSprite('heart.png', 30, 30, random.randint(200, 600), random.randint(100, 400), 0, 0)


clock = pygame.time.Clock()

game = True
finish = False

while game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
        elif event.type == pygame.KEYDOWN:
            # if event.key == pygame.K_w:
            #     player.speed_y = -5
            # elif event.key == pygame.K_s:
            #     player.speed_y = 5
            # if event.key == pygame.K_a:
            #     player.speed_x = -5
            # elif event.key == pygame.K_d:
            #     player.speed_x = 5
            if event.key == pygame.K_SPACE:
                player.fire()
                fire_sound.play()
        # elif event.type == pygame.KEYUP:
            # if event.key == pygame.K_w:
            #     player.speed_y = 0
            # elif event.key == pygame.K_s:
            #     player.speed_y = 0
            # if event.key == pygame.K_a:
            #     player.speed_x = 0
            # elif event.key == pygame.K_d:
            #     player.speed_x = 0

    if not finish:
        font_hp_ren = font_hp.render(f'Оставшиеся жизни: {player.hp}', True, WHITE)
        font_enemy_ren = font_enemy.render(f'Убитые враги: {score}', True, WHITE)
        window.blit(background, (0, 0))
        window.blit(font_hp_ren, (10, 50))
        window.blit(font_enemy_ren,(10, 80))
        health_point.draw_image()
        player.draw_image()
        player.update()
        enemies.draw(window)
        enemies.update()
        asteroids.draw(window)
        asteroids.update()
        bullets.draw(window)
        bullets.update()


        if pygame.sprite.spritecollide(player, enemies, True):
            if player.hp > 1:
                player.hp -= 1
                enemy = Enemy('ufo.png', 70, 70, random.randint(0, 700), -40, 0, random.randint(2, 4))
                enemies.add(enemy)
                boom_sound.play()
            else:
                finish = True
                boom_sound.play()
                window.blit(enemy_win, (300, 300))
                pygame.mixer.music.stop()
        
        if pygame.sprite.groupcollide(enemies, bullets, True, True):
            score += 1
            enemy = Enemy('ufo.png', 70, 70, random.randint(0, 700), -40, 0, random.randint(2, 4))
            enemies.add(enemy)

        if pygame.sprite.spritecollide(health_point, bullets, True):
            player.hp += 1
            health_point.rect.x = random.randint(200, 600)
            health_point.rect.y = random.randint(100, 400)
        
        if pygame.sprite.spritecollide(player, asteroids, True):
            if player.hp > 3:
                player.hp -= 3
                asteroid = Asteroid('asteroid.png', 70, 70, random.randint(500,800), random.randint(-40, 40), -5, 5)
                asteroids.add(asteroid)
                boom_sound.play()
            else:
                finish = True
                boom_sound.play()
                window.blit(enemy_win, (300, 300))
                pygame.mixer.music.stop()




    pygame.display.update()
    clock.tick(60)
