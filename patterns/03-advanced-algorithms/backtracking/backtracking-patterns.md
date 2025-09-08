# Backtracking Patterns

## Recognition Triggers
- Generate all possible solutions (permutations, combinations, subsets)
- Decision problems with multiple choices at each step
- Problems with constraints that require exploring and abandoning paths
- "Find all ways to..." or "Generate all possible..."
- Need to build solutions incrementally and undo choices
- Combinatorial optimization problems

## Core Concept
- Systematically explore all possible solutions by making choices and undoing them
- Key insight: Build solutions incrementally, backtrack when constraints are violated
- Template: Choose → Explore → Unchoose (backtrack)

## Time & Space Complexity
- **Time**: Varies widely - O(2^n) for subsets, O(n!) for permutations
- **Space**: O(depth of recursion) for call stack, plus space for storing solutions

## Implementation Template
```python
def generate_subsets(nums):
    """Generate all possible subsets"""
    result = []
    current_subset = []
    
    def backtrack(index):
        # Base case: processed all elements
        if index == len(nums):
            result.append(current_subset[:])  # Make a copy
            return
        
        # Choice 1: Don't include current element
        backtrack(index + 1)
        
        # Choice 2: Include current element
        current_subset.append(nums[index])
        backtrack(index + 1)
        current_subset.pop()  # Backtrack
    
    backtrack(0)
    return result

def generate_permutations(nums):
    """Generate all permutations of nums"""
    result = []
    current_permutation = []
    used = [False] * len(nums)
    
    def backtrack():
        # Base case: permutation is complete
        if len(current_permutation) == len(nums):
            result.append(current_permutation[:])
            return
        
        # Try each unused number
        for i in range(len(nums)):
            if used[i]:
                continue
            
            # Choose
            current_permutation.append(nums[i])
            used[i] = True
            
            # Explore
            backtrack()
            
            # Unchoose (backtrack)
            current_permutation.pop()
            used[i] = False
    
    backtrack()
    return result

def generate_combinations(n, k):
    """Generate all combinations of k numbers from 1 to n"""
    result = []
    current_combination = []
    
    def backtrack(start):
        # Base case: combination is complete
        if len(current_combination) == k:
            result.append(current_combination[:])
            return
        
        # Try numbers from start to n
        for i in range(start, n + 1):
            # Choose
            current_combination.append(i)
            
            # Explore (start from i+1 to avoid duplicates)
            backtrack(i + 1)
            
            # Unchoose
            current_combination.pop()
    
    backtrack(1)
    return result

def solve_n_queens(n):
    """Solve N-Queens problem"""
    result = []
    board = ['.' * n for _ in range(n)]
    
    def is_safe(row, col):
        # Check column
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        
        # Check diagonals
        for i, j in zip(range(row-1, -1, -1), range(col-1, -1, -1)):
            if board[i][j] == 'Q':
                return False
        
        for i, j in zip(range(row-1, -1, -1), range(col+1, n)):
            if board[i][j] == 'Q':
                return False
        
        return True
    
    def backtrack(row):
        # Base case: all queens placed
        if row == n:
            result.append(board[:])
            return
        
        # Try placing queen in each column
        for col in range(n):
            if is_safe(row, col):
                # Choose
                board[row] = board[row][:col] + 'Q' + board[row][col+1:]
                
                # Explore
                backtrack(row + 1)
                
                # Unchoose
                board[row] = board[row][:col] + '.' + board[row][col+1:]
    
    backtrack(0)
    return result

def word_search(board, word):
    """Search for word in 2D board"""
    def backtrack(row, col, index):
        # Base case: found the word
        if index == len(word):
            return True
        
        # Check bounds and character match
        if (row < 0 or row >= len(board) or 
            col < 0 or col >= len(board[0]) or 
            board[row][col] != word[index]):
            return False
        
        # Choose (mark as visited)
        temp = board[row][col]
        board[row][col] = '#'
        
        # Explore all 4 directions
        found = (backtrack(row + 1, col, index + 1) or
                backtrack(row - 1, col, index + 1) or
                backtrack(row, col + 1, index + 1) or
                backtrack(row, col - 1, index + 1))
        
        # Unchoose (restore original character)
        board[row][col] = temp
        
        return found
    
    for i in range(len(board)):
        for j in range(len(board[0])):
            if backtrack(i, j, 0):
                return True
    return False
```

## Common Variations
1. **Subset Generation**: Include/exclude each element
2. **Permutation Generation**: Arrange elements in all possible orders
3. **Combination Generation**: Choose k elements from n elements
4. **Constraint Satisfaction**: N-Queens, Sudoku solving
5. **Path Finding**: Find all paths in a grid/graph with constraints
6. **Partition Problems**: Split array/string into valid parts

## Example Problems
- **LeetCode 78**: Subsets
- **LeetCode 46**: Permutations
- **LeetCode 77**: Combinations
- **LeetCode 51**: N-Queens
- **LeetCode 79**: Word Search
- **LeetCode 39**: Combination Sum
- **LeetCode 22**: Generate Parentheses
- **LeetCode 17**: Letter Combinations of a Phone Number
- **LeetCode 131**: Palindrome Partitioning
- **LeetCode 90**: Subsets II (with duplicates)