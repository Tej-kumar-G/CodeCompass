from collections import deque


def implement_stack_using_queues():
    """
    Implementation of stack using two queues.
    
    Time Complexity: O(n) for push, O(1) for pop, top, empty
    Space Complexity: O(n)
    """
    class MyStack:
        def __init__(self):
            self.q1 = deque()
            self.q2 = deque()
        
        def push(self, x):
            """Push element onto stack."""
            self.q2.append(x)
            while self.q1:
                self.q2.append(self.q1.popleft())
            self.q1, self.q2 = self.q2, self.q1
        
        def pop(self):
            """Remove and return top element."""
            return self.q1.popleft() if self.q1 else None
        
        def top(self):
            """Get top element without removing."""
            return self.q1[0] if self.q1 else None
        
        def empty(self):
            """Check if stack is empty."""
            return len(self.q1) == 0
    
    return MyStack()


def implement_queue_using_stacks():
    """
    Implementation of queue using two stacks.
    
    Time Complexity: Amortized O(1) for enqueue and dequeue
    Space Complexity: O(n)
    """
    class MyQueue:
        def __init__(self):
            self.stack1 = []  # For enqueue
            self.stack2 = []  # For dequeue
        
        def push(self, x):
            """Add element to rear of queue."""
            self.stack1.append(x)
        
        def pop(self):
            """Remove and return front element."""
            if not self.stack2:
                while self.stack1:
                    self.stack2.append(self.stack1.pop())
            return self.stack2.pop() if self.stack2 else None
        
        def peek(self):
            """Get front element without removing."""
            if not self.stack2:
                while self.stack1:
                    self.stack2.append(self.stack1.pop())
            return self.stack2[-1] if self.stack2 else None
        
        def empty(self):
            """Check if queue is empty."""
            return len(self.stack1) == 0 and len(self.stack2) == 0
    
    return MyQueue()


def sliding_window_maximum(nums, k):
    """
    Find maximum in each sliding window of size k.
    
    Args:
        nums: List[int] - Array of integers
        k: int - Window size
    
    Returns:
        List[int]: Maximum in each window
    
    Time Complexity: O(n)
    Space Complexity: O(k)
    """
    if not nums or k == 0:
        return []
    
    dq = deque()  # Stores indices
    result = []
    
    for i in range(len(nums)):
        # Remove indices outside current window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Remove indices of smaller elements (they can't be maximum)
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # Window is fully formed
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result


def first_unique_character_stream():
    """
    Find first unique character in a stream of characters.
    
    Returns:
        FirstUnique: Class that handles the stream
    
    Time Complexity: O(1) for add, O(1) for firstUnique
    Space Complexity: O(n)
    """
    class FirstUnique:
        def __init__(self):
            self.queue = deque()
            self.count = {}
        
        def add(self, ch):
            """Add character to stream."""
            self.count[ch] = self.count.get(ch, 0) + 1
            if self.count[ch] == 1:
                self.queue.append(ch)
        
        def first_unique(self):
            """Get first unique character."""
            while self.queue and self.count[self.queue[0]] > 1:
                self.queue.popleft()
            return self.queue[0] if self.queue else None
    
    return FirstUnique()


def perfect_squares_bfs(n):
    """
    Find least number of perfect squares that sum to n using BFS.
    
    Args:
        n: int - Target number
    
    Returns:
        int: Minimum number of perfect squares
    
    Time Complexity: O(n√n)
    Space Complexity: O(n)
    """
    if n <= 0:
        return 0
    
    queue = deque([(n, 0)])  # (remaining, steps)
    visited = {n}
    
    while queue:
        remaining, steps = queue.popleft()
        
        # Generate perfect squares <= remaining
        i = 1
        while i * i <= remaining:
            next_remaining = remaining - i * i
            
            if next_remaining == 0:
                return steps + 1
            
            if next_remaining not in visited:
                visited.add(next_remaining)
                queue.append((next_remaining, steps + 1))
            
            i += 1
    
    return -1  # Should never reach here


def open_the_lock(deadends, target):
    """
    Find minimum turns to reach target combination avoiding deadends.
    
    Args:
        deadends: List[str] - Forbidden combinations
        target: str - Target combination
    
    Returns:
        int: Minimum turns needed, -1 if impossible
    
    Time Complexity: O(10^4) since there are 10^4 possible combinations
    Space Complexity: O(10^4)
    """
    if "0000" in deadends:
        return -1
    
    if target == "0000":
        return 0
    
    deadend_set = set(deadends)
    queue = deque([("0000", 0)])
    visited = {"0000"}
    
    def get_neighbors(combination):
        """Get all possible next combinations."""
        neighbors = []
        for i in range(4):
            digit = int(combination[i])
            # Turn up
            new_digit = (digit + 1) % 10
            neighbors.append(combination[:i] + str(new_digit) + combination[i+1:])
            # Turn down
            new_digit = (digit - 1) % 10
            neighbors.append(combination[:i] + str(new_digit) + combination[i+1:])
        return neighbors
    
    while queue:
        current, turns = queue.popleft()
        
        for neighbor in get_neighbors(current):
            if neighbor == target:
                return turns + 1
            
            if neighbor not in visited and neighbor not in deadend_set:
                visited.add(neighbor)
                queue.append((neighbor, turns + 1))
    
    return -1


