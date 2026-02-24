import random

from matrix import Matrix
import math
def sigmoid(x_):
    return 1 / (1 + math.exp(-x_))

def delta_sigmoid(s):
    return s * (1 - s)

class XORNet:
    def __init__(self,input_size, hidden_size, output_size):
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        
        # Initialize weights for input to hidden layer
        self.weights_hidden_input = Matrix(input_size, hidden_size)
        self.weights_output_hidden = Matrix(output_size, hidden_size)

        # Initialize biases for hidden and output layers
        self.bias_hidden = Matrix(hidden_size,1)
        self.bias_output = Matrix(output_size,1)

        self.lr = 1e-1

    def feed_forward(self, inputs):
        inputs = Matrix.matrix_fromArray(inputs)
        hidden_guess = Matrix.dot(self.weights_hidden_input,inputs)
        hidden_guess = Matrix.add_elementwise(hidden_guess,self.bias_hidden)
        hidden_activation = Matrix.map_func(hidden_guess, sigmoid)

        output_guess = Matrix.dot(self.weights_output_hidden, hidden_activation)
        output_guess = Matrix.add_elementwise(output_guess,self.bias_output)
        output_activation = Matrix.map_func(output_guess, sigmoid)
        
        return output_activation,hidden_guess,hidden_activation
    
    def train(self,inputs,target):

        target = Matrix.matrix_fromArray(target)
        output,hidden,hidden_activation = self.feed_forward(inputs)

        error = Matrix.subtract_elemenwise(output, target)
        delta_output = Matrix.multiply_elementwise(error,Matrix.map_func(output,delta_sigmoid))

        hidden_error = Matrix.dot(Matrix.transpose(self.weights_output_hidden), delta_output)
        delta_hidden_error = Matrix.multiply_elementwise(hidden_error, Matrix.map_func(hidden_activation, delta_sigmoid))

        #update weights 
        o = Matrix.scale(Matrix.dot(delta_output,Matrix.transpose(hidden_activation)),self.lr )
        self.weights_output_hidden = Matrix.subtract_elemenwise(self.weights_output_hidden,o)

        h = Matrix.scale(Matrix.dot(delta_hidden_error,Matrix.transpose(Matrix.matrix_fromArray(inputs))),self.lr)
        self.weights_hidden_input = Matrix.subtract_elemenwise(self.weights_hidden_input,h)


        #update bias

        self.bias_output = Matrix.subtract_elemenwise(self.bias_output, Matrix.scale(delta_output,self.lr))
        self.bias_hidden = Matrix.subtract_elemenwise(self.bias_hidden, Matrix.scale(delta_hidden_error,self.lr))










model = XORNet(2, 2, 1)
model.train([1,0],[1])

training_data = [
    ([0,0],[0]),
    ([0,1],[1]),
    ([1,0],[1]),
    ([1,1],[0])
]

guess = model.feed_forward([1,0])
print(guess[0])

for epoch in range(100000):
    random.shuffle(training_data)
    for data in training_data:
        model.train(data[0],data[1])


for data in training_data:
    guess = model.feed_forward(data[0])
    print(f"Input: {data[0]}, Target: {data[1]}, Guess: {guess[0]}")