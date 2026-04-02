import random

def generate_full_board():
    """Generates a full valid Sudoku board using backtracking."""
    board = [[0 for _ in range(9)] for _ in range(9)]
    solve_board(board)
    return board

def solve_board(board):
    """Backtracking Sudoku solver used for generating a full board."""
    empty = find_empty(board)
    if not empty:
        return True
    row, col = empty

    nums = list(range(1, 10))
    random.shuffle(nums)

    for num in nums:
        if valid(board, num, (row, col)):
            board[row][col] = num

            if solve_board(board):
                return True

            board[row][col] = 0

    return False

def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return (r, c)
    return None

def valid(board, num, pos):
    row, col = pos

    # Check row
    if num in board[row]:
        return False

    # Check column
    if num in [board[r][col] for r in range(9)]:
        return False

    # Check 3x3 box
    box_x = col // 3
    box_y = row // 3

    for r in range(box_y * 3, box_y * 3 + 3):
        for c in range(box_x * 3, box_x * 3 + 3):
            if board[r][c] == num:
                return False

    return True

def remove_numbers(board, difficulty="medium"):
    """Removes numbers from the full board to create a puzzle."""

    difficulty_levels = {
        "easy": 35,
        "medium": 45,
        "hard": 55
    }

    remove_count = difficulty_levels.get(difficulty, 45)

    puzzle = [row[:] for row in board]

    attempts = remove_count
    while attempts > 0:
        row = random.randint(0, 8)
        col = random.randint(0, 8)

        if puzzle[row][col] != 0:
            puzzle[row][col] = 0
            attempts -= 1

    return puzzle

def generate_puzzle(difficulty="medium"):
    full = generate_full_board()
    puzzle = remove_numbers(full, difficulty)
    # Flatten to 81 array for frontend
    flat_puzzle = [num for row in puzzle for num in row]
    return flat_puzzle

def solve_puzzle(puzzle):
    """Solve a puzzle received from frontend (1D list)."""

    # Convert 1D → 2D
    board = [puzzle[i*9:(i+1)*9] for i in range(9)]

    # Solve
    if solve_board(board):
        # Convert 2D → 1D
        flat = [num for row in board for num in row]
        return flat
    else:
        return None  # Unsolvable puzzle

def find_conflicts(puzzle):
    """
    Takes a 1D puzzle list of 81 integers.
    Returns list of indices that violate Sudoku rules.
    """
    conflicts = set()

    # Convert 1D → 2D board
    board = [puzzle[i*9:(i+1)*9] for i in range(9)]

    for row in range(9):
        for col in range(9):
            num = board[row][col]
            if num == 0:
                continue  # empty cells are allowed

            # Row check
            for c in range(9):
                if c != col and board[row][c] == num:
                    conflicts.add(row * 9 + col)

            # Column check
            for r in range(9):
                if r != row and board[r][col] == num:
                    conflicts.add(row * 9 + col)

            # Box check
            box_r = (row // 3) * 3
            box_c = (col // 3) * 3

            for r in range(box_r, box_r + 3):
                for c in range(box_c, box_c + 3):
                    if (r != row or c != col) and board[r][c] == num:
                        conflicts.add(row * 9 + col)

    return list(conflicts)
