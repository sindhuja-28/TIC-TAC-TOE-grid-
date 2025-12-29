import tkinter as tk
from tkinter import messagebox, simpledialog

class TicTacToe:
    def __init__(self):
        self.window = tk.Tk()
        self.window.withdraw()  # Hide the main window temporarily
        self.grid_size = simpledialog.askinteger("Grid Size", "Enter grid size (e.g., 3 for 3x3):", minvalue=3, maxvalue=10)
        self.window.deiconify()  # Show the main window again

        self.current_player = "x"
        self.board = [["" for _ in range(self.grid_size)] for _ in range(self.grid_size)]
        self.window.title(f"Tic Tac Toe ({self.grid_size}x{self.grid_size})")
        self.buttonsGrid = []
        for i in range(self.grid_size):
            row = []
            for j in range(self.grid_size):
                button = tk.Button(
                    self.window,
                    text="",
                    font=("Arial", 24),
                    bg="pink",
                    width=5,
                    height=2,
                    command=lambda i=i, j=j: self.make_move(i, j)
                )
                button.bind("<Enter>", lambda event, b=button: self.on_hover(b))
                button.bind("<Leave>", lambda event, b=button: self.on_leave(b))
                button.grid(row=i, column=j)
                row.append(button)
            self.buttonsGrid.append(row)
    def on_hover(self, button):
        """Change the button's background color when the mouse hovers over it."""
        button.config(bg="lightblue")

    def on_leave(self, button):
        """Revert the button's background color when the mouse leaves."""
        button.config(bg="pink")
    def make_move(self,row,col):
        if self.board[row][col] == "":
            self.board[row][col] = self.current_player
            self.buttonsGrid[row][col].config(text=self.current_player)
            if self.check_winner(self.current_player):
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
                self.window.quit()
            elif self.is_draw():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.window.quit()
            self.current_player = "o" if self.current_player == "x" else "x"
    def check_winner(self, player):
        # Check rows
        for i in range(self.grid_size):
            if all(self.board[i][j] == player for j in range(self.grid_size)):
               return True
        # Check columns
        for j in range(self.grid_size):
            if all(self.board[i][j] == player for i in range(self.grid_size)):
               return True
        # Check main diagonal
        if all(self.board[i][i] == player for i in range(self.grid_size)):
            return True
        # Check anti-diagonal
        if all(self.board[i][self.grid_size - i - 1] == player for i in range(self.grid_size)):
            return True
        return False
    def is_draw(self):
        for row in self.board:
            if "" in row:
                return False
        return True
    def run(self):
        self.window.mainloop()        
game = TicTacToe()
game.run()