
import torch
import torch.nn as nn
import torch.optim as optim
LR = 0.001

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

class TicNet(nn.Module):
    def __init__(self):
        super(TicNet,self).__init__()
        self.input_layer = nn.Linear(9,64)
        self.hidden_layer_one = nn.Linear(64,64)
        self.hidden_layer_two = nn.Linear(64,64)
        self.output_layer = nn.Linear(64,1)
        self.relu = nn.ReLU()
    
    def forward(self,inputs):
        x = self.relu(self.input_layer(inputs))
        x = self.relu(self.hidden_layer_one(x))
        x = self.relu(self.hidden_layer_two(x))
        outputs = self.output_layer(x)
        return outputs

model = TicNet().to(device)
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(),lr=LR)
model.eval()


def train_ai(data):
    inputs,targets = zip(*data)
    x = torch.tensor(inputs,dtype=torch.float32).to(device)
    y = torch.tensor(targets,dtype=torch.float32).to(device).view(-1,1)

    for  _ in range(100):
        optimizer.zero_grad()
        outputs = model(x)
        loss = criterion(outputs,y)
        loss.backward()
        optimizer.step()
        epoch_loss = loss.item()
    print(f'Training Loss: {epoch_loss:.6f}')
    model.eval()




def ai_move(board):
    best_move = 0
    best_score = float('-inf')
    for spot in range(len(board)):
        if board[spot] == 0:
            board[spot] = 1
            inputs = torch.tensor(board,dtype=torch.float32).to(device).unsqueeze(0)
            board[spot]=0
            with torch.no_grad():
                logit = model(inputs).squeeze(0)
            if logit > best_score:
                best_score = logit
                best_move = spot
    return best_move




