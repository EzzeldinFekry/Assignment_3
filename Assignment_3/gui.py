import tkinter as tk
import customtkinter as ctk
import numpy as np
import tkinter.ttk as ttk

import suduko_solver as solver
import puzzle_maker as maker

ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("themes/orange.json")

def validate_input(P):
    if P == "":
        return True
    if len(P) > 1:
        return False
    if P in '123456789':
        return True
    return False

class SudokuGUI:
    def __init__(self, master):
        self.master = master
        master.title("Sudoku Game")

        self.board = [[0 for _ in range(9)] for _ in range(9)] # Initialize empty board
        # self.difficulty = 1  # Default difficulty
        self.difficulty_var = tk.IntVar(value=1)


        # Create Sudoku grid (e.g., using Entry widgets)
        self.cells = {}
        for r in range(9):
            for c in range(9):
                entry = ctk.CTkEntry(master, width=3, justify='center', font=('Arial', 20), validate="key", validatecommand=(master.register(validate_input), '%P'))
                
                # Add extra padding to create visual lines every 3 rows/columns
                padx = (4, 12) if (c + 1) % 3 == 0 else (4, 4)
                pady = (4, 12) if (r + 1) % 3 == 0 else (4, 4)
                
                entry.grid(row=r, column=c, padx=padx, pady=pady)
                self.cells[(r, c)] = entry


        # Add buttons
        self.solve_button = ctk.CTkButton(master, width=75, text="Solve", command=self.solve_sudoku)
        self.solve_button.grid(row=9, column=0, columnspan=4)

        self.new_game_button = ctk.CTkButton(master, width=75, text="New Game", command=self.generate_new_game)
        self.new_game_button.grid(row=10, column=0, columnspan=4)

        self.pazzazz_check = ctk.CTkCheckBox(master, text="Pazzazz", command=lambda: print("Pazzazz!"))
        self.pazzazz_check.grid(row=9, column=5, columnspan=4)

        self.difficulty_slider = ctk.CTkSlider(master, width=75, from_=1, to=4, number_of_steps=4, variable=self.difficulty_var, 
                                          command=lambda v: self.difficulty_var.set(int(float(v))))
        self.difficulty_slider.grid(row=10, column=5, columnspan=4)

        self.clear_button = ctk.CTkButton(master, width=75, text="Clear", command=lambda: [self.cells[(r, c)].delete(0, tk.END) for r in range(9) for c in range(9)])
        self.clear_button.grid(row=11, column=0, columnspan=4)

        # self.solve_progress = ttk.Progressbar(master, orient='horizontal', length=200, mode='indeterminate')
        # self.solve_progress.grid(row=11, column=0, columnspan=9, pady=10)

    def get_board(self):
        board = np.zeros((9, 9), dtype=np.int8)
        for r in range(9):
            row = []
            for c in range(9):
                val = self.cells[(r, c)].get()
                if val == '':
                    board[r, c] = 0
                else:
                    board[r, c] = int(val)

        return board

    def solve_sudoku(self):
        board_array = self.get_board()
        board = solver.SudokuBoard(board_array)
        # empty_cells_num_at_start = len(board.return_empty_cells())
        if solver.solve_sudoku(board, verbose=False):
            if self.pazzazz_check.get():
                for i in board.history:
                    r, c, val = i
                    self.cells[(r, c)].delete(0, tk.END)
                    self.cells[(r, c)].insert(0, str(val))
                    self.master.update()
                    self.master.after(50)  # Pause for visual effect
            for r in range(9):
                for c in range(9):
                    self.cells[(r, c)].delete(0, tk.END)
                    self.cells[(r, c)].insert(0, str(board.board[r, c]))
        else:
            print("No solution exists")
        print(self.get_board())

    def generate_new_game(self):
        # Implement Sudoku generation logic and update GUI cells
        # print("Generating new game with difficulty:", self.difficulty_var.get())
        if self.difficulty_var.get() <= 3:
            difficulty = ['easy', 'medium', 'hard'][self.difficulty_var.get() - 1]
            # print("Generating puzzle for difficulty level:", difficulty)
            puzzle, _ = maker.generate_sudoku_puzzle(difficulty=difficulty)
        else:
            # print("Using preset puzzle for difficulty level 4")
            puzzle = np.array([
                [8, 0, 0, 0, 0, 0, 0, 0, 0],
                [0, 0, 3, 6, 0, 0, 0, 0, 0],
                [0, 7, 0, 0, 9, 0, 2, 0, 0],
                [0, 5, 0, 0, 0, 7, 0, 0, 0],
                [0, 0, 0, 0, 4, 5, 7, 0, 0],
                [0, 0, 0, 1, 0, 0, 0, 3, 0],
                [0, 0, 1, 0, 0, 0, 0, 6, 8],
                [0, 0, 8, 5, 0, 0, 0, 1, 0],
                [0, 9, 0, 0, 0, 0, 4, 0, 0]
            ])
        for r in range(9):
            for c in range(9):
                self.cells[(r, c)].delete(0, tk.END)
                if puzzle[r][c] != 0:
                    self.cells[(r, c)].insert(0, str(puzzle[r][c]))


root = ctk.CTk()
root.title("Simple GUI")
# root.geometry("600x600")
app = SudokuGUI(root)
root.mainloop()
print("GUI closed.")