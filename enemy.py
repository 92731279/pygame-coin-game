import pygame
import random

class Enemy:
    def __init__(self, x, y):
        self.width = 30
        self.height = 30
        self.color = (255, 0, 0)
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.speedx = random.choice([-3, 3])
        self.speedy = random.choice([-3, 3])

    def move(self, width, height):
        self.rect.x += self.speedx
        self.rect.y += self.speedy

        # rebondir sur les bords
        if self.rect.left <= 0 or self.rect.right >= width:
            self.speedx *= -1
        if self.rect.top <= 0 or self.rect.bottom >= height:
            self.speedy *= -1

    def draw(self, win):
        pygame.draw.rect(win, self.color, self.rect)
