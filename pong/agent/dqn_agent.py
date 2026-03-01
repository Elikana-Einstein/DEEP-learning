import torch
import torch.optim as optim
import numpy as np
from .network import DQN
from .replay_buffer import ReplayBuffer
import random

class DQNagent:
    def __init__(self,state_dim,action_dim):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

        self.model = DQN(state_dim,action_dim).to(self.device)
        self.target_model= DQN(state_dim,action_dim).to(self.device)
        self.target_model.load_state_dict(self.model.state_dict())


        self.optimizer = optim.Adam(self.model.parameters(),lr=1e-3)
        self.replayBuffer = ReplayBuffer()

        self.gamma = 0.99
        self.batch_size=64
        self.epsilon=1.0
        self.epsiilon_decay=0.995
        self.epsilon_min=0.05
        self.update_target_every=1000
        self.step_count=0
    

    def act(self,state):
        if random.random() < self.epsiilon_decay:
            return random.randint(0,2)
        state = torch.FloatTensor(state).unsqueeze(0).to(self.device)
        q_values = self.model(state)
        return torch.argmax(q_values).item()
    
    def train(self):
        if len(self.replayBuffer) < self.batch_size:
            return
        state,action,reward,next_state,done = self.replayBuffer.sample(self.batch_size)

        state = torch.FloatTensor(state).to(self.device)
        action = torch.FloatTensor(action).unsqueeze(1).to(self.device)
        reward = torch.FloatTensor(reward).unsqueeze(1).to(self.device)
        next_state= torch.FloatTensor(next_state).to(self.device)
        done = torch.FloatTensor(done).unsqueeze(1).to(self.device)

        current_q = self.model(state).gather(1,action.long())
        next_q = self.target_model(next_state).max(1)[0].unsqueeze(1)
        target_q = reward +(1-done)*self.gamma*next_q


        loss = torch.nn.functional.mse_loss(current_q,target_q)

        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

        self.step_count+=1
        if self.step_count % self.update_target_every ==0:
            self.target_model.load_state_dict(self.model.state_dict())

        if self.epsilon > self.epsilon_min:
            self.epsilon *=self.epsiilon_decay
