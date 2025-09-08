"""
N-Queens and Sudoku - Constraint Satisfaction Problems
=====================================================

This module demonstrates advanced backtracking algorithms for solving
constraint satisfaction problems like N-Queens and Sudoku. These problems
showcase complex state management and efficient pruning techniques.

Key Concepts:
- Constraint checking and propagation
- Efficient state representation
- Advanced pruning techniques
- Conflict detection and resolution
"""

from typing import List, Set, Tuple, Optional
import copy


def solve_n_queens(n: int) -> List[List[str]]:
    """
    Solve the N-Queens problem using backtracking.
    
    Time Complexity: O(N!) - exponential with heavy pruning
    Space Complexity: O(N) for recursion stack and state
    
    Args:
        n: Size of chessboard (n x n)
        
    Returns:
        List of all possible solutions as string boards
        
    Examples:
        >>> solutions = solve_n_queens(4)
        >>> len(solutions)
        2
    """
    def is_safe(board: List[List[str]], row: int, col: int) -> bool:
        """Check if placing queen at (row, col) is safe."""
        # Check column
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        
        # Check upper-left diagonal
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == 'Q':
                return False
            i -= 1
            j -= 1
        
        # Check upper-right diagonal
        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j] == 'Q':
                return False
            i -= 1
            j += 1
        
        return True
    
    def backtrack(board: List[List[str]], row: int):
        if row == n:
            # Convert board to required format
            solution = [''.join(row) for row in board]
            solutions.append(solution)
            return
        
        for col in range(n):
            if is_safe(board, row, col):
                board[row][col] = 'Q'
                backtrack(board, row + 1)
                board[row][col] = '.'
    
    solutions = []
    board = [['.' for _ in range(n)] for _ in range(n)]
    backtrack(board, 0)
    return solutions


def solve_n_queens_optimized(n: int) -> List[List[str]]:
    """
    Optimized N-Queens solution using sets for O(1) conflict checking.
    
    Time Complexity: O(N!) with better pruning
    Space Complexity: O(N)
    """
    def backtrack(row: int, cols: Set[int], diag1: Set[int], diag2: Set[int], board: List[str]):
        if row == n:
            solutions.append(board[:])
            return
        
        for col in range(n):
            # Check conflicts using sets
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            
            # Place queen
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            board.append('.' * col + 'Q' + '.' * (n - col - 1))
            
            # Recurse
            backtrack(row + 1, cols, diag1, diag2, board)
            
            # Backtrack
            board.pop()
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
    
    solutions = []
    backtrack(0, set(), set(), set(), [])
    return solutions


def count_n_queens(n: int) -> int:
    """
    Count the number of solutions to N-Queens problem.
    
    Time Complexity: O(N!)
    Space Complexity: O(N)
    """
    def backtrack(row: int, cols: Set[int], diag1: Set[int], diag2: Set[int]) -> int:
        if row == n:
            return 1
        
        count = 0
        for col in range(n):
            if col not in cols and (row - col) not in diag1 and (row + col) not in diag2:
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)
                
                count += backtrack(row + 1, cols, diag1, diag2)
                
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)
        
        return count
    
    return backtrack(0, set(), set(), set())


def solve_sudoku(board: List[List[str]]) -> bool:
    """
    Solve a Sudoku puzzle using backtracking.
    
    Time Complexity: O(9^(empty_cells)) in worst case
    Space Complexity: O(1) - modifies board in-place
    
    Args:
        board: 9x9 board with '.' for empty cells
        
    Returns:
        True if solvable (board modified in-place), False otherwise
        
    Examples:
        >>> board = [["5","3",".",".","7",".",".",".","."], ...]
        >>> solve_sudoku(board)
        True
    """
    def is_valid(board: List[List[str]], row: int, col: int, num: str) -> bool:
        """Check if placing num at (row, col) is valid."""
        # Check row
        for j in range(9):
            if board[row][j] == num:
                return False
        
        # Check column
        for i in range(9):
            if board[i][col] == num:
                return False
        
        # Check 3x3 box
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                if board[i][j] == num:
                    return False
        
        return True
    
    def backtrack() -> bool:
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    for num in '123456789':
                        if is_valid(board, i, j, num):
                            board[i][j] = num
                            
                            if backtrack():
                                return True
                            
                            board[i][j] = '.'  # Backtrack
                    
                    return False  # No valid number found
        
        return True  # All cells filled
    
    return backtrack()


