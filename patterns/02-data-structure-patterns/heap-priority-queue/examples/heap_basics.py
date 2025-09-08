"""
Heap Basics - Min/Max Heap Operations and Heapify
================================================

This module demonstrates fundamental heap operations and algorithms.
Python's heapq module provides a min-heap implementation, and we show
how to work with both min and max heaps effectively.

Key Concepts:
- Heap property: parent <= children (min-heap) or parent >= children (max-heap)
- Complete binary tree structure
- O(log n) insertion and deletion
- O(n) heapify operation
- Priority queue applications
"""

import heapq
from typing import List, Optional, Any, Tuple
import copy


class MinHeap:
    """
    Min-heap implementation using list with explicit heap operations.
    """
    
    def __init__(self):
        """Initialize empty min-heap."""
        self.heap = []
    
    def parent(self, i: int) -> int:
        """Get parent index."""
        return (i - 1) // 2
    
    def left_child(self, i: int) -> int:
        """Get left child index."""
        return 2 * i + 1
    
    def right_child(self, i: int) -> int:
        """Get right child index."""
        return 2 * i + 2
    
    def insert(self, key: int) -> None:
        """
        Insert key into heap.
        
        Time Complexity: O(log n)
        Space Complexity: O(1)
        """
        self.heap.append(key)
        self._heapify_up(len(self.heap) - 1)
    
    def extract_min(self) -> Optional[int]:
        """
        Extract minimum element.
        
        Time Complexity: O(log n)
        Space Complexity: O(1)
        """
        if not self.heap:
            return None
        
        if len(self.heap) == 1:
            return self.heap.pop()
        
        # Store min element
        min_val = self.heap[0]
        
        # Move last element to root and heapify down
        self.heap[0] = self.heap.pop()
        self._heapify_down(0)
        
        return min_val
    
    def peek(self) -> Optional[int]:
        """Get minimum without removing."""
        return self.heap[0] if self.heap else None
    
    def size(self) -> int:
        """Get heap size."""
        return len(self.heap)
    
    def is_empty(self) -> bool:
        """Check if heap is empty."""
        return len(self.heap) == 0
    
    def _heapify_up(self, i: int) -> None:
        """Restore heap property upward from index i."""
        while i > 0:
            parent_idx = self.parent(i)
            if self.heap[i] >= self.heap[parent_idx]:
                break
            
            # Swap with parent
            self.heap[i], self.heap[parent_idx] = self.heap[parent_idx], self.heap[i]
            i = parent_idx
    
    def _heapify_down(self, i: int) -> None:
        """Restore heap property downward from index i."""
        while True:
            smallest = i
            left = self.left_child(i)
            right = self.right_child(i)
            
            # Find smallest among root, left child, and right child
            if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
                smallest = left
            
            if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
                smallest = right
            
            # If heap property is satisfied, break
            if smallest == i:
                break
            
            # Swap and continue
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest
    
    def build_heap(self, arr: List[int]) -> None:
        """
        Build heap from array using bottom-up approach.
        
        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        self.heap = arr[:]
        
        # Start from last non-leaf node and heapify down
        for i in range(len(self.heap) // 2 - 1, -1, -1):
            self._heapify_down(i)


class MaxHeap:
    """
    Max-heap implementation using min-heap with negated values.
    """
    
    def __init__(self):
        """Initialize empty max-heap."""
        self.heap = []
    
    def insert(self, key: int) -> None:
        """Insert key into max-heap."""
        heapq.heappush(self.heap, -key)  # Negate for max-heap behavior
    
    def extract_max(self) -> Optional[int]:
        """Extract maximum element."""
        if not self.heap:
            return None
        return -heapq.heappop(self.heap)
    
    def peek(self) -> Optional[int]:
        """Get maximum without removing."""
        return -self.heap[0] if self.heap else None
    
    def size(self) -> int:
        """Get heap size."""
        return len(self.heap)
    
    def is_empty(self) -> bool:
        """Check if heap is empty."""
        return len(self.heap) == 0


def heapify_array(arr: List[int]) -> List[int]:
    """
    Convert array to min-heap in-place using heapq.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Args:
        arr: Array to heapify
        
    Returns:
        Heapified array (same reference, modified in-place)
        
    Examples:
        >>> arr = [4, 10, 3, 5, 1]
        >>> heapify_array(arr)
        [1, 4, 3, 5, 10]
    """
    heapq.heapify(arr)
    return arr


def heap_sort(arr: List[int]) -> List[int]:
    """
    Sort array using heap sort algorithm.
    
    Time Complexity: O(n log n)
    Space Complexity: O(n) for result array
    
    Args:
        arr: Array to sort
        
    Returns:
        New sorted array
        
    Examples:
        >>> heap_sort([4, 10, 3, 5, 1])
        [1, 3, 4, 5, 10]
    """
    heap = arr[:]
    heapq.heapify(heap)
    
    result = []
    while heap:
        result.append(heapq.heappop(heap))
    
    return result


def heap_sort_in_place(arr: List[int]) -> None:
    """
    Sort array in-place using heap sort.
    
    Time Complexity: O(n log n)
    Space Complexity: O(1)
    """
    n = len(arr)
    
    # Build max-heap
    for i in range(n // 2 - 1, -1, -1):
        _max_heapify(arr, n, i)
    
    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  # Move max to end
        _max_heapify(arr, i, 0)  # Heapify reduced heap


def _max_heapify(arr: List[int], heap_size: int, i: int) -> None:
    """Helper function for max-heapify."""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < heap_size and arr[left] > arr[largest]:
        largest = left
    
    if right < heap_size and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _max_heapify(arr, heap_size, largest)


def is_min_heap(arr: List[int]) -> bool:
    """
    Check if array represents a valid min-heap.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Args:
        arr: Array to check
        
    Returns:
        True if valid min-heap, False otherwise
        
    Examples:
        >>> is_min_heap([1, 3, 6, 5, 2, 8])
        True
        >>> is_min_heap([1, 2, 3, 4, 5])
        False
    """
    n = len(arr)
    
    # Check each non-leaf node
    for i in range(n // 2):
        left_child = 2 * i + 1
        right_child = 2 * i + 2
        
        # Check left child
        if left_child < n and arr[i] > arr[left_child]:
            return False
        
        # Check right child
        if right_child < n and arr[i] > arr[right_child]:
            return False
    
    return True


def kth_smallest_in_heap(arr: List[int], k: int) -> int:
    """
    Find kth smallest element in min-heap without modifying original.
    
    Time Complexity: O(k log k)
    Space Complexity: O(k)
    
    Args:
        arr: Min-heap array
        k: Position (1-indexed)
        
    Returns:
        kth smallest element
    """
    if k <= 0 or k > len(arr):
        raise ValueError("k out of bounds")
    
    # Use auxiliary heap to track candidates
    candidates = [(arr[0], 0)]  # (value, index)
    
    for _ in range(k):
        value, idx = heapq.heappop(candidates)
        
        if _ == k - 1:  # Found kth smallest
            return value
        
        # Add children to candidates
        left_child = 2 * idx + 1
        right_child = 2 * idx + 2
        
        if left_child < len(arr):
            heapq.heappush(candidates, (arr[left_child], left_child))
        
        if right_child < len(arr):
            heapq.heappush(candidates, (arr[right_child], right_child))
    
    return -1  # Should not reach here


def merge_k_heaps(heaps: List[List[int]]) -> List[int]:
    """
    Merge k sorted arrays (heaps) into single sorted array.
    
    Time Complexity: O(n log k) where n is total elements
    Space Complexity: O(k) for priority queue
    
    Args:
        heaps: List of sorted arrays
        
    Returns:
        Merged sorted array
    """
    result = []
    heap = []
    
    # Initialize heap with first element from each array
    for i, arr in enumerate(heaps):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))  # (value, array_idx, element_idx)
    
    while heap:
        value, array_idx, element_idx = heapq.heappop(heap)
        result.append(value)
        
        # Add next element from same array
        if element_idx + 1 < len(heaps[array_idx]):
            next_value = heaps[array_idx][element_idx + 1]
            heapq.heappush(heap, (next_value, array_idx, element_idx + 1))
    
    return result


class MedianFinder:
    """
    Find median from data stream using two heaps.
    """
    
    def __init__(self):
        """Initialize data structure."""
        self.max_heap = []  # For smaller half (using negative values)
        self.min_heap = []  # For larger half
    
    def add_number(self, num: int) -> None:
        """
        Add number to data structure.
        
        Time Complexity: O(log n)
        Space Complexity: O(1)
        """
        # Add to max_heap first
        heapq.heappush(self.max_heap, -num)
        
        # Balance: move max from max_heap to min_heap
        max_val = -heapq.heappop(self.max_heap)
        heapq.heappush(self.min_heap, max_val)
        
        # Ensure max_heap has same or one more element than min_heap
        if len(self.min_heap) > len(self.max_heap):
            min_val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -min_val)
    
    def find_median(self) -> float:
        """
        Find median of current numbers.
        
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if len(self.max_heap) > len(self.min_heap):
            return float(-self.max_heap[0])
        else:
            return (-self.max_heap[0] + self.min_heap[0]) / 2.0


