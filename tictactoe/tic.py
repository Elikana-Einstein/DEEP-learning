from ai import ai_move
import random
import pygame

from minimax import best_move, check_board_status
#from reinforcement import ai_move
pygame.init()

WIDTH, HEIGHT = 300, 300
LINE_WIDTH = 1
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")





class Board:
    def __init__(self):
        self.board = [0 for _ in range(9)]
        self.done = False
        self.reward = 0
        self.turn = True
        #self.agent1 =[]
        #self.agent2 =[]
    
    
    def show_board(self):
        for i in range(9):
            x = (i % 3) * (WIDTH / 3) + (WIDTH / 6)
            y = (i // 3) * (HEIGHT / 3) + (HEIGHT / 6)
            if self.board[i] == 1:
                pygame.draw.line(screen, BLACK, (x - 20, y - 20), (x + 20, y + 20), 2)
                pygame.draw.line(screen, BLACK, (x + 20, y - 20), (x - 20, y + 20), 2)
            elif self.board[i] == -1:
                pygame.draw.circle(screen, BLACK, (x, y), 20, 2)
        
        
        for i in range(2):
            pygame.draw.line(screen,WHITE,(i*(WIDTH/3)+(WIDTH/3),0),(i*(WIDTH/3) +(WIDTH/3),HEIGHT),LINE_WIDTH)
            pygame.draw.line(screen,WHITE,(0,i*(HEIGHT/3)+(HEIGHT/3)),(WIDTH,i*(HEIGHT/3)+(HEIGHT/3)),LINE_WIDTH)
    
    def update_game_status(self):
        screen.fill(BLUE)
        self.show_board()
        

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_o and self.turn:
                    #old_state = tuple(self.board)
                    #move = ai_move(self.board)
                    #res = self.place_move(move,-1)
                    #new_state= tuple(self.board)
                    #self.agent1.append([old_state,0])
                    #self.agent1.append([new_state,res[2]])
                    #if res[1]:
                    #    self.agent2[-1][1]=-res[2]
#
                    #self.turn = False
                    pass
                if event.key == pygame.K_x and not self.turn:
                    #old_state = tuple(self.board)
                    #move = ai_move(self.board)
                    #res = self.place_move(move,1)
                    #new_state= tuple(self.board)
                    #self.agent2.append([old_state,0])
                    #self.agent2.append([new_state,res[2]])
                    #if res[1]:
                    #    self.agent1[-1][1]=-res[2]
#
                    #self.turn = True
                    pass
                
        if self.done:
            self.board = [0 for _ in range(9)]
            print(self.agent1,'agent1')
            print(self.agent2,'agent2')
            self.done =False
            #self.agent1 =[]
            #self.agent2 =[]
        pygame.display.flip()
    
    def check_status(self,turn):
        status = check_board_status(self.board,turn)
        if status == 'win':
            self.done = True
            self.reward = 10
        elif status == 'draw':
            self.done=True
            self.reward = 0
            
    
    def place_move(self,move,player):
        if player == -1:
            self.board[move] = -1
            self.check_status(-1)
            return self.done,self.reward
        else:
            self.board[move]=1
            self.check_status(1)
            return self.done,self.reward



