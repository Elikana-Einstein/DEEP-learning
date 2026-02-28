import pygame
import random
from agent import model_action
from Env import Snake_




clock = pygame.time.Clock()


# ================= MAIN LOOP =================

env = Snake_()
state = env.reset()

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    action = model_action(state)

    new_state, reward, done = env.step(action)

    state = new_state

    env.render()
    clock.tick(10)

    if done:
        print("Game Over | Score:", env.score)
        state = env.reset()

pygame.quit()