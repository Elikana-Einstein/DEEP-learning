import pygame
pygame.init()
import random

width,height = 600,600
red =(255,0,0)
blue=()
green=(0,255,0)
black=(0,0,0)
white=(255,255,255)
block =40

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption('recursive backtracking')

class Cell:
    def __init__(self,x,y):
        self.wall = [1,1,1,1] #left,right,top,bottom
        self.x=x
        self.y=y
        self.visited =0
    def draw(self):
        #left
        if self.wall[0]:
            pygame.draw.line(screen,white,(self.x,self.y),(self.x,self.y+block))
        #right
        if self.wall[1]:
            pygame.draw.line(screen,white,(self.x+block,self.y),(self.x+block,self.y+block))
        #top
        if self.wall[2]:
            pygame.draw.line(screen,white,(self.x,self.y),(self.x+block,self.y))
        #bottom
        if self.wall[3]:
            pygame.draw.line(screen,white,(self.x,self.y+block),(self.x+block,self.y+block))
        
    
    def start_end(self):
        if self.x ==40 and self.y == 40 :
            pygame.draw.rect(screen,red,(self.x,self.y,block,block))
            self.wall[0]=0
        if self.x == 520 and self.y == 520:
            pygame.draw.rect(screen,green,(self.x,self.y,block,block))
            self.wall[1]=0

class Cat:
    def __init__(self):
        self.x = 40
        self.y=40
    def draw(self):
        pygame.draw.circle(screen,green,(self.x+20,self.y+20),10)
    def move(self):
        pass

       
        

cells =[[Cell(i*40,j*40) for i in range(1,14)] for j in range(1,14)]
cat=Cat()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    screen.fill(black)
    #draw the cells
    for i in range(13):
        for j in range(13):
            cells[i][j].draw()
            cells[i][j].start_end()
    cat.draw()
    cat.move()

    pygame.display.flip()
    pygame.time.Clock().tick(5)