def walls_and_gates_bfs(rooms):
    """
    Fill rooms with distance to nearest gate using multi-source BFS.
    
    Args:
        rooms: List[List[int]] - 2D grid with gates (0), walls (-1), empty (INF)
    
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


def jump_game_bfs(nums):
    """
    Find minimum jumps to reach last index using BFS.
    
    Args:
        nums: List[int] - Array where nums[i] is max jump from index i
    
    Returns:
        int: Minimum jumps needed
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if len(nums) <= 1:
        return 0
    
    queue = deque([(0, 0)])  # (index, jumps)
    visited = {0}
    
    while queue:
        index, jumps = queue.popleft()
        
        # Try all possible jumps from current position
        for next_index in range(index + 1, min(index + nums[index] + 1, len(nums))):
            if next_index == len(nums) - 1:
                return jumps + 1
            
            if next_index not in visited:
                visited.add(next_index)
                queue.append((next_index, jumps + 1))
    
    return -1  # Cannot reach last index


def word_ladder_bfs(begin_word, end_word, word_list):
    """
    Find shortest transformation sequence from begin_word to end_word.
    
    Args:
        begin_word: str - Starting word
        end_word: str - Target word
        word_list: List[str] - List of valid words
    
    Returns:
        int: Length of shortest transformation sequence
    
    Time Complexity: O(M²N) where M is word length, N is word list size
    Space Complexity: O(M²N)
    """
    if end_word not in word_list:
        return 0
    
    word_set = set(word_list)
    queue = deque([(begin_word, 1)])
    
    while queue:
        word, length = queue.popleft()
        
        if word == end_word:
            return length
        
        # Try changing each character
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                if c != word[i]:
                    new_word = word[:i] + c + word[i+1:]
                    
                    if new_word in word_set:
                        word_set.remove(new_word)  # Mark as visited
                        queue.append((new_word, length + 1))
    
    return 0


def circular_queue_implementation():
    """
    Design circular queue (ring buffer).
    
    Returns:
        MyCircularQueue: Circular queue implementation
    
    Time Complexity: O(1) for all operations
    Space Complexity: O(k)
    """
    class MyCircularQueue:
        def __init__(self, k):
            self.size = k
            self.queue = [0] * k
            self.head = -1
            self.tail = -1
        
        def enqueue(self, value):
            """Insert element into circular queue."""
            if self.is_full():
                return False
            
            if self.is_empty():
                self.head = 0
            
            self.tail = (self.tail + 1) % self.size
            self.queue[self.tail] = value
            return True
        
        def dequeue(self):
            """Delete element from circular queue."""
            if self.is_empty():
                return False
            
            if self.head == self.tail:
                self.head = -1
                self.tail = -1
            else:
                self.head = (self.head + 1) % self.size
            
            return True
        
        def front(self):
            """Get front item."""
            return -1 if self.is_empty() else self.queue[self.head]
        
        def rear(self):
            """Get last item."""
            return -1 if self.is_empty() else self.queue[self.tail]
        
        def is_empty(self):
            """Check if queue is empty."""
            return self.head == -1
        
        def is_full(self):
            """Check if queue is full."""
            return ((self.tail + 1) % self.size) == self.head
    
    return MyCircularQueue


def number_of_islands_bfs(grid):
    """
    Count number of islands using BFS.
    
    Args:
        grid: List[List[str]] - 2D grid with '1' (land) and '0' (water)
    
    Returns:
        int: Number of islands
    
    Time Complexity: O(m * n)
    Space Complexity: O(min(m, n))
    """
    if not grid or not grid[0]:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    visited = set()
    islands = 0
    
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
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                bfs(r, c)
                islands += 1
    
    return islands


