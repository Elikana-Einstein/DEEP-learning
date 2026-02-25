import random
from minimax import best_move,check_board_status

board = [" " for _ in range(9)]

class Episode:
    def __init__(self):
        self.states = []
        self.actions = []
        self.rewards = None

alpha = 0.8        # Learning rate
gamma = 0.95       # Discount factor
epsilon = 0.1      # 10% chance to explore randomly
episodes = 20   # Number of episodes to train

Q ={}



win = False
player = 'x'
for i in range(episodes):
    win = False
    board = [" " for _ in range(9)]
    agent = Episode()
    mini_max = Episode()
    state_str = "".join(board)
    while not win:
        if player == 'x':
            available = [i for i, spot in enumerate(board) if spot == " "]

            if random.random() < epsilon:
                move = random.choice(available)
            else:
                move = available
                best_score = -float('inf')
                for m in available:
                    score = Q.get((state_str,m),0)
                    if score > best_score:
                        best_score = score
                        move =m

            agent.states.append("".join(board))
            board[move] = player
            agent.actions.append(move)
            res = check_board_status(board,player)
            if res == 'win':
                agent.rewards = 1
                mini_max.rewards = -1
                win = True
            if res == 'draw':
                agent.rewards =0.5
                mini_max.rewards =0.5
                win = True
            else:
                player = 'o'
            
        if player == 'o':
            move = best_move(board)
            mini_max.states.append("".join(board))
            board[move] = player
            mini_max.actions.append(move)
            res = check_board_status(board,player)
            if res == 'win':
                mini_max.rewards = 1
                agent.rewards = -1
                win = True
            if res == 'draw':
                mini_max.rewards =0.5
                agent.rewards =0.5
                win = True
            else:
                player = 'x'
    
    import random
from minimax import best_move, check_board_status

# ... (Episode class and hyperparameters remain the same)

Q = {} # Using (state, action) tuples as keys

for i in range(episodes):
    print(i)
    board = [" " for _ in range(9)]
    agent = Episode()
    win = False
    player = 'x' # Agent starts as 'x'
    
    while not win:
        state_str = "".join(board)
        
        if player == 'x':
            available = [idx for idx, spot in enumerate(board) if spot == " "]
            if not available: break

            # Epsilon-Greedy Logic
            if random.random() < epsilon:
                move = random.choice(available)
            else:
                # Find best move from Q table, default to 0 if unknown
                # We check all available moves and pick the one with max Q
                move = available[0]
                max_val = -float('inf')
                for m in available:
                    val = Q.get((state_str, m), 0)
                    if val > max_val:
                        max_val = val
                        move = m

            agent.states.append(state_str)
            agent.actions.append(move)
            
            board[move] = 'x'
            res = check_board_status(board, 'x')
            
            if res in ['win', 'draw']:
                agent.rewards = 1 if res == 'win' else 0.5
                win = True
            else:
                player = 'o' # Switch to Minimax

        else: # Minimax Player ('o')
            move = best_move(board)
            if move is not None:
                board[move] = 'o'
            
            res = check_board_status(board, 'o')
            if res in ['win', 'draw']:
                agent.rewards = -1 if res == 'win' else 0.5
                win = True
            else:
                player = 'x'

       # --- IMPROVED Q-LEARNING UPDATE ---
    for t in reversed(range(len(agent.states))):
        s = agent.states[t]
        a = agent.actions[t]
        key = (s, a)

        if key not in Q: Q[key] = 0

        if t == len(agent.states) - 1:
            # Terminal state update
            target = agent.rewards
        else:
            # Standard Q-Update: Current Reward (0) + Discounted Future
            next_s = agent.states[t+1]
            # Only look at valid moves for the max Q calculation
            possible_moves = [i for i, char in enumerate(next_s) if char == " "]
            if possible_moves:
                max_next_q = max([Q.get((next_s, move), 0) for move in possible_moves])
            else:
                max_next_q = 0

            target = 0 + (gamma * max_next_q) # 0 is the immediate reward for non-terminal

        # Update Q-value
        Q[key] += alpha * (target - Q[key])
print(Q)