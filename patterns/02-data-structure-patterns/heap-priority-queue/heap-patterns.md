# Heap & Priority Queue Patterns

## Recognition Triggers
- Need to find/maintain the k-th largest or smallest elements
- Problems involving "top k", "k closest", or "k most frequent"
- Need to efficiently get min/max element repeatedly
- Merge k sorted arrays or lists
- Find median in a data stream
- Scheduling problems based on priority
- Any problem where you need the "next best" option repeatedly

## Core Concept
- Binary heap maintains partial ordering - parent is always smaller (min-heap) or larger (max-heap) than children
- Key insight: Heap provides O(log n) insertion and O(1) access to min/max element
- Priority queue is typically implemented using heaps

## Time & Space Complexity
- **Time**: O(log n) for insert/delete, O(1) for peek, O(n) for heapify
- **Space**: O(n) for storing elements

## Implementation Template
```python
import heapq
from collections import Counter

def find_k_largest_elements(nums, k):
    """Find k largest elements using min-heap"""
    # Use min-heap of size k
    heap = []
    
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, num)
        elif num > heap[0]:
            heapq.heappushpop(heap, num)
    
    return sorted(heap, reverse=True)

def find_k_closest_points(points, k):
    """Find k closest points to origin"""
    # Use max-heap with distances (negate for max-heap behavior)
    heap = []
    
    for point in points:
        x, y = point
        distance = -(x*x + y*y)  # Negative for max-heap
        
        if len(heap) < k:
            heapq.heappush(heap, (distance, point))
        elif distance > heap[0][0]:
            heapq.heappushpop(heap, (distance, point))
    
    return [point for _, point in heap]

def top_k_frequent_elements(nums, k):
    """Find k most frequent elements"""
    # Count frequencies
    freq_count = Counter(nums)
    
    # Use min-heap to keep track of k most frequent
    heap = []
    for num, freq in freq_count.items():
        if len(heap) < k:
            heapq.heappush(heap, (freq, num))
        elif freq > heap[0][0]:
            heapq.heappushpop(heap, (freq, num))
    
    return [num for _, num in heap]

class MedianFinder:
    """Find median from data stream using two heaps"""
    
    def __init__(self):
        self.max_heap = []  # Left half (use negative values)
        self.min_heap = []  # Right half
    
    def addNum(self, num):
        # Add to max_heap first
        heapq.heappush(self.max_heap, -num)
        
        # Balance: move largest from max_heap to min_heap
        heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        
        # Keep max_heap size >= min_heap size
        if len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))
    
    def findMedian(self):
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else:
            return (-self.max_heap[0] + self.min_heap[0]) / 2

def merge_k_sorted_lists(lists):
    """Merge k sorted linked lists using heap"""
    heap = []
    
    # Add first node from each list
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst.val, i, lst))
    
    dummy = ListNode(0)
    current = dummy
    
    while heap:
        val, list_idx, node = heapq.heappop(heap)
        current.next = node
        current = current.next
        
        # Add next node from the same list
        if node.next:
            heapq.heappush(heap, (node.next.val, list_idx, node.next))
    
    return dummy.next

def sliding_window_maximum(nums, k):
    """Find maximum in each sliding window"""
    from collections import deque
    
    # Use deque as monotonic queue (decreasing order)
    dq = deque()  # Store indices
    result = []
    
    for i in range(len(nums)):
        # Remove elements outside current window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Remove smaller elements (they will never be maximum)
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # Add maximum to result (front of deque)
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

def task_scheduler(tasks, n):
    """Schedule tasks with cooldown period"""
    # Count task frequencies
    task_counts = Counter(tasks)
    
    # Use max-heap (negate frequencies)
    heap = [-count for count in task_counts.values()]
    heapq.heapify(heap)
    
    time = 0
    
    while heap:
        temp = []
        cycle_time = n + 1  # One execution + n cooldown
        
        # Execute tasks in current cycle
        for _ in range(cycle_time):
            if heap:
                temp.append(heapq.heappop(heap))
        
        # Add back tasks with remaining count
        for count in temp:
            if count < -1:  # Still has remaining executions
                heapq.heappush(heap, count + 1)
        
        # Add time for this cycle
        if heap:
            time += cycle_time
        else:
            time += len(temp)
    
    return time
```

## Common Variations
1. **Top K Problems**: Use heap of size k to maintain k largest/smallest
2. **Two Heaps**: For median finding or balancing two sets
3. **Merge K Sorted**: Use heap to efficiently merge multiple sorted sequences
4. **Priority Scheduling**: Tasks with different priorities or deadlines
5. **Monotonic Queue/Deque**: For sliding window max/min problems
6. **Frequency-based**: Combine with hash map for counting

## Example Problems
- **LeetCode 215**: Kth Largest Element in an Array
- **LeetCode 347**: Top K Frequent Elements
- **LeetCode 23**: Merge k Sorted Lists
- **LeetCode 295**: Find Median from Data Stream
- **LeetCode 239**: Sliding Window Maximum
- **LeetCode 621**: Task Scheduler
- **LeetCode 973**: K Closest Points to Origin
- **LeetCode 355**: Design Twitter
- **LeetCode 378**: Kth Smallest Element in a Sorted Matrix
- **LeetCode 692**: Top K Frequent Words