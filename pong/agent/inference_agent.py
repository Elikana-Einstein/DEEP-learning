import torch
from .network import DQN
class InferencModel:
    def __init__(self,state_dim,action_dim,model_path):
        self.model = DQN(state_dim,action_dim)
        self.model.load_state_dict(torch.load(model_path))
        self.model.eval()

    
    def act(self,state):
        state = torch.FloatTensor(state).unsqueeze(0)
        with torch.no_grad():
            q_values = self.model(state)

        return torch.argmax(q_values).item()-1
        