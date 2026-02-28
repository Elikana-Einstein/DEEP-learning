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



# --- Our Tiny Config ---
B, T, C = 2, 5, 3 # Batch, Time (sequence length), Channels (n_embd)
vocab_size = 10
block_size = 8
# --- The Layers
# The sane token embedding table from last section
token_embedding_table = nn.Embedding(vocab_size, C)
# The new position embedding table!
 # Note its "vocabulary" is the block_size
position_embedding_table = nn. Embedding(block_size, C)



idx = torch.randint(0, vocab_size, (B, T)) # Shape (2, 5)

# --- Step 1: Get Token Embeddings (as before) .--
tok_emb = token_embedding_table(idx) # Shape (B, T, C) -> (2, 5, 3)
# --- Step 2; Get Positional Embeddings ---
# We just need the positions for our CURRENT sequence length, T
pos = torch.arange(0, T, dtype=torch.long) # Shape (T) -> tensor([0, 1, 2,3,4])
pos_emb = position_embedding_table(pos) # Shape (T, c) -> (5, 3)

x = tok_emb + pos_emb

# --- Step 3: Combine them via addition ---
print("Shape of token embeddings:", tok_emb.shape)
print("Shape of positional embeddings:", pos_emb.shape)
print("Shape of final combined embeddings:", x.shape)



# Our model's max sequence length is 8



# --- The Input Data --.
