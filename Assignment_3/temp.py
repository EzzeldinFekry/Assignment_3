# imports
import numpy as np
import numpy.typing as npt
from typing import Annotated, Literal

# type alias for a 9x9 sudoku board
Board9times9 = Annotated[npt.NDArray[np.int8], Literal[9], Literal[9]]
# this is a 9x9 numpy array of int8 which is the smallest integer type that can hold values from 0-9

# sudoku board class
class SudokuBoard:
    """
    SudokuBoard is a class that represents a 9x9 Sudoku board and provides useful methods.
    0 represents an empty cell.

    methods:
        is_valid(): checks if the current board is valid according to Sudoku rules.
    """
    def __init__(self, board: Board9times9):
        """
        args:
            board (Board9times9): a 9x9 numpy array representing the Sudoku board
        """
        self.board = board
        self.history = []  # list of typles where each tuple is (row, col, value)
    

    def fill_cell(self, row:int, col:int, value:int) -> None:
        """Fill a cell with a given value and record the action in history.
        
        args:
            row (int): the row index of the cell
            col (int): the column index of the cell
            value (int): the value to fill in the cell
        """
        if self.board[row, col] != 0:
            raise Exception("Cell is already filled")  # Cell is already filled
        self.board[row, col] = value
        self.history.append((row, col, value))
    
    def undo_last_fill(self) -> None:
        """Undo the last fill action."""
        if not self.history:
            raise Exception("No history to undo")  # No history to undo
        row, col, _ = self.history.pop()
        self.board[row, col] = 0  # Reset the cell to empty
    
    def is_valid(self) -> bool:
        """Check if the current board is valid according to Sudoku rules.
        
        Returns:
            bool: True if the board is valid, False otherwise."""
        for i in range(9):
            if not self._is_valid_unit(self.board[i, :]):  # Check rows
                return False
            if not self._is_valid_unit(self.board[:, i]):  # Check columns
                return False
            if not self._is_valid_unit(self.board[3*(i//3):3*(i//3)+3, 3*(i%3):3*(i%3)+3].flatten()):  # Check 3x3 boxes
                return False
        return True
    
    def _is_valid_unit(self, unit: npt.NDArray[np.int8]) -> bool:
        """Check if a row, column, or box contains no duplicates (ignoring zeros)."""
        unit = unit[unit > 0]  # Ignore zeros
        return len(unit) == len(set(unit))
    
    def view(self) -> None:
        """Print the board in a readable format."""
        # this is a placeholder for a more advanced visualization method
        print(self.board)
    
    def is_solved(self) -> bool:
        """Check if the board is completely solved.
        
        Returns:
            bool: True if the board is completely filled and valid, False otherwise."""
        return np.all(self.board > 0) and self.is_valid()
    
    def return_possible_values(self, row: int, col: int) -> list[int]:
        """Return a list of possible values for a given empty cell.
        
        args:
            row (int): the row index of the cell
            col (int): the column index of the cell
        Returns:
            list[int]: a list of possible values for the cell."""
        if self.board[row, col] != 0:
            raise Exception("Cell is not empty")  # Cell is not empty
        
        # Get used values in the same row, column, and 3x3 box
        used_values = set(self.board[row, :]) | set(self.board[:, col]) | set(
            self.board[3*(row//3):3*(row//3)+3, 3*(col//3):3*(col//3)+3].flatten()
        )
        used_values.discard(0)  # Remove zero if present
        # Return values that are not used
        return [val for val in range(1, 10) if val not in used_values]
    
    def return_empty_cells(self) -> list[tuple[int, int]]:
        """Return a list of coordinates of empty cells.
        
        Returns:
            list[tuple[int, int]]: a list of (row, col) tuples for empty cells."""
        empty_cells = []
        for row in range(9):
            for col in range(9):
                if self.board[row, col] == 0:
                    empty_cells.append((row, col))
        return empty_cells

def solve_sudoku(board: SudokuBoard, possValPerCellList: list = None) -> bool:
    """Solve the Sudoku puzzle using backtracking.
    
    args:
        board (SudokuBoard): the Sudoku board to solve
    Returns:
        bool: True if the puzzle is solved, False otherwise."""
    
    
    if possValPerCellList is None:
        # Get list of empty cells
        empty_cells = board.return_empty_cells()    # Get list of empty cells
        # Get number of possible values for each empty cell in a 2d list
        numberOfPossibleValuesPerCell = [len(board.return_possible_values(row, col)) for row, col in empty_cells]
        # Combine empty cells with their possible values count and sort by count
        numberOfPossibleValuesPerCell = sorted(zip(empty_cells, numberOfPossibleValuesPerCell), key=lambda x: x[1])
        print(numberOfPossibleValuesPerCell)
        # print("Empty cells and their possible values count:", list(zip(empty_cells, numberOfPossibleValuesPerCell)))
        # solver_history = []  # Initialize solver history
    else:
        # Update empty cells effected by the last move and their possible values count from the provided list
        # Chech the row and column of the last filled cell
        for i in range(9):
            row, col = i, board.history[-1][1]  # Column of the last filled cell
            if board.board[row, col] == 0:  # Only update if the cell is still empty
                possValPerCellList[possValPerCellList.index(row, col)] = (possValPerCellList[row, col][0], len(board.return_possible_values(row, col)))
            row, col = board.history[-1][0], i  # Row of the last filled cell
            if board.board[row, col] == 0:  # Only update if the cell is still empty
                possValPerCellList[possValPerCellList.index(row, col)] = (possValPerCellList[row, col][0], len(board.return_possible_values(row, col)))
        # Check the 3x3 box of the last filled cell
        box_start_row = 3 * (board.history[-1][0] // 3)
        box_start_col = 3 * (board.history[-1][1] // 3)
        for i in range(box_start_row, box_start_row + 3):
            for j in range(box_start_col, box_start_col + 3):
                if board.board[i, j] == 0:  # Only update if the cell is still empty
                    index = possValPerCellList.index(((i, j), len(board.return_possible_values(i, j))))
                    possValPerCellList[index] = ((i, j), len(board.return_possible_values(i, j)))
    
    if not empty_cells:
        return board.is_solved()  # If no empty cells, check if solved

    row, col = numberOfPossibleValuesPerCell[0][0]  # Get the first empty cell with the least possible values
    for value in board.return_possible_values(row, col):
        board.fill_cell(row, col, value)
        if solve_sudoku(board, numberOfPossibleValuesPerCell):
            return True
        board.undo_last_fill()  # Backtrack

    return False  # Trigger backtracking





# example usage
# create a SudokuBoard instance with a sample board   
board_example = SudokuBoard(np.array([
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]]))
board_example.view()

if solve_sudoku(board_example):
    print("Sudoku solved successfully!")
    board_example.view()
else:
    print("No solution exists for the given Sudoku puzzle.")