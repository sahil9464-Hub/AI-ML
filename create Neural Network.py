
import torch
import torch.nn as nn

class NeuralNetwork(nn.Module):

    def __init__(self):
        super().__init__()

        # Hidden layer
        self.hidden = nn.Linear(2, 4)

        # Output layer
        self.output = nn.Linear(4, 3)

    def forward(self, x):

        x = self.hidden(x)

        x = torch.relu(x)

        x = self.output(x)

        return x

# Create model
model = NeuralNetwork()

print(model)
