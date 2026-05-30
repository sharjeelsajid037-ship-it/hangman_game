# 🎮 Hangman Game

A classic text-based **Hangman** game built with Python. Guess the hidden word one letter at a time before the stickman is fully drawn!

## 📸 Preview

```
   ------
   |    |
   |    O
   |   /|\
   |   / \
   |
--------
```

## ✨ Features

- **ASCII Art Hangman** — Visual hangman that builds up with each wrong guess
- **Random Word Selection** — Word is randomly picked from a built-in word list
- **Input Validation** — Handles invalid inputs and duplicate guesses gracefully
- **6 Lives** — You get 6 incorrect guesses before the game is over
- **Play Again** — Option to replay without restarting the program

## 🚀 How to Run

1. Make sure you have **Python 3** installed
2. Clone this repository:
   ```bash
   git clone https://github.com/sharjeelsajid037-ship-it/hangman-game.git
   ```
3. Navigate to the folder:
   ```bash
   cd hangman-game
   ```
4. Run the game:
   ```bash
   python hangman.py
   ```

## 🎯 How to Play

1. The game picks a random word and shows blank spaces `_ _ _ _`
2. Guess one letter at a time
3. ✅ Correct guesses reveal the letter in the word
4. ❌ Wrong guesses add a body part to the hangman
5. Guess the full word before 6 wrong guesses to **win!**

## 🛠️ Built With

- **Python 3**
- No external libraries required — uses only the built-in `random` module

## 📝 Concepts Used

- Functions & Modular Design
- Loops (`while`, `for`)
- Conditional Statements
- Lists & String Manipulation
- ASCII Art

## 📄 License

This project is open source and free to use.
