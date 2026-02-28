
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
        self.output_layer = nn.Linear(64,9)
        self.relu = nn.ReLU()
    
    def forward(self,inputs):
        x = self.relu(self.input_layer(inputs))
        x = self.relu(self.hidden_layer_one(x))
        x = self.relu(self.hidden_layer_two(x))
        outputs = self.output_layer(x)
        return outputs

model = TicNet().to(device)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(),lr=LR)
model.eval()


def train(data):
    inputs = 0











def ai_move(board):
    inputs = torch.tensor(board,dtype=torch.float32).to(device).unsqueeze(0)
    with torch.no_grad():
        logits = model(inputs).squeeze(0)
    sorted_indx = torch.argsort(logits,descending=True)
    for move in sorted_indx:
        m = move.item()
        if board[m]==0:
            return m




