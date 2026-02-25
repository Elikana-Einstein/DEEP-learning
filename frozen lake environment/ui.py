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
        self.hole = False
        holes = [5,7,10,11]
        for i in holes:
            if self.index == i:
                self.hole=True

class Agent:
    def __init__(self):
        self.position = 0
    def move(self,position):
        self.position= position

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


#moves = ['UP', 'DOWN', 'LEFT', 'RIGHT']
moves = [0,1,2,3]

def move_agent(position, move):
    if move == 0 and position >= 4:
        return position - 4
    elif move == 1 and position < 12:
        return position + 4
    elif move == 2 and position % 4 > 0:
        return position - 1
    elif move == 3 and position % 4 < 3:
        return position + 1
    return position

position = 0  # Starting position of the agent

table = MatrixGrid()
agent = Agent()

alpha = 0.1      # learning rate
gamma = 0.99     # discount factor
epsilon = 1.0    # exploration rate
epsilon_decay = 0.995
min_epsilon = 0.01

running = True
holes = [5,7,10,11]

print("Training agent...")
for episode in range(1500):
    state = 0
    done = False
    while not done:
        if random.random() < epsilon:
            action = random.randint(0, 3)
        else:
            action = table.data[state].index(max(table.data[state]))

        next_state = move_agent(state, action)
        
        # Reward Logic
        reward = -0.01 # Small penalty for moving (finds shortest path)
        if next_state in holes:
            reward = -1
            done = True
        elif next_state == 15:
            reward = 1
            done = True
        
        # Bellman Equation Update
        old_q = table.data[state][action]
        next_max = max(table.data[next_state])
        
        if done:
            table.data[state][action] = old_q + alpha * (reward - old_q)
        else:
            table.data[state][action] = old_q + alpha * (reward + gamma * next_max - old_q)
        
        state = next_state
    
    epsilon = max(min_epsilon, epsilon * epsilon_decay)

print('end of training')

while running:
    old_state = agent.position

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                action = table.data[position].index(max(table.data[position]))
                position = move_agent(position, action)

                # Take action
                agent.move(position)


    
    screen.fill(WHITE)
    draw_grid()
    draw_lines()
    agent.draw_agent()
    pygame.display.flip()

    

