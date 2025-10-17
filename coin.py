import pygame

class Coin:
    def __init__(self, x, y):
        self.radius = 10
        self.color = (255, 255, 0)
        self.rect = pygame.Rect(x, y, self.radius*2, self.radius*2)

    def draw(self, win):
        pygame.draw.circle(win, self.color, self.rect.center, self.radius)
