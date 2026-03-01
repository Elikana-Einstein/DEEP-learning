import pygame
import sys
from game.pong_env import PongEnv
from game.settings import *
from  agent.inference_agent import InferencModel

def play():
    pygame.init()
    screen = pygame.display.set_mode((width,height))
    clock = pygame.time.Clock()

    env = PongEnv()
    state = env.reset()
    done =False
    path = "pong/saved_models/dqn_model.pth"

    ai = InferencModel(5,3,path)
    while True:

        clock.tick(fps)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        #action=0
        if keys[pygame.K_UP]:
            action =-1
        elif keys[pygame.K_DOWN]:
            action=1

        action = ai.act(state)
        state,reward,done = env.step(action)

        if done:
            env.reset()
        
        #drawings
        screen.fill(PURPLE)
        env.paddle.draw(screen)
        env.opponent.draw(screen)
        env.ball.draw(screen)

        pygame.display.flip()


if __name__=="__main__":
    play()