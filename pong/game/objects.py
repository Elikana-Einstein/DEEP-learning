import pygame
from .settings import *

class Padlle:
    def __init__(self,x,y):
        self.rect = pygame.Rect(x,y,paddle_width,paddle_height)
    
    def move(self,dy):
        self.rect.y +=dy
        self.rect.y=max(0,min(height-paddle_height,self.rect.y))
    
    def draw(self,screen):
        pygame.draw.rect(screen,BLACK,self.rect)

class Ball:
    def __init__(self):
        self.rect = pygame.Rect(width//2,height//2,ball_size,ball_size)
        self.vx = ball_speed_x
        self.vy = ball_speed_y
    
    def update(self):
        self.rect.x +=self.vx
        self.rect.y +=self.vy

        if self.rect.top <= 0 or self.rect.bottom >= height:
            self.vy *=-1
    
    def draw(self,screen):
        pygame.draw.rect(screen,BLACK,self.rect)

    def reset(self):
        self.rect.center = (width//2,height//2)

