# Simple Tic Tac Toe Game

# Create empty board
board = [" " for _ in range(9)]

# Function to print the board
def print_board():
    print("\n")
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print("\n")

# Function to check winner
def check_winner(player):
    win_conditions = [
        [0,1,2], [3,4,5], [6,7,8],  # Rows
        [0,3,6], [1,4,7], [2,5,8],  # Columns
        [0,4,8], [2,4,6]            # Diagonals
    ]
    
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

# Main game loop
current_player = "X"

for turn in range(9):
    print_board()
    move = int(input(f"Player {current_player}, choose position (1-9): ")) - 1
    
    if board[move] == " ":
        board[move] = current_player
    else:
        print("Position already taken! Try again.")
        continue
    
    if check_winner(current_player):
        print_board()
        print(f"🎉 Player {current_player} wins!")
        break
    
    # Switch player
    current_player = "O" if current_player == "X" else "X"

else:
    print_board()
    print("It's a draw!")

