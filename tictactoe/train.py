GAMMA = 0.9
EPSILON = 1.0
EPSILON_MIN = 0.01
EPSILON_DECAY = 0.995
BATCH_SIZE = 64
MEMORY_SIZE = 100
TARGET_UPDATE = 20

epoch = 1000
import random
from tic import Board
brd = Board()
from ai import ai_move,train_ai

bucket =[]

for _ in range(epoch):
    done_ = False
    brd.done =False
    agent1 =[]
    agent2=[]
    brd.board =[0 for _ in range(9)]
    brd.reward=0
    while not done_:
        agent = -1
        if agent == -1:
            old_state = tuple(brd.board)

            if random.random() > EPSILON:
                move = ai_move(brd.board)
            else:
                move = random.choice([i for i,spot in enumerate(brd.board) if spot == 0])
            res = brd.place_move(move,-1)
            new_state= tuple(brd.board)
            agent1.append([old_state,0])
            agent1.append([new_state,res[1]])
            if res[0]:
                agent2[-1][1]=-res[1]
                agent =-1
                done_ = True
            else:
                agent =1
        if agent == 1:
            rev = [-1 *brd.board[i] for i in range(9)]
            old_state = tuple(brd.board)
            
            if random.random() < EPSILON:
                move = ai_move(rev)
            else:
                move = random.choice([i for i,spot in enumerate(brd.board) if spot == 0])
            res = brd.place_move(move,1)
            rev = [-1 *brd.board[i] for i in range(9)]

            new_state= tuple(rev)
            agent2.append([old_state,0])
            agent2.append([new_state,res[1]])
            if res[0]:
                agent1[-1][1]=-res[1]
                agent =-1
                done_ = True
            else:
                agent =-1
    
    a1_reward = agent1[-1][1]
    
    for epic in reversed(agent1):
        epic[1]=a1_reward
        a1_reward *=0.9
        bucket.append(epic)
    
    a2_reward = agent2[-1][1]
    
    for epic in reversed(agent2):
        epic[1]=a2_reward
        a2_reward *=0.9
        bucket.append(epic)


    if len(bucket)> MEMORY_SIZE:
            batch = random.sample(bucket,MEMORY_SIZE)
            train_ai(batch)
    
    if EPSILON > EPSILON_MIN:
        EPSILON *= 0.9
    else:
        EPSILON=1.0
        



