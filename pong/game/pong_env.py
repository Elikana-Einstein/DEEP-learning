import pygame
import numpy as np
from .objects import Ball,Padlle
from .settings import *

class PongEnv:
    def __init__(self):
        self.paddle = Padlle(20,height//2)
        self.opponent = Padlle(width-30,height//2)
        self.ball = Ball()
    
    def reset(self):
        self.ball.reset()
        return self.get_state()
    
    def step(self,action):
        #1-> up -1->down 0-> stay
        self.paddle.move(action*paddle_speed)

        #simple alg ai
        if self.opponent.rect.centery < self.ball.rect.centery:
            self.opponent.move(paddle_speed)
        else:
            self.opponent.move(-paddle_speed)
        
        self.ball.update()

        reward =0
        done = False

        if self.paddle.rect.colliderect(self.ball.rect) or self.opponent.rect.colliderect(self.ball.rect):
            self.ball.vx *=-1
            reward =1
        
        if self.ball.rect.left <=0:
            reward =-1
            done=True
        if self.ball.rect.right >=width:
            done = True
        return self.get_state(),reward,done
    
    def get_state(self):
        return np.array([
            self.paddle.rect.y/width,
            self.ball.rect.y/height,
            self.ball.rect.x/width,
            self.ball.vx/10,
            self.ball.vy/10
        ],dtype=np.float32)