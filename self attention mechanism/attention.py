import torch
import torch.nn as nn

vocab_size = 10  #our dictionary has ten words
n_embd =4     #eachh word will be represented by a vector of size four

#the layer is our giant spreadsheet
token_embedding_table = nn.Embedding(vocab_size,n_embd)

#lets look up the vector for word with id 3
input_id = torch.tensor([3])
print(input_id)
vector = token_embedding_table(input_id)

print(f"The vector for {input_id.item()} is {vector}")