class Episode:
    def __init__(self):
        self.states = []
        self.actions = []
        self.rewards = None

alpha = 0.8        # Learning rate
gamma = 0.95       # Discount factor
epsilon = 0.1      # 10% chance to explore randomly
episodes = 2000    # Number of episodes to train