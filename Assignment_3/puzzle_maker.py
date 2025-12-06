import random
import copy

# 1. Function to check if a number is valid in a given cell
def is_valid(board, row, col, num):
    # Check if 'num' is in the current row
    if num in board[row]:
        return False

    # Check if 'num' is in the current column
    for i in range(9):
        if board[i][col] == num:
            return False

    # Check if 'num' is in the current 3x3 box
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if board[i + start_row][j + start_col] == num:
                return False

    return True

# 2. Function to generate a complete Sudoku board
def generate_full_board(board):
    find = find_empty(board)
    if not find:
        return True # Board is full
    else:
        row, col = find

    # Try numbers 1-9 in a random order to ensure different boards each time
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    random.shuffle(numbers)

    for num in numbers:
        if is_valid(board, row, col, num):
            board[row][col] = num

            if generate_full_board(board):
                return True

            # If the current number leads to a dead end, backtrack (reset the cell)
            board[row][col] = 0

    return False

# Helper function to find the next empty cell (represented by 0)
def find_empty(board):
    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == 0:
                return (i, j)
    return None

# 3. Function to remove cells to create a puzzle
def remove_cells(board, num_holes):
    count = num_holes
    while count > 0:
        row = random.randint(0, 8)
        col = random.randint(0, 8)
        if board[row][col] != 0:
            board[row][col] = 0
            count -= 1
    return board

# 4. Main function to generate the puzzle
def generate_sudoku_puzzle(difficulty='medium'):
    # Initialize an empty 9x9 board with zeros
    board = [[0 for _ in range(9)] for _ in range(9)]

    # Fill the board completely using backtracking
    generate_full_board(board)

    # Define the number of cells to remove based on difficulty
    difficulty_map = {'easy': 30, 'medium': 40, 'hard': 55}
    holes = difficulty_map.get(difficulty.lower(), 40)

    # Create the puzzle by removing numbers
    puzzle = remove_cells(copy.deepcopy(board), holes)

    return puzzle, board # Return the puzzle and the complete solution

# Example Usage:
if __name__ == "__main__":
    puzzle, solution = generate_sudoku_puzzle(difficulty='easy')

    print("Generated Sudoku Puzzle:")
    for row in puzzle:
        print(row)

    # You can verify the solution with the 'solution' variable
    # print("\nSolution:")
    # for row in solution:
    #     print(row)
