import random
from colorama import init, Fore, Style
init(autoreset=True)

win_conditions = [
    (0,1,2),(3,4,5),(6,7,8),
    (0,3,6),(1,4,7),(2,5,8),
    (0,4,8),(2,4,6)
]

def display_board(board):
    print()
    def color(cell):
        if cell == 'X':
            return Fore.RED + cell + Style.RESET_ALL
        elif cell == 'O':
            return Fore.BLUE + cell + Style.RESET_ALL
        else:
            return Fore.YELLOW + cell + Style.RESET_ALL

    print(' ' + color(board[0]) + ' | ' + color(board[1]) + ' | ' + color(board[2]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + color(board[3]) + ' | ' + color(board[4]) + ' | ' + color(board[5]))
    print(Fore.CYAN + '---+---+---' + Style.RESET_ALL)
    print(' ' + color(board[6]) + ' | ' + color(board[7]) + ' | ' + color(board[8]))
    print()

def player_choice():
    choice = ''
    while choice not in ['X', 'O']:
        choice = input("Choose X or O: ").upper()
    return ('X','O') if choice == 'X' else ('O','X')

def player_move(board, symbol):
    while True:
        try:
            move = int(input("Enter position (1-9): "))
            if move in range(1,10) and board[move-1].isdigit():
                board[move-1] = symbol
                break
            else:
                print("Invalid move.")
        except:
            print("Enter a number between 1-9.")

def ai_move(board, ai_symbol, player_symbol):

    # Try to win
    for i in range(9):
        if board[i].isdigit():
            temp = board.copy()
            temp[i] = ai_symbol
            if check_win(temp, ai_symbol):
                board[i] = ai_symbol
                return

    # Try to block player
    for i in range(9):
        if board[i].isdigit():
            temp = board.copy()
            temp[i] = player_symbol
            if check_win(temp, player_symbol):
                board[i] = ai_symbol
                return

    # Take center if free (small improvement)
    if board[4].isdigit():
        board[4] = ai_symbol
        return

    # Else random move
    moves = [i for i in range(9) if board[i].isdigit()]
    board[random.choice(moves)] = ai_symbol

def check_win(board, symbol):
    for a,b,c in win_conditions:
        if board[a] == board[b] == board[c] == symbol:
            return True
    return False

def check_full(board):
    return all(not cell.isdigit() for cell in board)

def tic_tac_toe():
    print("🎮 Tic-Tac-Toe")

    name = input("Enter your name: ").strip()
    if not name:
        name = "Player"

    while True:
        board = ['1','2','3','4','5','6','7','8','9']
        player_symbol, ai_symbol = player_choice()
        turn = "Player"

        while True:
            display_board(board)

            if turn == "Player":
                player_move(board, player_symbol)

                if check_win(board, player_symbol):
                    display_board(board)
                    print(f"{name} wins! 🎉")
                    break

                if check_full(board):
                    display_board(board)
                    print("It's a tie!")
                    break

                turn = "AI"

            else:
                ai_move(board, ai_symbol, player_symbol)

                if check_win(board, ai_symbol):
                    display_board(board)
                    print("AI wins! 🤖")
                    break

                if check_full(board):
                    display_board(board)
                    print("It's a tie!")
                    break

                turn = "Player"

        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    tic_tac_toe()