# Queue Patterns

## Recognition Triggers
- Problems involving level-order processing (BFS, tree levels)
- First-In-First-Out (FIFO) processing requirements
- Scheduling or task processing in order
- Sliding window problems with ordered processing
- Problems requiring breadth-first exploration
- Stream processing or buffering scenarios
- Round-robin or fair scheduling problems

## Core Concept
- FIFO data structure - first element added is first to be removed
- Key insight: Queue maintains order of arrival and processes elements sequentially
- Perfect for breadth-first traversal and level-by-level processing

## Time & Space Complexity
- **Time**: O(1) for enqueue, dequeue operations
- **Space**: O(n) for storing elements

## Implementation Template
```python
from collections import deque

def level_order_traversal_tree(root):
    """Level-order traversal using queue"""
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level_size = len(queue)
        current_level = []
        
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(current_level)
    
    return result

def bfs_graph_traversal(graph, start):
    """Breadth-First Search using queue"""
    visited = set()
    queue = deque([start])
    result = []
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return result

def shortest_path_unweighted(graph, start, target):
    """Shortest path in unweighted graph using BFS"""
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        node, path = queue.popleft()
        
        if node == target:
            return path
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return []  # No path found

def rotting_oranges(grid):
    """Minimum time for all oranges to rot using multi-source BFS"""
    if not grid:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh_count = 0
    
    # Find all rotten oranges and count fresh ones
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 2:
                queue.append((i, j, 0))  # (row, col, time)
            elif grid[i][j] == 1:
                fresh_count += 1
    
    if fresh_count == 0:
        return 0
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    max_time = 0
    
    while queue:
        row, col, time = queue.popleft()
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            
            if (0 <= new_row < rows and 0 <= new_col < cols and 
                grid[new_row][new_col] == 1):
                
                grid[new_row][new_col] = 2
                fresh_count -= 1
                queue.append((new_row, new_col, time + 1))
                max_time = max(max_time, time + 1)
    
    return max_time if fresh_count == 0 else -1

class MovingAverage:
    """Moving average using queue"""
    
    def __init__(self, size):
        self.size = size
        self.queue = deque()
        self.sum = 0
    
    def next(self, val):
        self.queue.append(val)
        self.sum += val
        
        if len(self.queue) > self.size:
            removed = self.queue.popleft()
            self.sum -= removed
        
        return self.sum / len(self.queue)

def open_the_lock(deadends, target):
    """Minimum turns to open lock using BFS"""
    deadend_set = set(deadends)
    
    if "0000" in deadend_set:
        return -1
    
    queue = deque([("0000", 0)])
    visited = {"0000"}
    
    def get_neighbors(node):
        neighbors = []
        for i in range(4):
            digit = int(node[i])
            
            # Turn up
            new_digit = (digit + 1) % 10
            neighbors.append(node[:i] + str(new_digit) + node[i+1:])
            
            # Turn down
            new_digit = (digit - 1) % 10
            neighbors.append(node[:i] + str(new_digit) + node[i+1:])
        
        return neighbors
    
    while queue:
        node, turns = queue.popleft()
        
        if node == target:
            return turns
        
        for neighbor in get_neighbors(node):
            if neighbor not in visited and neighbor not in deadend_set:
                visited.add(neighbor)
                queue.append((neighbor, turns + 1))
    
    return -1

class RecentCounter:
    """Count recent requests in time window"""
    
    def __init__(self):
        self.requests = deque()
    
    def ping(self, t):
        self.requests.append(t)
        
        # Remove requests older than 3000ms
        while self.requests and self.requests[0] < t - 3000:
            self.requests.popleft()
        
        return len(self.requests)

def walls_and_gates(rooms):
    """Fill rooms with distance to nearest gate using multi-source BFS"""
    if not rooms:
        return
    
    rows, cols = len(rooms), len(rooms[0])
    queue = deque()
    
    # Find all gates
    for i in range(rows):
        for j in range(cols):
            if rooms[i][j] == 0:
                queue.append((i, j))
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while queue:
        row, col = queue.popleft()
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            
            if (0 <= new_row < rows and 0 <= new_col < cols and 
                rooms[new_row][new_col] == 2147483647):  # Empty room
                
                rooms[new_row][new_col] = rooms[row][col] + 1
                queue.append((new_row, new_col))

def word_ladder_length(begin_word, end_word, word_list):
    """Shortest transformation sequence using BFS"""
    word_set = set(word_list)
    
    if end_word not in word_set:
        return 0
    
    queue = deque([(begin_word, 1)])
    visited = {begin_word}
    
    while queue:
        word, length = queue.popleft()
        
        if word == end_word:
            return length
        
        # Try all possible one-letter changes
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                
                if new_word in word_set and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, length + 1))
    
    return 0

class HitCounter:
    """Count hits in the last 5 minutes using queue"""
    
    def __init__(self):
        self.hits = deque()
    
    def hit(self, timestamp):
        self.hits.append(timestamp)
    
    def getHits(self, timestamp):
        # Remove hits older than 5 minutes (300 seconds)
        while self.hits and self.hits[0] <= timestamp - 300:
            self.hits.popleft()
        
        return len(self.hits)

def perfect_squares(n):
    """Minimum perfect squares that sum to n using BFS"""
    import math
    
    queue = deque([(n, 0)])
    visited = {n}
    
    while queue:
        remainder, steps = queue.popleft()
        
        if remainder == 0:
            return steps
        
        # Try all perfect squares less than remainder
        for i in range(1, int(math.sqrt(remainder)) + 1):
            square = i * i
            new_remainder = remainder - square
            
            if new_remainder not in visited:
                visited.add(new_remainder)
                queue.append((new_remainder, steps + 1))
    
    return -1

class CircularQueue:
    """Implementation of circular queue"""
    
    def __init__(self, k):
        self.queue = [0] * k
        self.head = 0
        self.tail = -1
        self.size = 0
        self.capacity = k
    
    def enQueue(self, value):
        if self.isFull():
            return False
        
        self.tail = (self.tail + 1) % self.capacity
        self.queue[self.tail] = value
        self.size += 1
        return True
    
    def deQueue(self):
        if self.isEmpty():
            return False
        
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return True
    
    def Front(self):
        if self.isEmpty():
            return -1
        return self.queue[self.head]
    
    def Rear(self):
        if self.isEmpty():
            return -1
        return self.queue[self.tail]
    
    def isEmpty(self):
        return self.size == 0
    
    def isFull(self):
        return self.size == self.capacity

def task_scheduler_with_queue(tasks, n):
    """Task scheduling with cooldown using queue"""
    from collections import Counter
    
    task_count = Counter(tasks)
    queue = deque()
    time = 0
    
    # Convert to max heap (use negative values)
    import heapq
    max_heap = [-count for count in task_count.values()]
    heapq.heapify(max_heap)
    
    while max_heap or queue:
        time += 1
        
        if max_heap:
            count = heapq.heappop(max_heap)
            if count < -1:
                # Task has remaining executions, add to queue with time
                queue.append((count + 1, time + n))
        
        # Check if any task can be moved from queue to heap
        if queue and queue[0][1] == time:
            heapq.heappush(max_heap, queue.popleft()[0])
    
    return time
```

## Common Variations
1. **Level-order Processing**: Tree/graph traversal level by level
2. **Multi-source BFS**: Start from multiple points simultaneously
3. **Sliding Window**: Maintain elements in a time/size window
4. **Shortest Path**: BFS for unweighted graphs
5. **Task Scheduling**: Process tasks in FIFO order with constraints
6. **Stream Processing**: Handle continuous data with buffering

## Example Problems
- **LeetCode 102**: Binary Tree Level Order Traversal
- **LeetCode 994**: Rotting Oranges
- **LeetCode 752**: Open the Lock
- **LeetCode 933**: Number of Recent Calls
- **LeetCode 286**: Walls and Gates
- **LeetCode 127**: Word Ladder
- **LeetCode 362**: Design Hit Counter
- **LeetCode 279**: Perfect Squares
- **LeetCode 622**: Design Circular Queue
- **LeetCode 346**: Moving Average from Data Stream