import tkinter as tk
import random

from tkinter import messagebox

class Cell:
    def __init__(self, is_revealed, is_bomb, neighbor_bombs, is_flagged):
        self.is_revealed = is_revealed
        self.is_bomb = is_bomb
        self.neighbor_bombs=neighbor_bombs
        self.is_flagged = is_flagged

class Board:
    def __init__(self, size, bomb_count):
        self.size = size
        bombPositions = random.sample([(i,j) for i in range(size) for j in range(size)],bomb_count)
        self.cells = []
        for i in range(size):
            row=[]
            for j in range(size):
                neighbors =[(i+di,j+dj) for di in (-1,0,1) for dj in (-1,0,1) if (di or dj)]
                cell = Cell(is_revealed= False,is_bomb = (i,j) in bombPositions,is_flagged = False,
                         neighbor_bombs= len([n for n in neighbors if n in bombPositions]))
                row.append(cell)
            self.cells.append(row)

    def check_for_win(self):
        for i in range(self.size):
            for j in range(self.size):
                if self.cells[i][j].is_bomb==False and self.cells[i][j].is_revealed==False:
                    return
        messagebox.showinfo("Result", "You Win!")
        quit()


class Minesweeper:
    def __init__(self,root ,size, bomb_count):
        self.root = root
        self.board=Board(size=size,bomb_count=bomb_count)
        self.buttons=[]
        self._create_widgets()

    def _create_widgets(self):
        for x in range(self.board.size):
            row = []
            for y in range(self.board.size):
                btn = tk.Button(self.root, width=2, height=1, bg="light gray", command=lambda i=x, j=y: self._reveal_cell(i, j))
                btn.bind("<Button-3>", lambda e, i=x, j=y: self._toggle_flag(i, j))
                btn.grid(row=x, column=y)
                row.append(btn)
            self.buttons.append(row)

    def _reveal_recursive(self, x, y):
        cell = self.board.cells[x][y]
        if cell.is_revealed or cell.is_bomb:
            return

        cell.is_revealed = True
        self.buttons[x][y].config(bg="white", state=tk.DISABLED,
                                  text=str(cell.neighbor_bombs) if cell.neighbor_bombs > 0 else "")
        if cell.neighbor_bombs == 0:
            for dx, dy in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
                if 0 <= x + dx < self.board.size and 0 <= y + dy < self.board.size:
                    self._reveal_recursive(x + dx, y + dy)

    def _reveal_cell(self,x,y):
        cell=self.board.cells[x][y]
        if cell.is_flagged or cell.is_revealed:
            return
        if cell.is_bomb:
            self.buttons[x][y].config(bg="red", text="💣",state=tk.DISABLED)
            messagebox.showinfo("Result", "You Lose!")
            quit()
        elif cell.neighbor_bombs==0:
                self._reveal_recursive(x, y)
        else:
            cell.is_revealed = True
            self.buttons[x][y].config(bg="white", state=tk.DISABLED,
                                      text=str(cell.neighbor_bombs) if cell.neighbor_bombs > 0 else "")
        self.board.check_for_win()

    def _toggle_flag(self,x,y):
        if self.board.cells[x][y].is_revealed:
            return
        if self.board.cells[x][y].is_flagged:
            self.board.cells[x][y].is_flagged=False
            self.buttons[x][y].config(bg="light gray",text="")
        else:
            self.board.cells[x][y].is_flagged=True
            self.buttons[x][y].config(bg="yellow",text="🚩")

if __name__ == "__main__":
    s = int(input("Enter the size of the board: "))
    b = int(input("Enter the number of bombs: "))
    root = tk.Tk()
    game = Minesweeper(root, size=s, bomb_count=b)
    root.mainloop()