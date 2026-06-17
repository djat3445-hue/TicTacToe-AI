board = [" " for _ in range(9)]

def print_board():
    for i in range(0, 9, 3):
        print(board[i:i+3])

while " " in board:
    print_board()

    move = int(input("Enter position (0-8): "))
    board[move] = "X"

    if " " in board:
        ai_move = board.index(" ")
        board[ai_move] = "O"

print_board()
