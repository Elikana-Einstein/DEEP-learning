import torch
import torch.nn as nn
import torch.optim as optim

# Inputs
X = torch.tensor([
    [0.0, 0.0],
    [0.0, 1.0],
    [1.0, 0.0],
    [1.0, 1.0]
])

# Labels
y = torch.tensor([[0.0], [1.0], [1.0], [0.0]])  # XOR outputs

class XORNet(nn.Module):
    def __init__(self):
        super(XORNet, self).__init__()
        self.hidden = nn.Linear(2, 2)  # hidden layer with 2 neurons
        self.output = nn.Linear(2, 1)   # output layer with 1 neuron
        self.sigmoid =nn.Sigmoid()
    
    def forward(self, x):
        x = self.sigmoid(self.hidden(x))  # apply sigmoid activation to hidden layer
        x = self.sigmoid(self.output(x))  # output layer (no activation, will apply sigmoid in loss)
        return x
    

model = XORNet()
criterion = nn.BCELoss()  # binary cross-entropy loss with logit  s
optimizer = optim.Adam(model.parameters(), lr=0.1)

for epoch in range(50000):
    optimizer.zero_grad()  # zero the parameter gradients
    outputs = model(X)  # get the model's predictions
    loss = criterion(outputs, y)  # calculate the loss
    loss.backward()  # backpropagate the loss or compute the gradients
    optimizer.step()  # update the weights
with torch.no_grad():
    predicted = model(X).round()  # get the predicted labels (0 or 1)
    accuracy = (predicted == y).float().mean()  # calculate accuracy
    print(f'Accuracy: {accuracy.item() * 100:.2f}%')