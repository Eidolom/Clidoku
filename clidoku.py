# CLI Sudoku Game in Python

import random

# The Sudoku board (0 means empty cell)
board = []
for i in range(9):
    row = []
    for j in range(9):
        row.append(0)
    board.append(row)

# Store the original board to know which cells are fixed
original_board = []
for i in range(9):
    row = []
    for j in range(9):
        row.append(0)
    original_board.append(row)

# Check if placing a number is valid in any grid
def is_valid(grid, row, col, number):
    # Check row
    for j in range(9):
        if grid[row][j] == number:
            return False
    
    # Check column
    for i in range(9):
        if grid[i][col] == number:
            return False
    
    # Check 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for i in range(3):
        for j in range(3):
            if grid[box_row + i][box_col + j] == number:
                return False
    
    return True

# Fill the board with valid numbers randomly using backtracking
def fill_board(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                # Create a list of numbers 1-9 and shuffle it
                numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
                random.shuffle(numbers)
                
                for num in numbers:
                    if is_valid(grid, i, j, num):
                        grid[i][j] = num
                        
                        if fill_board(grid):
                            return True
                        
                        grid[i][j] = 0
                
                return False
    
    return True

# Generate a new Sudoku puzzle with given difficulty
def generate_puzzle(difficulty):
    # Create empty grid
    grid = []
    for i in range(9):
        row = []
        for j in range(9):
            row.append(0)
        grid.append(row)
    
    # Fill the board
    fill_board(grid)
    
    # Create list of all positions and shuffle
    positions = []
    for i in range(9):
        for j in range(9):
            positions.append([i, j])
    random.shuffle(positions)
    
    # Remove 'difficulty' numbers
    for k in range(difficulty):
        row = positions[k][0]
        col = positions[k][1]
        grid[row][col] = 0
    
    return grid

# Initialize the game with a new random puzzle
def initialize_game(difficulty):
    puzzle = generate_puzzle(difficulty)
    
    for i in range(9):
        for j in range(9):
            board[i][j] = puzzle[i][j]
            original_board[i][j] = puzzle[i][j]

# Print the Sudoku board in a nice format
def print_board():
    print("\n    1 2 3   4 5 6   7 8 9")
    print("  +-------+-------+-------+")
    
    for i in range(9):
        print(str(i + 1) + " |", end=" ")
        
        for j in range(9):
            if board[i][j] == 0:
                print(".", end=" ")
            else:
                print(board[i][j], end=" ")
            
            if j == 2 or j == 5:
                print("|", end=" ")
        
        print("|")
        
        if i == 2 or i == 5:
            print("  +-------+-------+-------+")
    
    print("  +-------+-------+-------+")

# Check if the board is completely filled
def is_board_full():
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return False
    return True

# Place a number on the board
def place_number(row, col, number):
    # Check if the cell was originally empty
    if original_board[row][col] != 0:
        print("Error: This cell is fixed and cannot be changed!")
        return False
    
    # Check if the move is valid (skip check if clearing)
    if number != 0:
        if not is_valid(board, row, col, number):
            print("Error: Invalid move! The number conflicts with row, column, or 3x3 box.")
            return False
    
    board[row][col] = number
    return True

# Show the game instructions
def show_instructions():
    print("\n=== SUDOKU GAME ===")
    print("Instructions:")
    print("- Fill the 9x9 grid with numbers 1-9")
    print("- Each row must contain all numbers 1-9")
    print("- Each column must contain all numbers 1-9")
    print("- Each 3x3 box must contain all numbers 1-9")
    print("\nCommands:")
    print("- Enter row, column, number to place a number (e.g., 1 2 5)")
    print("- Enter row, column, 0 to clear a cell (e.g., 1 2 0)")
    print("- Enter 'q' to quit the game")
    print("- Enter 'h' to show these instructions again")
    print("- Enter 's' to show the current board")

# Get and validate user input
def get_user_input():
    user_input = input("\nEnter your move (row col number) or command: ")
    user_input = user_input.strip()
    
    # Check for commands
    if user_input.lower() == 'q':
        return 'quit', 0, 0, 0
    elif user_input.lower() == 'h':
        return 'help', 0, 0, 0
    elif user_input.lower() == 's':
        return 'show', 0, 0, 0
    
    # Try to parse the input as row, col, number
    parts = user_input.split()
    
    if len(parts) != 3:
        print("Error: Please enter 3 numbers (row column number) or a command (q/h/s)")
        return 'error', 0, 0, 0
    
    # Try to convert to integers
    try:
        row = int(parts[0])
        col = int(parts[1])
        number = int(parts[2])
    except:
        print("Error: Please enter valid numbers!")
        return 'error', 0, 0, 0
    
    # Validate the range
    if row < 1 or row > 9:
        print("Error: Row must be between 1 and 9!")
        return 'error', 0, 0, 0
    
    if col < 1 or col > 9:
        print("Error: Column must be between 1 and 9!")
        return 'error', 0, 0, 0
    
    if number < 0 or number > 9:
        print("Error: Number must be between 0 and 9 (0 to clear)!")
        return 'error', 0, 0, 0
    
    # Convert to 0-based index
    return 'move', row - 1, col - 1, number

# Main game loop
def main():
    print("\n" + "=" * 40)
    print("       WELCOME TO CLIDOKU!")
    print("=" * 40)
    
    # Ask player to choose difficulty
    print("\nChoose difficulty:")
    print("  1 = Easy")
    print("  2 = Medium")
    print("  3 = Hard")
    
    # Get difficulty choice
    while True:
        choice = input("\nEnter your choice (1, 2, or 3): ")
        choice = choice.strip()
        
        if choice == "1":
            difficulty = 30
            break
        elif choice == "2":
            difficulty = 40
            break
        elif choice == "3":
            difficulty = 50
            break
        else:
            print("Please enter 1, 2, or 3.")
    
    # Generate a new random puzzle
    print("\nGenerating puzzle...")
    initialize_game(difficulty)
    show_instructions()
    print_board()
    
    # Game loop
    while True:
        command, row, col, number = get_user_input()
        
        if command == 'quit':
            print("\nThanks for playing! Goodbye!")
            break
        
        elif command == 'help':
            show_instructions()
        
        elif command == 'show':
            print_board()
        
        elif command == 'move':
            success = place_number(row, col, number)
            
            if success:
                print_board()

                if is_board_full():
                    print("\n" + "=" * 40)
                    print("  CONGRATULATIONS! YOU SOLVED IT!")
                    print("=" * 40)
                    break

# Start the game
main()