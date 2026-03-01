from game.pong_env import PongEnv
from agent.dqn_agent import DQNagent
import torch
import os
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(base_dir,"saved_models/dqn_model.pth")
os.makedirs(os.path.dirname(model_path),exist_ok=True)

def train_(episodes=2000):
    env=PongEnv()
    agent= DQNagent(state_dim=5,action_dim=3)


    for ep in range(episodes):
        state = env.reset()
        done = False
        total_reward = 0

        while not done:
            action = agent.act(state)
            mapped_action = action-1
            
            next_state,reward,done = env.step(mapped_action)
            agent.replayBuffer.push(state=state,action=action,reward=reward,next_state=next_state,done=done)
            agent.train()

            state  = next_state
            total_reward +=reward
        print(ep)
        if ep%100==0:
            torch.save(agent.model.state_dict(),model_path)


if __name__=="__main__":
    train_()