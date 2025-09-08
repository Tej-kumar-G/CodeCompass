from collections import deque


def num_islands_dfs(grid):
    """
    Count number of islands in a 2D grid using DFS.
    
    Args:
        grid: List[List[str]] - 2D grid where '1' is land, '0' is water
    
    Returns:
        int: Number of islands
    
    Time Complexity: O(m * n) where m is rows, n is columns
    Space Complexity: O(m * n) in worst case for recursion stack
    """
    if not grid or not grid[0]:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = set()
    
    def dfs(r, c):
        # Base case: out of bounds or water or already visited
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            grid[r][c] == '0' or (r, c) in visited):
            return
        
        visited.add((r, c))
        
        # Visit all 4 directions
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for dr, dc in directions:
            dfs(r + dr, c + dc)
    
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                dfs(r, c)
                islands += 1
    
    return islands


def num_islands_bfs(grid):
    """
    Count number of islands in a 2D grid using BFS.
    
    Args:
        grid: List[List[str]] - 2D grid where '1' is land, '0' is water
    
    Returns:
        int: Number of islands
    
    Time Complexity: O(m * n)
    Space Complexity: O(min(m, n)) for queue
    """
    if not grid or not grid[0]:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = set()
    
    def bfs(start_r, start_c):
        queue = deque([(start_r, start_c)])
        visited.add((start_r, start_c))
        
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols and 
                    grid[nr][nc] == '1' and (nr, nc) not in visited):
                    visited.add((nr, nc))
                    queue.append((nr, nc))
    
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                bfs(r, c)
                islands += 1
    
    return islands


def shortest_path_binary_matrix(grid):
    """
    Find shortest path from top-left to bottom-right in binary matrix.
    
    Args:
        grid: List[List[int]] - Binary matrix where 0 is open, 1 is blocked
    
    Returns:
        int: Length of shortest clear path, -1 if no path exists
    
    Time Complexity: O(n²) where n is the side length
    Space Complexity: O(n²)
    """
    n = len(grid)
    if grid[0][0] == 1 or grid[n-1][n-1] == 1:
        return -1
    
    if n == 1:
        return 1
    
    queue = deque([(0, 0, 1)])  # (row, col, path_length)
    visited = {(0, 0)}
    
    # 8 directions (including diagonals)
    directions = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0), (1,1)]
    
    while queue:
        r, c, path_len = queue.popleft()
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if nr == n-1 and nc == n-1:
                return path_len + 1
            
            if (0 <= nr < n and 0 <= nc < n and 
                grid[nr][nc] == 0 and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append((nr, nc, path_len + 1))
    
    return -1


def walls_and_gates(rooms):
    """
    Fill rooms with distance to nearest gate using multi-source BFS.
    
    Args:
        rooms: List[List[int]] - 2D array where:
            -1: wall, 0: gate, INF: empty room
    
    Returns:
        None: Modifies rooms in-place
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    if not rooms or not rooms[0]:
        return
    
    INF = 2147483647
    rows, cols = len(rooms), len(rooms[0])
    queue = deque()
    
    # Add all gates to queue
    for r in range(rows):
        for c in range(cols):
            if rooms[r][c] == 0:
                queue.append((r, c))
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while queue:
        r, c = queue.popleft()
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            if (0 <= nr < rows and 0 <= nc < cols and 
                rooms[nr][nc] == INF):
                rooms[nr][nc] = rooms[r][c] + 1
                queue.append((nr, nc))


def surrounded_regions(board):
    """
    Capture regions surrounded by 'X' by flipping 'O' to 'X'.
    
    Args:
        board: List[List[str]] - 2D board with 'X' and 'O'
    
    Returns:
        None: Modifies board in-place
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n) for recursion/queue
    """
    if not board or not board[0]:
        return
    
    rows, cols = len(board), len(board[0])
    
    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            board[r][c] != 'O'):
            return
        
        board[r][c] = 'T'  # Mark as temporary
        
        # Visit 4 directions
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for dr, dc in directions:
            dfs(r + dr, c + dc)
    
    # Mark all 'O's connected to border as 'T'
    for r in range(rows):
        if board[r][0] == 'O':
            dfs(r, 0)
        if board[r][cols-1] == 'O':
            dfs(r, cols-1)
    
    for c in range(cols):
        if board[0][c] == 'O':
            dfs(0, c)
        if board[rows-1][c] == 'O':
            dfs(rows-1, c)
    
    # Convert remaining 'O' to 'X' and 'T' back to 'O'
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == 'O':
                board[r][c] = 'X'
            elif board[r][c] == 'T':
                board[r][c] = 'O'


def max_area_of_island(grid):
    """
    Find the maximum area of an island in the grid.
    
    Args:
        grid: List[List[int]] - 2D grid where 1 is land, 0 is water
    
    Returns:
        int: Maximum area of any island
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n) for recursion stack
    """
    if not grid or not grid[0]:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = set()
    
    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            grid[r][c] == 0 or (r, c) in visited):
            return 0
        
        visited.add((r, c))
        area = 1
        
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for dr, dc in directions:
            area += dfs(r + dr, c + dc)
        
        return area
    
    max_area = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and (r, c) not in visited:
                area = dfs(r, c)
                max_area = max(max_area, area)
    
    return max_area


def pacific_atlantic_water_flow(heights):
    """
    Find cells where water can flow to both Pacific and Atlantic oceans.
    
    Args:
        heights: List[List[int]] - Height matrix
    
    Returns:
        List[List[int]]: Coordinates where water flows to both oceans
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    if not heights or not heights[0]:
        return []
    
    rows, cols = len(heights), len(heights[0])
    pacific_reachable = set()
    atlantic_reachable = set()
    
    def dfs(r, c, reachable, prev_height):
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            (r, c) in reachable or heights[r][c] < prev_height):
            return
        
        reachable.add((r, c))
        
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        for dr, dc in directions:
            dfs(r + dr, c + dc, reachable, heights[r][c])
    
    # DFS from Pacific borders (top and left)
    for r in range(rows):
        dfs(r, 0, pacific_reachable, heights[r][0])
        dfs(r, cols-1, atlantic_reachable, heights[r][cols-1])
    
    for c in range(cols):
        dfs(0, c, pacific_reachable, heights[0][c])
        dfs(rows-1, c, atlantic_reachable, heights[rows-1][c])
    
    # Find intersection
    result = []
    for r in range(rows):
        for c in range(cols):
            if (r, c) in pacific_reachable and (r, c) in atlantic_reachable:
                result.append([r, c])
    
    return result


