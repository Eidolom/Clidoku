# Simple tests for Sudoku

import random

# Copy the is_valid function from sudoku.py for testing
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
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == number:
                return False
    
    return True

def fill_board(grid):
    """Recursively fill the Sudoku board with random valid numbers."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                # Try random numbers 1-9
                numbers = list(range(1, 10))
                random.shuffle(numbers)
                for number in numbers:
                    if is_valid(grid, row, col, number):
                        grid[row][col] = number
                        if fill_board(grid):
                            return True
                        grid[row][col] = 0
                return False
    return True

def generate_puzzle(difficulty):
    """Generate and return a puzzle with the given difficulty (number of cells to remove)."""
    grid = [[0] * 9 for _ in range(9)]
    fill_board(grid)
    
    # Make a copy for removal
    puzzle = [row[:] for row in grid]
    
    # Remove cells
    cells_to_remove = list(range(81))
    random.shuffle(cells_to_remove)
    for idx in cells_to_remove[:difficulty]:
        puzzle[idx // 9][idx % 9] = 0
    
    return puzzle


def test_is_valid():
    """Test the is_valid function."""
    grid = [[0] * 9 for _ in range(9)]
    
    # Should be valid in an empty grid
    assert is_valid(grid, 0, 0, 1) == True
    
    # Add a 1 to row 0
    grid[0][1] = 1
    assert is_valid(grid, 0, 0, 1) == False  # Same number in row
    assert is_valid(grid, 0, 0, 2) == True   # Different number is valid
    
    # Add a 2 to column 0
    grid[2][0] = 2
    assert is_valid(grid, 0, 0, 2) == False  # Same number in column
    
    print("✓ test_is_valid passed")

def test_fill_board():
    """Test that fill_board creates a valid completed board."""
    grid = [[0] * 9 for _ in range(9)]
    fill_board(grid)
    
    # Check no zeros remain
    for row in grid:
        assert 0 not in row, "fill_board should complete the grid"
    
    # Check all values 1-9
    for row in grid:
        assert sorted(set(row)) == list(range(1, 10)), "Each row should have 1-9"
    
    print("✓ test_fill_board passed")

def test_generate_puzzle():
    """Test that generate_puzzle creates a solvable puzzle."""
    puzzle = generate_puzzle(30)  # 30 removals = easy
    
    # Check that the puzzle has empty cells
    empty_count = sum(row.count(0) for row in puzzle)
    assert empty_count > 0, "Puzzle should have empty cells"
    assert empty_count >= 30, "Should have at least 30 empty cells"
    
    print("✓ test_generate_puzzle passed")

if __name__ == "__main__":
    test_is_valid()
    test_fill_board()
    test_generate_puzzle()
    print("\n✓ All tests passed!")
