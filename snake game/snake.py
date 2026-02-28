import pygame
pygame.init()
import random 

WIDTH,HEIGHT = 600,500

screen = pygame.display.set_mode((WIDTH,HEIGHT))

pygame.display.set_caption("Snake")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

running = True

motion_={
    "1000":[-20,0],
    "0100":[20,0],
    "0010":[0,-20],
    "0001":[0,20]
}


def draw_food(x,y):
    pygame.draw.rect(screen,WHITE,(x,y,20,20))


class Snake:
    def __init__(self):
        self.x = random.randrange(200,400,20)
        self.y = random.randrange(200,360,20)
        self.body = [(self.x+ 20,self.y),(self.x+40,self.y),(self.x+60,self.y)]
        self.direction= [1,0,0,0] #left,right,top,bottom
        self.collision = False
        self.change_x = -20
        self.change_y = 0
        self.food = None
        self.reward = 0
        self.score = 0
        #danger(straight,right,left) food(left,right,up,down) moving(up,down,right,left)
        self.env =[0,0,0,  0,0,0,0,  0,0,0,1]
    
    def draw_snake(self):
        for dim in self.body:
            pygame.draw.rect(screen,BLUE,(dim[0],dim[1],20,20))
            pygame.draw.rect(screen,BLACK,(dim[0],dim[1],20,20),1)
        pygame.draw.rect(screen,RED,(self.x,self.y,20,20))
    
    def move(self):
        if not self.collision:
            next_p = (self.x,self.y)
            self.x +=self.change_x
            self.y +=self.change_y
        if self.x == -20 or self.y == -20 or self.x == WIDTH or self.y == HEIGHT:
            self.x -=self.change_x
            self.y -=self.change_y
            self.collision = True
            self.reward =-10
        
        if not self.collision:
            for segment in self.body[1:]:
                if segment[0] == self.x and segment[1] == self.y:
                    self.x -=self.change_x
                    self.y -=self.change_y
                    self.collision = True
                    self.reward =-10
        if not self.collision:
            self.food =self.body.pop(-1)
            self.body.insert(0,next_p)
    def eat_food(self,x,y):
        head = self.body[0]
        if head[0] == x and head[1] == y:
            self.score +=1
            self.reward=10
            self.body.append(self.food)
            return True
        else:
            return False
        
    def play_dir(self,move):
        move = "".join(move)
        self.reward =0
        self.change_x,self.change_y  = motion_[move][0],motion_[move][1]

        return self.reward,self.collision,self.score
    
    def update_ev(self):
        #danger(straight,right,left) food(left,right,up,down) moving(up,down,right,left)
        pass

             



snake = Snake()

def restart():
    return Snake()

snake.change_x,y = -20,0
def restart():
    return Snake()

food_x,food_y = random.randrange(0,WIDTH,20),random.randrange(0,HEIGHT,20)

while running:
    for event  in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            pass
            

    screen.fill(BLACK)
    draw_food(food_x,food_y)
    snake.draw_snake()


   
    snake.move()
    if snake.eat_food(food_x,food_y):
        food_x,food_y = random.randrange(0,WIDTH,20),random.randrange(0,HEIGHT,20)


    pygame.display.flip()
    pygame.time.Clock().tick(10)
