
board = [" " for i in range(9)]

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner(player):
    win_positions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for position in win_positions:
        if all(board[i] == player for i in position):
            return True

    return False

player = "X"

while True:
    display_board()

    move = int(input("Player " + player + ", choose position (1-9): "))

    if move < 1 or move > 9:
        print("Invalid position!")
        continue

    if board[move - 1] != " ":
        print("Position already taken!")
        continue

    board[move - 1] = player

    if check_winner(player):
        display_board()
        print("Player", player, "wins!")
        break

    if " " not in board:
        display_board()
        print("It's a draw!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"
