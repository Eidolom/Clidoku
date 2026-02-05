# CLI Sudoku Game in Python

import random

board = []
for i in range(9):
    row = []
    for j in range(9):
        row.append(0)
    board.append(row)

original_board = []
for i in range(9):
    row = []
    for j in range(9):
        row.append(0)
    original_board.append(row)

def is_valid(grid, row, col, number):
    for j in range(9):
        if grid[row][j] == number:
            return False
    
    for i in range(9):
        if grid[i][col] == number:
            return False
    
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for i in range(3):
        for j in range(3):
            if grid[box_row + i][box_col + j] == number:
                return False
    
    return True

def fill_board(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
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

def generate_puzzle(difficulty):
    grid = []
    for i in range(9):
        row = []
        for j in range(9):
            row.append(0)
        grid.append(row)

    fill_board(grid)
   
    positions = []
    for i in range(9):
        for j in range(9):
            positions.append([i, j])
    random.shuffle(positions)
   
    for k in range(difficulty):
        row = positions[k][0]
        col = positions[k][1]
        grid[row][col] = 0
    
    return grid

def initialize_game(difficulty):
    puzzle = generate_puzzle(difficulty)
    
    for i in range(9):
        for j in range(9):
            board[i][j] = puzzle[i][j]
            original_board[i][j] = puzzle[i][j]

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

def is_board_full():
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return False
    return True

def place_number(row, col, number):
    if original_board[row][col] != 0:
        print("Error: This cell is fixed and cannot be changed!")
        return False

    if number != 0:
        if not is_valid(board, row, col, number):
            print("Error: Invalid move! The number conflicts with row, column, or 3x3 box.")
            return False
    
    board[row][col] = number
    return True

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

def get_user_input():
    user_input = input("\nEnter your move (row col number) or command: ")
    user_input = user_input.strip()
    
    if user_input.lower() == 'q':
        return 'quit', 0, 0, 0
    elif user_input.lower() == 'h':
        return 'help', 0, 0, 0
    elif user_input.lower() == 's':
        return 'show', 0, 0, 0
 
    parts = user_input.split()
    
    if len(parts) != 3:
        print("Error: Please enter 3 numbers (row column number) or a command (q/h/s)")
        return 'error', 0, 0, 0
 
    try:
        row = int(parts[0])
        col = int(parts[1])
        number = int(parts[2])
    except:
        print("Error: Please enter valid numbers!")
        return 'error', 0, 0, 0

    if row < 1 or row > 9:
        print("Error: Row must be between 1 and 9!")
        return 'error', 0, 0, 0
    
    if col < 1 or col > 9:
        print("Error: Column must be between 1 and 9!")
        return 'error', 0, 0, 0
    
    if number < 0 or number > 9:
        print("Error: Number must be between 0 and 9 (0 to clear)!")
        return 'error', 0, 0, 0
 
    return 'move', row - 1, col - 1, number

def main():
    print("\n" + "=" * 40)
    print("       WELCOME TO CLIDOKU!")
    print("=" * 40)
   
    print("\nChoose difficulty:")
    print("  1 = Easy")
    print("  2 = Medium")
    print("  3 = Hard")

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
  
    print("\nGenerating puzzle...")
    initialize_game(difficulty)
    show_instructions()
    print_board()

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

main()
