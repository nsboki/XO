import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    """
    A Class representing a Tic-Tac-Toe game with a GUI.
    """
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic-Tac-Toe")
        self.window.geometry("400x550")
        self.window.resizable(False, False)
        self.window.configure(bg='#212121')  # Deep dark background

        self.current_player = "X"
        self.board = [""] * 9
        self.buttons = []
        
        # Color palette
        self.colors = {
            'bg': '#212121',
            'button_bg': '#333333',
            'text_color': '#FFFFFF',
            'x_color': '#42A5F5',  # Blue for X
            'o_color': '#FF7043',  # Orange for O
            'accent': '#00BFA5',
            'reset_bg': '#D32F2F'
        }

        self.setup_ui()

    def setup_ui(self):
        # Header Section
        self.header_label = tk.Label(
            self.window, text="Tic-Tac-Toe", 
            font=("Segoe UI", 28, "bold"), 
            bg=self.colors['bg'], fg=self.colors['text_color'], 
            pady=30
        )
        self.header_label.pack()

        # Player Turn Indicator
        self.turn_label = tk.Label(
            self.window, text=f"Player X's Turn",
            font=("Segoe UI", 14),
            bg=self.colors['bg'], fg=self.colors['x_color']
        )
        self.turn_label.pack(pady=(0, 20))

        # Game Board Frame
        board_frame = tk.Frame(self.window, bg=self.colors['bg'])
        board_frame.pack(expand=True)

        for i in range(9):
            btn = tk.Button(
                board_frame, text="", 
                font=("Segoe UI", 24, "bold"),
                width=4, height=1, 
                bg=self.colors['button_bg'], fg=self.colors['text_color'],
                activebackground='#424242', 
                relief="flat",
                cursor="hand2",
                command=lambda i=i: self.handle_click(i)
            )
            btn.grid(row=i//3, column=i%3, padx=6, pady=6)
            self.buttons.append(btn)

        # Footer / Restart Section
        restart_btn = tk.Button(
            self.window, text="RESTART GAME", 
            font=("Segoe UI", 12, "bold"),
            bg=self.colors['reset_bg'], fg='white', 
            activebackground='#B71C1C',
            relief="flat", padx=30, pady=12,
            cursor="hand2",
            command=self.reset_game
        )
        restart_btn.pack(pady=40)

    def handle_click(self, index):
        # Prevent clicking on an occupied cell or after the game is won
        if self.board[index] == "" and not self.check_winner()[0]:
            self.board[index] = self.current_player
            
            # Set color based on player
            color = self.colors['x_color'] if self.current_player == "X" else self.colors['o_color']
            self.buttons[index].config(text=self.current_player, fg=color)
            
            winner, win_combo = self.check_winner()
            
            if winner:
                self.highlight_winner(win_combo)
                self.turn_label.config(text=f"Player {self.current_player} Wins!", fg=self.colors['accent'])
                messagebox.showinfo("Game Over", f"Congratulations! Player {self.current_player} has won!")
            elif "" not in self.board:
                self.turn_label.config(text="It's a Draw!", fg=self.colors['text_color'])
                messagebox.showinfo("Game Over", "Well played! It's a draw.")
            else:
                # Toggle player
                self.current_player = "O" if self.current_player == "X" else "X"
                new_color = self.colors['x_color'] if self.current_player == "X" else self.colors['o_color']
                self.turn_label.config(text=f"Player {self.current_player}'s Turn", fg=new_color)

    def check_winner(self):
        # All possible winning index combinations
        win_coords = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8), # Rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8), # Columns
            (0, 4, 8), (2, 4, 6)             # Diagonals
        ]
        for combo in win_coords:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != "":
                return True, combo
        return False, None

    def highlight_winner(self, combo):
        # Change background of winning buttons
        for index in combo:
            self.buttons[index].config(bg=self.colors['accent'], fg=self.colors['bg'])

    def reset_game(self):
        self.current_player = "X"
        self.board = [""] * 9
        self.turn_label.config(text="Player X's Turn", fg=self.colors['x_color'])
        for btn in self.buttons:
            btn.config(text="", bg=self.colors['button_bg'], fg=self.colors['text_color'])

    def start(self):
        self.window.mainloop()

if __name__ == "__main__":
    game = TicTacToe()
    game.start()
