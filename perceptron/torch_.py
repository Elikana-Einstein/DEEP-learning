import torch
import torch.nn as nn
import torch.optim as optim

N = 100
points = torch.rand(N,2)*2 - 1  # random points in the range [-1, 1]

labels = torch.where(points[:,1] > -points[:,0],-1, 1)  # label points based on their position relative to the line y=-x

#print(points.shape)  # should be (100, 2)
#print(labels.shape)  # should be (100,)

class Perceptron(nn.Module):
    def __init__(self):
        super(Perceptron, self).__init__()
        self.linear = nn.Linear(2, 1)  # linear layer with 2 inputs and 1 output

    def forward(self, x):
        return self.linear(x)
    


criterion = nn.MSELoss()  # mean squared error loss
model = Perceptron()
optimizer = optim.SGD(model.parameters(), lr=0.01)  # stochastic gradient descent

for epoch in range(1000):
    optimizer.zero_grad()  # zero the parameter gradients
    outputs = model(points).squeeze()  # get the model's predictions and remove extra dimensions
    loss = criterion(outputs, labels.float())  # calculate the loss
    loss.backward()  # backpropagate the loss or compute the gradients
    optimizer.step()  # update the weights


with torch.no_grad():
    raw_outputs = model(points).squeeze()
    predicted_labels = torch.where(raw_outputs > 0, 1, -1)

accuracy = (predicted_labels == labels).float().mean()
print(f'Accuracy: {accuracy.item() * 100:.2f}%')
