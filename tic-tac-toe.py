from random import randrange

def display_board(board):
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   " + board[0][0] + "   |   " + board[0][1] + "   |   " + board[0][2] + "   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   " + board[1][0] + "   |   " + board[1][1] + "   |   " + board[1][2] + "   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|   " + board[2][0] + "   |   " + board[2][1] + "   |   " + board[2][2] + "   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")

def enter_move(board):
    while True:
        try:
            move = int(input("Enter your move: "))
            if move < 1 or move > 9:
                print("Invalid move. Enter between 1 and 9.")

            row = (move - 1) // 3
            col = (move - 1) % 3
            if board[row][col] in ['X', 'O']:
                print("Already Occupied.")
                continue

            board[row][col] = 'O'
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")

def make_list_of_free_fields(board):
    free_fields = []
    for r in range(3):
        for c in range(3):
            if board[r][c] not in ['X', 'O']:
                free_fields.append((r, c))
    return free_fields

def victory_for(board, sign):
    # Row
    for r in range(3):
        if board[r][0] == sign and board[r][1] == sign and board[r][2] == sign:
            return True

    # Column
    for c in range(3):
        if board[0][c] == sign and board[1][c] == sign and board[2][c] == sign:
            return True

    # Diagonal
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True

    return False

def draw_move(board):
    free_fields = make_list_of_free_fields(board)
    if free_fields:
        rand_index = randrange(len(free_fields))
        row, col = free_fields[rand_index]
        board[row][col] = 'X'

board = [[str(3 * row + col + 1) for col in range(3)] for row in range(3)]

board[1][1] = 'X'

while True:
    display_board(board)

    enter_move(board)

    if victory_for(board, 'O'):
        display_board(board)
        print("You won!")
        break

    if not make_list_of_free_fields(board):
        display_board(board)
        print("Tie!")
        break

    draw_move(board)

    if victory_for(board, 'X'):
        display_board(board)
        print("You lost!")
        break

    if not make_list_of_free_fields(board):
        display_board(board)
        print("Tie!")
        break