def solve_sudoku_optimized(board: List[List[str]]) -> bool:
    """
    Optimized Sudoku solver using constraint propagation.
    
    Time Complexity: Better than basic version due to pruning
    Space Complexity: O(1)
    """
    def get_candidates(row: int, col: int) -> Set[str]:
        """Get possible values for cell at (row, col)."""
        if board[row][col] != '.':
            return set()
        
        used = set()
        
        # Check row and column
        for i in range(9):
            used.add(board[row][i])
            used.add(board[i][col])
        
        # Check 3x3 box
        start_row, start_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(start_row, start_row + 3):
            for j in range(start_col, start_col + 3):
                used.add(board[i][j])
        
        return set('123456789') - used
    
    def find_best_cell() -> Optional[Tuple[int, int]]:
        """Find empty cell with fewest possibilities (MRV heuristic)."""
        min_candidates = 10
        best_cell = None
        
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    candidates = get_candidates(i, j)
                    if len(candidates) < min_candidates:
                        min_candidates = len(candidates)
                        best_cell = (i, j)
                        if min_candidates == 0:
                            return best_cell
        
        return best_cell
    
    def backtrack() -> bool:
        cell = find_best_cell()
        if cell is None:
            return True  # All cells filled
        
        row, col = cell
        candidates = get_candidates(row, col)
        
        if not candidates:
            return False  # No valid candidates
        
        for num in candidates:
            board[row][col] = num
            
            if backtrack():
                return True
            
            board[row][col] = '.'
        
        return False
    
    return backtrack()


def is_valid_sudoku(board: List[List[str]]) -> bool:
    """
    Check if a Sudoku board is valid (not necessarily solvable).
    
    Time Complexity: O(1) - fixed 9x9 board
    Space Complexity: O(1)
    
    Args:
        board: 9x9 board to validate
        
    Returns:
        True if valid, False otherwise
    """
    # Check rows
    for row in board:
        seen = set()
        for cell in row:
            if cell != '.' and cell in seen:
                return False
            seen.add(cell)
    
    # Check columns
    for col in range(9):
        seen = set()
        for row in range(9):
            cell = board[row][col]
            if cell != '.' and cell in seen:
                return False
            seen.add(cell)
    
    # Check 3x3 boxes
    for box_row in range(3):
        for box_col in range(3):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = box_row * 3 + i
                    col = box_col * 3 + j
                    cell = board[row][col]
                    if cell != '.' and cell in seen:
                        return False
                    seen.add(cell)
    
    return True


def solve_word_search(board: List[List[str]], word: str) -> bool:
    """
    Find if word exists in board using backtracking.
    
    Time Complexity: O(M * N * 4^L) where M,N are board dimensions, L is word length
    Space Complexity: O(L) for recursion stack
    
    Args:
        board: 2D character board
        word: Word to search for
        
    Returns:
        True if word exists in board
    """
    if not board or not board[0] or not word:
        return False
    
    rows, cols = len(board), len(board[0])
    
    def dfs(row: int, col: int, index: int) -> bool:
        # Base case: found the word
        if index == len(word):
            return True
        
        # Boundary and character check
        if (row < 0 or row >= rows or col < 0 or col >= cols or 
            board[row][col] != word[index]):
            return False
        
        # Mark cell as visited
        temp = board[row][col]
        board[row][col] = '#'
        
        # Explore all 4 directions
        found = (dfs(row + 1, col, index + 1) or
                dfs(row - 1, col, index + 1) or
                dfs(row, col + 1, index + 1) or
                dfs(row, col - 1, index + 1))
        
        # Backtrack: restore cell value
        board[row][col] = temp
        
        return found
    
    # Try starting from each cell
    for i in range(rows):
        for j in range(cols):
            if dfs(i, j, 0):
                return True
    
    return False


