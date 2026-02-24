import random

def check_board_status(board,player):
    
    #check win by rows
    for i in range(3):
        if all(board[i*3 + j] == player for j in range(3)):
            return "win"
    #check win by columns
    for i in range(3):
        if all(board[i + j*3] == player for j in range(3)):
            return "win"
    #check diagonal
    if all(board[i*4] == player for i in range(3)):
        return "win"
    if all(board[2 + i*2] == player for i in range(3)):
        return "win"

    #check draw
    if all(board[i] != " " for i in range(9)):
        return "draw"




def best_move(board):
    available = [i for i, spot in enumerate(board) if spot == " "]
    move = random.choice(available)
    return move


