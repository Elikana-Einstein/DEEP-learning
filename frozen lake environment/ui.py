import pygame
pygame.init()
import random

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PINK = (255, 192, 203)
PINKISH = (255, 182, 193)
GREEN = (0, 255, 0)
GREENISH = (144, 238, 144)
GR = (128, 128, 128)

WIDTH = 400
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
class FrozenLakeUI:
    def __init__(self, index):
        self.index = index
        self.hole = False if random.random() < 0.7 else True
        if self.index == 15:
            self.hole = False
        if self.index == 0:
            self.hole = False

class Agent:
    def __init__(self):
        self.position = 0
        self.reward = 0
    def move(self,position):
        self.position= position
    def add_reward(self, reward):
        self.reward += reward

    def draw_agent(self):
        row = self.position // 4
        col = self.position % 4
        pygame.draw.circle(screen, BLACK, (col * 100 + 50, row * 100 + 50), 20)

class MatrixGrid:
    def __init__(self):
        self.actions = 4
        self.state = 16
        self.data = [[0 for _ in range(self.actions)] for _ in range(self.state)]
    
    def __str__(self):
        return "\n".join(str(row) for row  in self.data)
        

cells = [FrozenLakeUI(i) for i in range(16)]

def draw_grid():
    for i in range(4):
        for j in range(4):
            cell = cells[i * 4 + j]
            if cell.hole:
                color = PINK
            else:
                if cell.index == 15 or cell.index == 0:
                    color = GREEN
                else:
                    color = GR
            pygame.draw.rect(screen, color, (j * 100, i * 100, 100, 100))
def draw_lines():
    for i in range(1, 4):
        pygame.draw.line(screen, BLACK, (0, i * 100), (WIDTH, i * 100), 1)
        pygame.draw.line(screen, BLACK, (i * 100, 0), (i * 100, HEIGHT), 1)


moves = ['UP', 'DOWN', 'LEFT', 'RIGHT']

def move_agent(position, move):
    if move == 'UP' and position >= 4:
        return position - 4
    elif move == 'DOWN' and position < 12:
        return position + 4
    elif move == 'LEFT' and position % 4 > 0:
        return position - 1
    elif move == 'RIGHT' and position % 4 < 3:
        return position + 1
    return position

position = 0  # Starting position of the agent

table = MatrixGrid()
agent = Agent()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                move = random.choice(moves)
                agent.move(move_agent(agent.position, move))
    
    if cells[agent.position].hole:
        agent.add_reward(-1)  # Negative reward for falling into a hole
        agent.position = 0  # Reset to start if agent falls into a hole
    
    if agent.position == 15:
        agent.add_reward(1)  # Positive reward for reaching the goal
        agent.position = 0  # Reset to start after reaching the goal

    screen.fill(WHITE)
    draw_grid()
    draw_lines()
    agent.draw_agent()
    pygame.display.flip()

    

