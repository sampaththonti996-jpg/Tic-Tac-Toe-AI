"""
============================================================
  CodSoft Internship - Task 2: Tic-Tac-Toe AI
  Author  : [Your Name]
  Version : 1.0
  Description: A command-line Tic-Tac-Toe game where the
               human plays as X and the computer plays as O.
               The computer uses a smart strategy:
               1. Win if possible
               2. Block the human from winning
               3. Otherwise pick a random empty cell
============================================================
"""

import random  # Standard library — for computer's random fallback move


# ----------------------------------------------------------
# BOARD SETUP
# The board is a list of 9 cells, indexed 1–9
# We use a list so cells can be updated easily
# ----------------------------------------------------------

def create_board():
    """Return a fresh empty board as a list of 9 spaces."""
    return [" " for _ in range(9)]  # Index 0–8 maps to positions 1–9


def display_board(board):
    """
    Print the board in a 3x3 grid with position numbers
    shown for any empty cell, so the user knows where to play.
    """
    # Build display: show position number if cell is empty
    display = [str(i + 1) if board[i] == " " else board[i] for i in range(9)]

    print()
    print(f"  {display[0]} | {display[1]} | {display[2]}  ")
    print("  ---------  ")
    print(f"  {display[3]} | {display[4]} | {display[5]}  ")
    print("  ---------  ")
    print(f"  {display[6]} | {display[7]} | {display[8]}  ")
    print()


# ----------------------------------------------------------
# WIN / DRAW DETECTION
# ----------------------------------------------------------

# All 8 possible winning lines (using 0-based board indices)
WIN_CONDITIONS = [
    (0, 1, 2),  # Top row
    (3, 4, 5),  # Middle row
    (6, 7, 8),  # Bottom row
    (0, 3, 6),  # Left column
    (1, 4, 7),  # Middle column
    (2, 5, 8),  # Right column
    (0, 4, 8),  # Diagonal top-left to bottom-right
    (2, 4, 6),  # Diagonal top-right to bottom-left
]


def check_winner(board, player):
    """
    Return True if the given player ("X" or "O") has won.
    Checks all 8 win conditions.
    """
    for a, b, c in WIN_CONDITIONS:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def is_draw(board):
    """Return True if all cells are filled and no one has won."""
    return " " not in board


def get_empty_cells(board):
    """Return a list of indices where the board cell is empty."""
    return [i for i, cell in enumerate(board) if cell == " "]


# ----------------------------------------------------------
# COMPUTER AI — SMART STRATEGY (3 rules)
# ----------------------------------------------------------

def computer_move(board):
    """
    Choose the best available move for the computer (O).

    Strategy (in order of priority):
      1. WIN   — if computer can win in one move, take it
      2. BLOCK — if human (X) can win in one move, block it
      3. RANDOM — otherwise, pick a random empty cell
    """

    # --- Rule 1: Can the computer win right now? ---
    for index in get_empty_cells(board):
        board[index] = "O"                  # Try placing O
        if check_winner(board, "O"):        # Did O win?
            board[index] = " "             # Undo (move happens in main loop)
            return index                   # Return winning move
        board[index] = " "                 # Undo trial move

    # --- Rule 2: Must the computer block X from winning? ---
    for index in get_empty_cells(board):
        board[index] = "X"                  # Simulate human placing X
        if check_winner(board, "X"):        # Would X win?
            board[index] = " "             # Undo simulation
            return index                   # Block this cell
        board[index] = " "                 # Undo simulation

    # --- Rule 3: No win or block needed — pick randomly ---
    return random.choice(get_empty_cells(board))


# ----------------------------------------------------------
# HUMAN MOVE — WITH INPUT VALIDATION
# ----------------------------------------------------------

def human_move(board):
    """
    Prompt the human player to enter a position (1–9).
    Keeps asking until a valid, empty cell is chosen.
    Returns the 0-based board index of the chosen cell.
    """
    while True:
        try:
            choice = int(input("  Your move (1-9): "))

            # Check range
            if choice < 1 or choice > 9:
                print("  ⚠️  Please enter a number between 1 and 9.")
                continue

            index = choice - 1  # Convert to 0-based index

            # Check if cell is already taken
            if board[index] != " ":
                print("  ⚠️  That cell is already taken! Choose another.")
                continue

            return index  # Valid move — return it

        except ValueError:
            # User typed something that isn't a number
            print("  ⚠️  Invalid input. Please enter a number (1–9).")


# ----------------------------------------------------------
# SINGLE GAME LOOP
# ----------------------------------------------------------

def play_game():
    """Run one full game of Tic-Tac-Toe. Returns the result."""

    board = create_board()
    current_player = "X"  # Human always goes first

    print("\n  🎮 New Game Started! You are X, Computer is O.")
    print("  The board positions are numbered 1–9 (left to right, top to bottom).")
    display_board(board)

    while True:

        if current_player == "X":
            # --- Human's turn ---
            print("  📍 Your turn (X):")
            move = human_move(board)
            board[move] = "X"

        else:
            # --- Computer's turn ---
            print("  🤖 Computer's turn (O)...")
            move = computer_move(board)
            board[move] = "O"
            print(f"  Computer chose position {move + 1}.")

        # Show updated board
        display_board(board)

        # Check if current player has won
        if check_winner(board, current_player):
            if current_player == "X":
                print("  🎉 Congratulations! You WIN! 🏆\n")
            else:
                print("  🤖 Computer wins! Better luck next time. 😅\n")
            return current_player  # Return winner

        # Check for draw
        if is_draw(board):
            print("  🤝 It's a DRAW! Well played by both sides!\n")
            return "Draw"

        # Switch player for next turn
        current_player = "O" if current_player == "X" else "X"


# ----------------------------------------------------------
# MAIN — PLAY AGAIN LOOP + SCORE TRACKER
# ----------------------------------------------------------

def main():
    """Entry point — manages multiple games and tracks scores."""

    # Score tracker
    scores = {"X (You)": 0, "O (Computer)": 0, "Draws": 0}

    # Welcome banner
    print("=" * 50)
    print("      Tic-Tac-Toe AI — CodSoft Internship       ")
    print("            Task 2  |  Human vs Computer         ")
    print("=" * 50)

    while True:
        # Play one game
        result = play_game()

        # Update scores
        if result == "X":
            scores["X (You)"] += 1
        elif result == "O":
            scores["O (Computer)"] += 1
        else:
            scores["Draws"] += 1

        # Display current scoreboard
        print("  📊 Scoreboard:")
        print(f"     You (X)      : {scores['X (You)']}")
        print(f"     Computer (O) : {scores['O (Computer)']}")
        print(f"     Draws        : {scores['Draws']}")
        print()

        # Ask to play again
        again = input("  Play again? (yes / no): ").strip().lower()

        if again not in ("yes", "y"):
            print("\n  Thanks for playing PyBot Tic-Tac-Toe! 👋 Goodbye!\n")
            break


# ----------------------------------------------------------
# SCRIPT ENTRY POINT
# ----------------------------------------------------------

if __name__ == "__main__":
    main()