# Test functions
def test_heap_basics():
    """Test all heap basic functions."""
    print("Testing Heap Basics")
    print("=" * 50)
    
    # Test MinHeap class
    min_heap = MinHeap()
    elements = [4, 10, 3, 5, 1]
    
    for elem in elements:
        min_heap.insert(elem)
    
    print("Min-heap after insertions:")
    extracted = []
    while not min_heap.is_empty():
        extracted.append(min_heap.extract_min())
    
    print(f"Extracted in order: {extracted}")
    assert extracted == [1, 3, 4, 5, 10]
    
    # Test MaxHeap class
    max_heap = MaxHeap()
    for elem in elements:
        max_heap.insert(elem)
    
    max_extracted = []
    while not max_heap.is_empty():
        max_extracted.append(max_heap.extract_max())
    
    print(f"Max-heap extracted: {max_extracted}")
    assert max_extracted == [10, 5, 4, 3, 1]
    
    # Test heapify
    arr = [4, 10, 3, 5, 1]
    heapified = heapify_array(arr[:])
    print(f"Heapified array: {heapified}")
    assert is_min_heap(heapified)
    
    # Test heap sort
    sorted_arr = heap_sort([4, 10, 3, 5, 1])
    print(f"Heap sorted: {sorted_arr}")
    assert sorted_arr == [1, 3, 4, 5, 10]
    
    # Test in-place heap sort
    arr_copy = [4, 10, 3, 5, 1]
    heap_sort_in_place(arr_copy)
    print(f"In-place heap sorted: {arr_copy}")
    assert arr_copy == [1, 3, 4, 5, 10]
    
    # Test min-heap validation
    assert is_min_heap([1, 3, 6, 5, 2, 8]) == True
    assert is_min_heap([1, 2, 3, 4, 5]) == False
    
    # Test kth smallest
    heap_arr = [1, 3, 6, 5, 2, 8]
    kth_3 = kth_smallest_in_heap(heap_arr, 3)
    print(f"3rd smallest in heap: {kth_3}")
    assert kth_3 == 3
    
    # Test merge k heaps
    heaps = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    merged = merge_k_heaps(heaps)
    print(f"Merged k heaps: {merged}")
    assert merged == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    # Test MedianFinder
    median_finder = MedianFinder()
    nums = [1, 2, 3, 4, 5]
    medians = []
    
    for num in nums:
        median_finder.add_number(num)
        medians.append(median_finder.find_median())
    
    print(f"Medians during insertion: {medians}")
    assert medians == [1.0, 1.5, 2.0, 2.5, 3.0]
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_heap_basics()