def solve_knight_tour(n: int) -> Optional[List[List[int]]]:
    """
    Solve Knight's Tour problem using backtracking with Warnsdorff's heuristic.
    
    Time Complexity: O(8^(n²)) without heuristics, much better with them
    Space Complexity: O(n²)
    
    Args:
        n: Size of chessboard (n x n)
        
    Returns:
        Board with move numbers if solvable, None otherwise
    """
    # Knight moves
    moves = [(2, 1), (1, 2), (-1, 2), (-2, 1),
             (-2, -1), (-1, -2), (1, -2), (2, -1)]
    
    def is_valid(x: int, y: int, board: List[List[int]]) -> bool:
        return 0 <= x < n and 0 <= y < n and board[x][y] == -1
    
    def get_degree(x: int, y: int, board: List[List[int]]) -> int:
        """Count number of valid moves from position (x, y)."""
        count = 0
        for dx, dy in moves:
            if is_valid(x + dx, y + dy, board):
                count += 1
        return count
    
    def backtrack(x: int, y: int, move_count: int, board: List[List[int]]) -> bool:
        # Mark current position
        board[x][y] = move_count
        
        # Base case: all squares visited
        if move_count == n * n:
            return True
        
        # Get all possible next moves
        next_moves = []
        for dx, dy in moves:
            next_x, next_y = x + dx, y + dy
            if is_valid(next_x, next_y, board):
                degree = get_degree(next_x, next_y, board)
                next_moves.append((degree, next_x, next_y))
        
        # Sort by degree (Warnsdorff's heuristic: choose move with fewest onward moves)
        next_moves.sort()
        
        # Try each move
        for _, next_x, next_y in next_moves:
            if backtrack(next_x, next_y, move_count + 1, board):
                return True
        
        # Backtrack
        board[x][y] = -1
        return False
    
    # Initialize board
    board = [[-1 for _ in range(n)] for _ in range(n)]
    
    # Try starting from position (0, 0)
    if backtrack(0, 0, 1, board):
        return board
    else:
        return None


# Test functions
def test_constraint_satisfaction():
    """Test all constraint satisfaction problem functions."""
    print("Testing Constraint Satisfaction Problems")
    print("=" * 50)
    
    # Test N-Queens
    solutions_4 = solve_n_queens(4)
    print(f"4-Queens solutions: {len(solutions_4)}")
    assert len(solutions_4) == 2
    
    # Test N-Queens count
    count_8 = count_n_queens(8)
    print(f"8-Queens solution count: {count_8}")
    assert count_8 == 92  # Known result for 8-Queens
    
    # Test simple Sudoku
    board = [
        ["5","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ]
    
    # Make a copy for testing
    test_board = copy.deepcopy(board)
    solved = solve_sudoku(test_board)
    print(f"Sudoku solvable: {solved}")
    assert solved == True
    
    # Test Sudoku validation
    valid = is_valid_sudoku(board)
    print(f"Original Sudoku valid: {valid}")
    assert valid == True
    
    # Test word search
    word_board = [
        ['A','B','C','E'],
        ['S','F','C','S'],
        ['A','D','E','E']
    ]
    exists = solve_word_search(copy.deepcopy(word_board), "ABCCED")
    print(f"Word 'ABCCED' exists in board: {exists}")
    assert exists == True
    
    # Test Knight's Tour for small board
    tour_result = solve_knight_tour(5)
    tour_solved = tour_result is not None
    print(f"5x5 Knight's Tour solvable: {tour_solved}")
    # Knight's tour for 5x5 is solvable
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_constraint_satisfaction()