import torch
import torch.nn as nn
import torch.optim as optim
import random

class TicTacToe:
    def __init__(self):
        self.board = [0 for _ in range(9)]
        self.currentPlayer = 1

    def available_moves(self):
        return [i for i in range(9) if self.board[i]== 0]
    
    def check_winner(self):
        wins = [
            [0,1,2],[3,4,5],[6,7,3],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
            ]
        for w in wins:
            total = sum(self.board[i] for i in w)
            if total == 3:
                return 1
            if total == -3:
                return -1
            if 0 not in self.board:
                return 0
        return None




class TictacNet(nn.Module):
    def __init__(self):
        super(TictacNet,self).__init__()
        self.layer1 = nn.Linear(9,64)
        self.layer2 = nn.Linear(64,64)
        self.output = nn.Linear(64,9)
        self.relu = nn.ReLU()
    
    def feed_forward(self,brd):
        output_ = self.relu(self.layer1(brd))
        output_ = self.relu(self.layer2(output_))
        return self.output(output_)


model = TictacNet()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(),lr=0.001)





