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
    if all(board[i] != 0 for i in range(9)):
        return "draw"




def best_move(board):
    best_score = float('-inf')
    move = None
    for i in range(9):
        if board[i] == 0:
            board[i] = -1
            score = minimax(board, 0, False)
            board[i] = 0
            if score > best_score:
                best_score = score
                move = i
    return move

#o =-1 x =1
def minimax(board,depth,isMaximizing):
    if isMaximizing:
        if check_board_status(board,-1) == "win":
            return 10 - depth
        elif check_board_status(board,1) == "win":
            return depth - 10
        elif check_board_status(board,-1) == "draw":
            return 0

        best_score = float('-inf')
        for i in range(9):
            if board[i] == 0:
                board[i] = -1
                score = minimax(board, depth + 1, False)
                board[i] = 0
                best_score = max(score, best_score)
        return best_score
    else:
        if check_board_status(board,-1) == "win":
            return 10 - depth
        elif check_board_status(board,1) == "win":
            return depth - 10
        elif check_board_status(board,-1) == "draw":
            return 0
        best_score = float('inf')
        for i in range(9):
            if board[i] == 0:
                board[i] = 1
                score = minimax(board, depth + 1, True)
                board[i] = 0
                best_score = min(score, best_score)
        return best_score
    

