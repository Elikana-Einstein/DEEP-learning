import pygame

from minimax import best_move, check_board_status
pygame.init()

WIDTH, HEIGHT = 300, 300
LINE_WIDTH = 1
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

board = [" " for _ in range(9)]


#show x or o position on the board
def draw_x(x, y):
    pygame.draw.line(screen, BLACK, (x - 20, y - 20), (x + 20, y + 20), 2)
    pygame.draw.line(screen, BLACK, (x + 20, y - 20), (x - 20, y + 20), 2)

def draw_o(x, y):
    pygame.draw.circle(screen, BLACK, (x, y), 20, 2)

#who turn
einstein = 'x'
newton = 'o'

turn = einstein
win = False
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            row = y // (HEIGHT // 3)
            col = x // (WIDTH // 3)
            index = row * 3 + col
            if board[index] == " " and turn == einstein and win == False:
                board[index] = "x"
                status = check_board_status(board, "x")
                if status == "win":
                    print("Einstein wins!")
                    win = True
                elif status == "draw":
                    print("It's a draw!")
                    win = True
                turn = newton
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                board = [" " for _ in range(9)]
                turn = einstein
                win = False
    
    screen.fill(BLUE)
    
    for i in range(2):
        pygame.draw.line(screen,WHITE,(i*(WIDTH/3)+(WIDTH/3),0),(i*(WIDTH/3) +(WIDTH/3),HEIGHT),LINE_WIDTH)
        pygame.draw.line(screen,WHITE,(0,i*(HEIGHT/3)+(HEIGHT/3)),(WIDTH,i*(HEIGHT/3)+(HEIGHT/3)),LINE_WIDTH)
    for i in range(9):
        x = (i % 3) * (WIDTH / 3) + (WIDTH / 6)
        y = (i // 3) * (HEIGHT / 3) + (HEIGHT / 6)
        if board[i] == "x":
            draw_x(x, y)
        elif board[i] == "o":
            draw_o(x,y)
    if turn == newton and win == False:
        move = best_move(board)
        board[move] = "o"
        turn = einstein    
        status = check_board_status(board, "o")
        if status == "win":
            print("Newton wins!")
            win = True
        elif status == "draw":
            print("It's a draw!")
            win = True

    

    pygame.display.flip()