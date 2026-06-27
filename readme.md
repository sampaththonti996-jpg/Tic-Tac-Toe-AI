# ❌⭕ Tic-Tac-Toe AI
### CodSoft AI/ML Internship | Task 2

---

## 📌 Project Overview

A command-line Tic-Tac-Toe game where you (X) play against a computer opponent (O).  
The computer uses a **3-rule smart strategy** — it tries to win, blocks you from winning,  
and falls back to a random move when neither applies. No ML, no APIs, pure Python.

---

## 🗂️ Project Structure

```
codsoft_tictactoe/
├── tictactoe.py     ← Main Python source file
└── README.md        ← Project documentation (this file)
```

---

## ✅ Features

| Feature | Details |
|---|---|
| Human vs Computer | You play as X, computer plays as O |
| Smart AI (3 rules) | Win → Block → Random |
| Winner detection | Checks all 8 win conditions after every move |
| Draw detection | Detected when board is full with no winner |
| Input validation | Rejects out-of-range and already-taken cells |
| Play again | Loop with score tracking across sessions |
| Score tracker | Displays wins, losses, draws after each game |

---

## ▶️ How to Run

```bash
# Navigate to the project folder
cd codsoft_tictactoe

# Run the game
python tictactoe.py
```

No installation needed — uses only Python's standard library (`random`).

---

## 🖥️ Sample Terminal Output

```
==================================================
      Tic-Tac-Toe AI — CodSoft Internship
            Task 2  |  Human vs Computer
==================================================

  🎮 New Game Started! You are X, Computer is O.
  The board positions are numbered 1–9 (left to right, top to bottom).

  1 | 2 | 3
  ---------
  4 | 5 | 6
  ---------
  7 | 8 | 9

  📍 Your turn (X):
  Your move (1-9): 5

  1 | 2 | 3
  ---------
  4 | X | 6
  ---------
  7 | 8 | 9

  🤖 Computer's turn (O)...
  Computer chose position 1.

  O | 2 | 3
  ---------
  4 | X | 6
  ---------
  7 | 8 | 9

  📍 Your turn (X):
  Your move (1-9): 9

  O | 2 | 3
  ---------
  4 | X | 6
  ---------
  7 | 8 | X

  🤖 Computer's turn (O)...
  Computer chose position 3.   ← (blocks X diagonal)

  O | 2 | O
  ---------
  4 | X | 6
  ---------
  7 | 8 | X

  ...

  🎉 Congratulations! You WIN! 🏆

  📊 Scoreboard:
     You (X)      : 1
     Computer (O) : 0
     Draws        : 0

  Play again? (yes / no): no

  Thanks for playing PyBot Tic-Tac-Toe! 👋 Goodbye!
```

---

## 🧠 Code Explanation

| Section | Purpose |
|---|---|
| `create_board()` | Returns a fresh 9-cell list of spaces |
| `display_board()` | Prints the 3×3 grid; shows position numbers for empty cells |
| `WIN_CONDITIONS` | Tuple list of all 8 winning index combinations |
| `check_winner()` | Loops WIN_CONDITIONS to detect a win for X or O |
| `is_draw()` | Returns True if no empty cells remain |
| `get_empty_cells()` | Returns list of available move indices |
| `computer_move()` | 3-rule AI: win → block → random |
| `human_move()` | Validated input loop; rejects bad/taken cells |
| `play_game()` | Alternates turns, checks win/draw after each move |
| `main()` | Outer play-again loop with score tracking |

---

## 🤖 Computer AI Strategy

```
1. WIN   → If O can win in one move, take it immediately
2. BLOCK → If X can win in one move, block that cell
3. RANDOM → Otherwise, pick any random empty cell
```

This makes the computer a reasonable (not perfect) opponent — easy to beat,  
but not completely passive. Great for a beginner submission!

---

## 🚀 Future Improvements

- Implement **Minimax algorithm** for an unbeatable AI
- Add **difficulty levels** (Easy / Medium / Hard)
- Add a **GUI version** using `tkinter`
- Save **high scores** to a text file
- Add **colored output** using `colorama`
- Support **two human players** on the same keyboard

---

## 🛠️ Tech Stack

- **Language:** Python 3.6+
- **Libraries:** `random` (standard library only)
- **Interface:** Command-line terminal