if __name__ == "__main__":
    print("=== Queue Problems Tests ===")
    
    # Test stack using queues
    print("1. Implement Stack Using Queues:")
    stack = implement_stack_using_queues()
    
    stack.push(1)
    stack.push(2)
    print(f"Top: {stack.top()}")  # Should be 2
    print(f"Pop: {stack.pop()}")  # Should be 2
    print(f"Empty: {stack.empty()}")  # Should be False
    
    assert stack.top() == 1
    assert stack.pop() == 1
    assert stack.empty() == True
    print("✓ Stack using queues works correctly")
    
    # Test queue using stacks
    print(f"\n2. Implement Queue Using Stacks:")
    queue = implement_queue_using_stacks()
    
    queue.push(1)
    queue.push(2)
    print(f"Peek: {queue.peek()}")  # Should be 1
    print(f"Pop: {queue.pop()}")    # Should be 1
    print(f"Empty: {queue.empty()}") # Should be False
    
    assert queue.peek() == 2
    assert queue.pop() == 2
    assert queue.empty() == True
    print("✓ Queue using stacks works correctly")
    
    # Test sliding window maximum
    print(f"\n3. Sliding Window Maximum:")
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    max_values = sliding_window_maximum(nums, k)
    print(f"Array: {nums}, k={k}")
    print(f"Sliding window maximums: {max_values}")
    assert max_values == [3, 3, 5, 5, 6, 7]
    print("✓ Sliding window maximum works correctly")
    
    # Test first unique character stream
    print(f"\n4. First Unique Character Stream:")
    stream = first_unique_character_stream()
    
    chars = ['a', 'b', 'c', 'a', 'b']
    expected = ['a', 'a', 'a', 'b', 'c']
    
    for i, char in enumerate(chars):
        stream.add(char)
        result = stream.first_unique()
        print(f"Add '{char}': first unique = '{result}' (expected: '{expected[i]}')")
        assert result == expected[i]
    print("✓ First unique character stream works correctly")
    
    # Test perfect squares BFS
    print(f"\n5. Perfect Squares (BFS):")
    test_numbers = [12, 13, 7]
    expected_results = [3, 2, 4]  # 12=4+4+4, 13=4+9, 7=1+1+1+4
    
    for num, expected in zip(test_numbers, expected_results):
        result = perfect_squares_bfs(num)
        print(f"Perfect squares for {num}: {result} (expected: {expected})")
        assert result == expected
    print("✓ Perfect squares BFS works correctly")
    
    # Test open the lock
    print(f"\n6. Open the Lock:")
    deadends = ["0201", "0101", "0102", "1212", "2002"]
    target = "0202"
    min_turns = open_the_lock(deadends, target)
    print(f"Deadends: {deadends}")
    print(f"Target: {target}")
    print(f"Minimum turns: {min_turns}")
    assert min_turns == 6
    print("✓ Open the lock works correctly")
    
    # Test walls and gates
    print(f"\n7. Walls and Gates:")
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
    
    walls_and_gates_bfs(rooms)
    
    print("After:")
    for row in rooms:
        print([x if x != INF else 'INF' for x in row])
    
    # Check some expected values
    assert rooms[0][0] == 3
    assert rooms[1][2] == 1
    print("✓ Walls and gates BFS works correctly")
    
    # Test jump game BFS
    print(f"\n8. Jump Game (BFS):")
    jump_tests = [
        ([2, 3, 1, 1, 4], 2),
        ([2, 3, 0, 1, 4], 2)
    ]
    
    for nums, expected in jump_tests:
        result = jump_game_bfs(nums)
        print(f"Jump game {nums}: {result} jumps (expected: {expected})")
        assert result == expected
    print("✓ Jump game BFS works correctly")
    
    # Test word ladder
    print(f"\n9. Word Ladder:")
    begin_word = "hit"
    end_word = "cog"
    word_list = ["hot", "dot", "dog", "lot", "log", "cog"]
    
    ladder_length = word_ladder_bfs(begin_word, end_word, word_list)
    print(f"Transform '{begin_word}' to '{end_word}' using {word_list}")
    print(f"Ladder length: {ladder_length}")
    assert ladder_length == 5  # hit -> hot -> dot -> dog -> cog
    print("✓ Word ladder BFS works correctly")
    
    # Test circular queue
    print(f"\n10. Circular Queue:")
    CircularQueue = circular_queue_implementation()
    cq = CircularQueue(3)
    
    operations = [
        ("enqueue", 1, True),
        ("enqueue", 2, True),
        ("enqueue", 3, True),
        ("enqueue", 4, False),  # Queue is full
        ("rear", None, 3),
        ("is_full", None, True),
        ("dequeue", None, True),
        ("enqueue", 4, True),
        ("rear", None, 4)
    ]
    
    for op, val, expected in operations:
        if op == "enqueue":
            result = cq.enqueue(val)
        elif op == "dequeue":
            result = cq.dequeue()
        elif op == "front":
            result = cq.front()
        elif op == "rear":
            result = cq.rear()
        elif op == "is_empty":
            result = cq.is_empty()
        elif op == "is_full":
            result = cq.is_full()
        
        print(f"{op}({val if val is not None else ''}): {result} (expected: {expected})")
        assert result == expected
    print("✓ Circular queue works correctly")
    
    # Test number of islands BFS
    print(f"\n11. Number of Islands (BFS):")
    island_grid = [
        ["1", "1", "1", "1", "0"],
        ["1", "1", "0", "1", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "0", "0", "0"]
    ]
    
    num_islands = number_of_islands_bfs(island_grid)
    print(f"Number of islands: {num_islands}")
    assert num_islands == 1
    print("✓ Number of islands BFS works correctly")
    
    print("\n✅ All queue problem tests passed!")