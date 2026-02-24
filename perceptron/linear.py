import pygame
import random
pygame.init()
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
PURPLE = (128, 0, 128)
WIDTH, HEIGHT = 600, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Perceptron")

def map(value):
    return int((value + 1) * WIDTH / 2)

class Point:
    def __init__(self):
        self.x = random.uniform(-1,1)
        self.y = random.uniform(-1, 1)
        self.label  = None


point = [Point() for _ in range(100)]


for p in point:
    y = -1 * map(p.x) + 600
    p.label = 1 if map(p.y) > y else -1

class Perceptron:
    def __init__(self):
        self.weight_x = random.uniform(-1, 1)
        self.weight_y = random.uniform(-1, 1)
        self.bias = random.uniform(-1, 1)

    def feed_forward(self, x, y):
        sum = self.weight_x * x + self.weight_y * y + self.bias
        return 1 if sum > 0 else -1






p= Perceptron()

#draw the points
def draw_points():
    for p in point:
        color = GREEN if p.label == 1 else RED
        pygame.draw.circle(screen, color, (map(p.x), map(p.y)), 5)


#draw the original line
def draw_line():
    #y=-x +600
    x1 = 0
    y1 = -1 *x1 + 600
    y2 =0
    x2 = 600
    pygame.draw.line(screen, BLACK, (x1,y1), (x2,y2), 2)

#draw the predicted line
def draw_predicted_line(perceptron):
    wx = perceptron.weight_x
    wy = perceptron.weight_y
    b = perceptron.bias

    if wy == 0:
        return  # avoid division by zero

    x1 = -1
    y1 = (-wx * x1 - b) / wy

    x2 = 1
    y2 = (-wx * x2 - b) / wy

    pygame.draw.line(
        screen,
        PURPLE,
        (map(x1), map(y1)),
        (map(x2), map(y2)),
        2
    )

def train(perceptron):
    for p in point:
        x = p.x
        y = p.y
        label = p.label
        guess = perceptron.feed_forward(x, y)
        error = label - guess

        #update weights and bias
        perceptron.weight_x += error * x *1e-2
        perceptron.weight_y += error * y *1e-2
        perceptron.bias += error * 1e-2


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        train(p)

    

    screen.fill(WHITE)
    draw_line()
    #draw_predicted_points()
    draw_predicted_line(p)
    draw_points()
    pygame.display.flip()