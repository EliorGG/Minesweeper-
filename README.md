# Minesweeper

A simple Minesweeper game with a graphical interface built with Python's
Tkinter library. The main implementation is in `main.py`.

## Course context

This project is the seventh exercise in the Introduction to OOP course at Bar-Ilan University.

## Requirements

- Python 3.9 or later
- Tkinter, which is included with most standard Python installations

No third-party Python packages are required.

## Run the game

From the project directory, run:

```powershell
py main.py
```

When prompted in the terminal, enter the board size and the number of bombs.
The number of bombs must be between zero and the total number of cells
(board size squared). A window will open with the game board.

## How to play

- **Left-click** a cell to reveal it.
- **Right-click** a cell to place or remove a flag.
- Revealed numbers show how many bombs are in the surrounding cells.
- Reveal every non-bomb cell to win. Revealing a bomb ends the game.

## Project files

- `main.py` — the Minesweeper game and its board logic.
- `test.py` — a small, separate Tkinter button and mouse-event demo.