import numpy as np
import numpy.typing as npt
from typing import Annotated, Literal

from suduko_board import SudokuBoard    # to avoid errors due to circular imports

# type alias for a 9x9 sudoku board
Board9times9 = Annotated[npt.NDArray[np.int8], Literal[9], Literal[9]]
# this is a 9x9 numpy array of int8 which is the smallest integer type that can hold values from 0-9

def solve_sudoku(board: SudokuBoard, verbose: bool = False) -> bool:
    """Solve the Sudoku puzzle using backtracking.
    
    args:
        board (SudokuBoard): the Sudoku board to solve
        verbose (bool): if True, print debug information
    Returns:
        bool: True if the puzzle is solved, False otherwise."""
    
    # NOTE: add a way to only update effected cells when filling a cell to improve performance


    ## This part implements the MRV (Minimum Remaining Values) heuristic
    # Get list of empty cells
    empty_cells = board.return_empty_cells()    # Get list of empty cells
    # Get number of possible values for each empty cell in a 2d list
    numberOfPossibleValuesPerCell = [len(board.return_possible_values(row, col)) for row, col in empty_cells]
    # Combine empty cells with their possible values count and sort by count
    numberOfPossibleValuesPerCell = sorted(zip(empty_cells, numberOfPossibleValuesPerCell), key=lambda x: x[1])
    
    if verbose:
        print("Empty cells sorted by number of possible values:")
        print(numberOfPossibleValuesPerCell)
    # print("Empty cells and their possible values count:", list(zip(empty_cells, numberOfPossibleValuesPerCell)))
    

    
    if not empty_cells:
        return board.is_solved()  # If no empty cells, check if solved


    row, col = numberOfPossibleValuesPerCell[0][0]  # Get the first empty cell with the least possible values
    
    ## This part implements the Least Constraining Value (LCV) heuristic
    value_options = {}  # Dictionary to hold value and its impact count
    for value in board.return_possible_values(row, col):
        board.fill_cell(row, col, value)
        # Count how many possible values remain for other empty cells
        count = 0
        for r, c in board.return_empty_cells():
            count += len(board.return_possible_values(r, c))
        value_options[value] = count
        board.undo_last_fill()  # Backtrack
    value_options = dict(sorted(value_options.items(), key=lambda item: item[1])) # Sort by impact count
    if verbose:
       print("Value options with their impact counts:", value_options)

    for value in value_options.keys():
        board.fill_cell(row, col, value)
        if solve_sudoku(board, verbose):
            return True # Continues solving
        board.undo_last_fill()  # Backtrack

    return False  # Trigger backtracking