WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
import random
WIDTH, HEIGHT = 600, 500
import pygame


pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake RL")





BLOCK = 20
class Snake_:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = random.randrange(100, 400, BLOCK)
        self.y = random.randrange(100, 400, BLOCK)

        self.body = [(self.x + BLOCK * i, self.y) for i in range(1, 4)]

        self.direction = 1  # 0=LEFT,1=RIGHT,2=UP,3=DOWN
        self.change_x = BLOCK
        self.change_y = 0

        self.spawn_food()

        self.score = 0
        self.done = False
        self.reward = 0

        return self.get_state()

    def spawn_food(self):
        while True:
            self.food_x = random.randrange(0, WIDTH, BLOCK)
            self.food_y = random.randrange(0, HEIGHT, BLOCK)
            if (self.food_x, self.food_y) not in self.body and \
               (self.food_x, self.food_y) != (self.x, self.y):
                break

    def step(self, action):
        # 0=LEFT,1=RIGHT,2=UP,3=DOWN

        if action == 0:
            self.change_x = -BLOCK
            self.change_y = 0
        elif action == 1:
            self.change_x = BLOCK
            self.change_y = 0
        elif action == 2:
            self.change_x = 0
            self.change_y = -BLOCK
        elif action == 3:
            self.change_x = 0
            self.change_y = BLOCK

        next_x = self.x + self.change_x
        next_y = self.y + self.change_y

        self.reward = -0.1  # small step penalty

        # Wall collision
        if next_x < 0 or next_x >= WIDTH or next_y < 0 or next_y >= HEIGHT:
            self.done = True
            self.reward = -10
            return self.get_state(), self.reward, self.done

        # Body collision
        if (next_x, next_y) in self.body:
            self.done = True
            self.reward = -10
            return self.get_state(), self.reward, self.done

        # Move body
        self.body.insert(0, (self.x, self.y))
        self.x = next_x
        self.y = next_y

        # Food check
        if self.x == self.food_x and self.y == self.food_y:
            self.reward = 10
            self.score += 1
            self.spawn_food()
        else:
            self.body.pop()

        return self.get_state(), self.reward, self.done

    def get_state(self):
        # Danger straight, left, right
        danger_straight = self.is_danger(self.change_x, self.change_y)

        danger_left = self.is_danger(-self.change_y, self.change_x)
        danger_right = self.is_danger(self.change_y, -self.change_x)

        # Food direction
        food_left = self.food_x < self.x
        food_right = self.food_x > self.x
        food_up = self.food_y < self.y
        food_down = self.food_y > self.y

        return [
            int(danger_straight),
            int(danger_left),
            int(danger_right),
            int(food_left),
            int(food_right),
            int(food_up),
            int(food_down),
        ]

    def is_danger(self, dx, dy):
        next_x = self.x + dx
        next_y = self.y + dy

        if next_x < 0 or next_x >= WIDTH or next_y < 0 or next_y >= HEIGHT:
            return True

        if (next_x, next_y) in self.body:
            return True

        return False

    def render(self):
        screen.fill(BLACK)

        # Draw food
        pygame.draw.rect(screen, RED, (self.food_x, self.food_y, BLOCK, BLOCK))

        # Draw body
        for segment in self.body:
            pygame.draw.rect(screen, BLUE, (*segment, BLOCK, BLOCK))

        # Draw head
        pygame.draw.rect(screen, WHITE, (self.x, self.y, BLOCK, BLOCK))

        pygame.display.flip()

