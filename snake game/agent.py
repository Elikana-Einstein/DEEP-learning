import pygame
import torch
import torch.nn as nn
import torch.optim as optim
import random
import numpy as np
from collections import deque
from Env import Snake_  # Your environment file

# =======================
# Hyperparameters
# =======================
LR = 0.001
GAMMA = 0.9
EPSILON = 1.0
EPSILON_MIN = 0.01
EPSILON_DECAY = 0.995
BATCH_SIZE = 64
MEMORY_SIZE = 100_000
TARGET_UPDATE = 20

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# =======================
# Neural Network
# =======================
class DQN(nn.Module):
    def __init__(self):
        super(DQN, self).__init__()
        self.net = nn.Sequential(
            nn.Linear(7, 128),
            nn.ReLU(),
            nn.Linear(128, 128),
            nn.ReLU(),
            nn.Linear(128, 4)
        )

    def forward(self, x):
        return self.net(x)


# =======================
# Replay Memory
# =======================
class ReplayMemory:
    def __init__(self):
        self.memory = deque(maxlen=MEMORY_SIZE)

    def store(self, state, action, reward, next_state, done):
        self.memory.append((state, action, reward, next_state, done))

    def sample(self):
        batch = random.sample(self.memory, BATCH_SIZE)
        states, actions, rewards, next_states, dones = zip(*batch)

        return (
            torch.tensor(states, dtype=torch.float32).to(DEVICE),
            torch.tensor(actions).to(DEVICE),
            torch.tensor(rewards, dtype=torch.float32).to(DEVICE),
            torch.tensor(next_states, dtype=torch.float32).to(DEVICE),
            torch.tensor(dones, dtype=torch.float32).to(DEVICE)
        )

    def __len__(self):
        return len(self.memory)


# =======================
# Initialize Everything
# =======================
env = Snake_()

policy_net = DQN().to(DEVICE)
target_net = DQN().to(DEVICE)
target_net.load_state_dict(policy_net.state_dict())
target_net.eval()

optimizer = optim.Adam(policy_net.parameters(), lr=LR)
criterion = nn.MSELoss()

memory = ReplayMemory()

epsilon = EPSILON

# =======================
# Training Loop
# =======================
episodes = 5000

for episode in range(episodes):

    state = env.reset()
    total_reward = 0

    while True:

        # --- Epsilon Greedy ---
        if random.random() < epsilon:
            action = random.randint(0, 3)
        else:
            state_tensor = torch.tensor(state, dtype=torch.float32).unsqueeze(0).to(DEVICE)
            q_values = policy_net(state_tensor)
            action = torch.argmax(q_values).item()

        next_state, reward, done = env.step(action)

        memory.store(state, action, reward, next_state, done)

        state = next_state
        total_reward += reward

        # --- Train ---
        if len(memory) > BATCH_SIZE:

            states, actions, rewards, next_states, dones = memory.sample()

            q_values = policy_net(states)
            q_value = q_values.gather(1, actions.unsqueeze(1)).squeeze()

            with torch.no_grad():
                next_q_values = target_net(next_states)
                max_next_q = torch.max(next_q_values, dim=1)[0]
                target = rewards + GAMMA * max_next_q * (1 - dones)

            loss = criterion(q_value, target)

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

        if done:
            break

    # --- Decay epsilon ---
    if epsilon > EPSILON_MIN:
        epsilon *= EPSILON_DECAY

    # --- Update Target Network ---
    if episode % TARGET_UPDATE == 0:
        target_net.load_state_dict(policy_net.state_dict())

    if episode % 1000 ==0:
        print(f"Episode {episode} | Score: {env.score} | Reward: {total_reward:.2f} | Epsilon: {epsilon:.3f}")

print("Training Complete")


def  model_action(state):
    state_tensor = torch.tensor(state, dtype=torch.float32).unsqueeze(0).to(DEVICE)
    q_values = policy_net(state_tensor)
    action = torch.argmax(q_values).item()
    return action