def word_search(board, word):
    """
    Search for a word in 2D character board.
    
    Args:
        board: List[List[str]] - 2D character board
        word: str - Word to search for
    
    Returns:
        bool: True if word exists in board
    
    Time Complexity: O(N * 4^L) where N is cells, L is word length
    Space Complexity: O(L) for recursion stack
    """
    if not board or not board[0] or not word:
        return False
    
    rows, cols = len(board), len(board[0])
    
    def dfs(r, c, index):
        if index == len(word):
            return True
        
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            board[r][c] != word[index]):
            return False
        
        # Mark cell as visited
        temp = board[r][c]
        board[r][c] = '#'
        
        # Explore 4 directions
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        found = any(dfs(r + dr, c + dc, index + 1) for dr, dc in directions)
        
        # Restore cell
        board[r][c] = temp
        
        return found
    
    # Try starting from each cell
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == word[0] and dfs(r, c, 0):
                return True
    
    return False


if __name__ == "__main__":
    print("=== Grid Problems Tests ===")
    
    # Test number of islands
    print("1. Number of Islands:")
    grid1 = [
        ["1","1","1","1","0"],
        ["1","1","0","1","0"],
        ["1","1","0","0","0"],
        ["0","0","0","0","0"]
    ]
    
    islands_dfs = num_islands_dfs(grid1)
    print(f"Islands (DFS): {islands_dfs}")
    
    # Reset grid for BFS test
    grid1_copy = [row[:] for row in grid1]
    islands_bfs = num_islands_bfs(grid1_copy)
    print(f"Islands (BFS): {islands_bfs}")
    
    assert islands_dfs == 1
    assert islands_bfs == 1
    print("✓ Number of islands works correctly")
    
    # Test shortest path in binary matrix
    print("\n2. Shortest Path in Binary Matrix:")
    binary_grid = [
        [0,0,0],
        [1,1,0],
        [1,1,0]
    ]
    
    shortest_path = shortest_path_binary_matrix(binary_grid)
    print(f"Shortest path length: {shortest_path}")
    assert shortest_path == 4
    
    # Test with no path
    no_path_grid = [[1,0,0],[1,1,0],[1,1,0]]
    no_path = shortest_path_binary_matrix(no_path_grid)
    assert no_path == -1
    print("✓ Shortest path in binary matrix works correctly")
    
    # Test walls and gates
    print("\n3. Walls and Gates:")
    INF = 2147483647
    rooms = [
        [INF, -1, 0, INF],
        [INF, INF, INF, -1],
        [INF, -1, INF, -1],
        [0, -1, INF, INF]
    ]
    
    print("Before:")
    for row in rooms:
        print([x if x != INF else 'INF' for x in row])
    
    walls_and_gates(rooms)
    
    print("After:")
    for row in rooms:
        print([x if x != INF else 'INF' for x in row])
    
    # Check some expected values
    assert rooms[0][0] == 3
    assert rooms[1][2] == 1
    print("✓ Walls and gates works correctly")
    
    # Test surrounded regions
    print("\n4. Surrounded Regions:")
    board = [
        ["X","X","X","X"],
        ["X","O","O","X"],
        ["X","X","O","X"],
        ["X","O","X","X"]
    ]
    
    print("Before:")
    for row in board:
        print(row)
    
    surrounded_regions(board)
    
    print("After:")
    for row in board:
        print(row)
    
    # The 'O' at [1][1] and [1][2] should be captured, [3][1] should remain
    assert board[1][1] == 'X'
    assert board[1][2] == 'X'
    assert board[2][2] == 'X'
    print("✓ Surrounded regions works correctly")
    
    # Test max area of island
    print("\n5. Max Area of Island:")
    island_grid = [
        [0,0,1,0,0,0,0,1,0,0,0,0,0],
        [0,0,0,0,0,0,0,1,1,1,0,0,0],
        [0,1,1,0,1,0,0,0,0,0,0,0,0],
        [0,1,0,0,1,1,0,0,1,0,1,0,0],
        [0,1,0,0,1,1,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,1,0,0],
        [0,0,0,0,0,0,0,1,1,1,0,0,0],
        [0,0,0,0,0,0,0,1,1,0,0,0,0]
    ]
    
    max_area = max_area_of_island(island_grid)
    print(f"Max area of island: {max_area}")
    assert max_area == 6
    print("✓ Max area of island works correctly")
    
    # Test Pacific Atlantic water flow
    print("\n6. Pacific Atlantic Water Flow:")
    heights = [
        [1,2,2,3,5],
        [3,2,3,4,4],
        [2,4,5,3,1],
        [6,7,1,4,5],
        [5,1,1,2,4]
    ]
    
    flow_result = pacific_atlantic_water_flow(heights)
    print(f"Cells where water flows to both oceans: {flow_result}")
    expected_cells = [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
    
    # Convert to set for easier comparison
    flow_set = {tuple(cell) for cell in flow_result}
    expected_set = {tuple(cell) for cell in expected_cells}
    assert flow_set == expected_set
    print("✓ Pacific Atlantic water flow works correctly")
    
    # Test word search
    print("\n7. Word Search:")
    word_board = [
        ['A','B','C','E'],
        ['S','F','C','S'],
        ['A','D','E','E']
    ]
    
    word1 = "ABCCED"
    word2 = "SEE"
    word3 = "ABCB"
    
    result1 = word_search([row[:] for row in word_board], word1)
    result2 = word_search([row[:] for row in word_board], word2)
    result3 = word_search([row[:] for row in word_board], word3)
    
    print(f"Can find '{word1}': {result1}")
    print(f"Can find '{word2}': {result2}")
    print(f"Can find '{word3}': {result3}")
    
    assert result1 == True
    assert result2 == True
    assert result3 == False
    print("✓ Word search works correctly")
    
    print("\n✅ All grid problem tests passed!")