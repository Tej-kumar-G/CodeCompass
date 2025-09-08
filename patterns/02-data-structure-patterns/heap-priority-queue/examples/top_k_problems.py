"""
Top-K Problems - Heap-Based Selection Algorithms
===============================================

This module demonstrates various Top-K selection problems that can be
efficiently solved using heaps. These are fundamental interview problems
that showcase the power of priority queues for maintaining ordered subsets.

Key Patterns:
- Use min-heap for top-K largest (keep K smallest in heap)
- Use max-heap for top-K smallest (keep K largest in heap)
- Frequency-based selection with custom comparators
- Online algorithms for streaming data
"""

import heapq
from typing import List, Tuple, Dict, Any
from collections import Counter, defaultdict
import random


def find_kth_largest(nums: List[int], k: int) -> int:
    """
    Find kth largest element in unsorted array using min-heap.
    
    Time Complexity: O(n log k)
    Space Complexity: O(k)
    
    Args:
        nums: Array of integers
        k: Position (1-indexed, 1 = largest)
        
    Returns:
        kth largest element
        
    Examples:
        >>> find_kth_largest([3, 2, 1, 5, 6, 4], 2)
        5
        >>> find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)
        4
    """
    # Use min-heap of size k to track k largest elements
    heap = []
    
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, num)
        elif num > heap[0]:  # Current number is larger than smallest in heap
            heapq.heapreplace(heap, num)
    
    return heap[0]  # Smallest in heap = kth largest overall


def find_kth_largest_quickselect(nums: List[int], k: int) -> int:
    """
    Find kth largest using QuickSelect algorithm (average O(n)).
    
    Time Complexity: O(n) average, O(n²) worst case
    Space Complexity: O(1)
    """
    def partition(left: int, right: int, pivot_index: int) -> int:
        pivot_value = nums[pivot_index]
        
        # Move pivot to end
        nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
        
        # Partition around pivot
        store_index = left
        for i in range(left, right):
            if nums[i] > pivot_value:  # For kth largest, we want larger elements first
                nums[store_index], nums[i] = nums[i], nums[store_index]
                store_index += 1
        
        # Move pivot to final position
        nums[right], nums[store_index] = nums[store_index], nums[right]
        return store_index
    
    def quickselect(left: int, right: int, k_smallest: int) -> int:
        if left == right:
            return nums[left]
        
        # Choose random pivot
        pivot_index = random.randint(left, right)
        
        # Partition and get pivot position
        pivot_index = partition(left, right, pivot_index)
        
        if k_smallest == pivot_index:
            return nums[k_smallest]
        elif k_smallest < pivot_index:
            return quickselect(left, pivot_index - 1, k_smallest)
        else:
            return quickselect(pivot_index + 1, right, k_smallest)
    
    # Convert to 0-indexed
    return quickselect(0, len(nums) - 1, k - 1)


def top_k_frequent_elements(nums: List[int], k: int) -> List[int]:
    """
    Find k most frequent elements using min-heap.
    
    Time Complexity: O(n log k)
    Space Complexity: O(n)
    
    Args:
        nums: Array of integers
        k: Number of most frequent elements to return
        
    Returns:
        List of k most frequent elements
        
    Examples:
        >>> top_k_frequent_elements([1,1,1,2,2,3], 2)
        [1, 2]
        >>> top_k_frequent_elements([1], 1)
        [1]
    """
    # Count frequencies
    freq_count = Counter(nums)
    
    # Use min-heap to keep track of k most frequent
    heap = []
    
    for num, freq in freq_count.items():
        if len(heap) < k:
            heapq.heappush(heap, (freq, num))
        elif freq > heap[0][0]:
            heapq.heapreplace(heap, (freq, num))
    
    # Extract numbers from heap
    return [num for freq, num in heap]


def top_k_frequent_bucket_sort(nums: List[int], k: int) -> List[int]:
    """
    Find k most frequent elements using bucket sort approach.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    # Count frequencies
    freq_count = Counter(nums)
    
    # Create buckets for each frequency
    buckets = [[] for _ in range(len(nums) + 1)]
    
    # Fill buckets
    for num, freq in freq_count.items():
        buckets[freq].append(num)
    
    # Collect k most frequent from buckets (high frequency first)
    result = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            if len(result) < k:
                result.append(num)
            else:
                return result
    
    return result


def k_closest_points_to_origin(points: List[List[int]], k: int) -> List[List[int]]:
    """
    Find k points closest to origin using max-heap.
    
    Time Complexity: O(n log k)
    Space Complexity: O(k)
    
    Args:
        points: List of [x, y] coordinates
        k: Number of closest points to return
        
    Returns:
        k closest points to origin
        
    Examples:
        >>> k_closest_points_to_origin([[1,1],[3,3],[2,2]], 2)
        [[1,1],[2,2]]
    """
    def distance_squared(point):
        """Calculate squared distance to avoid floating point operations."""
        return point[0] ** 2 + point[1] ** 2
    
    # Use max-heap to keep k closest points
    heap = []
    
    for point in points:
        dist_sq = distance_squared(point)
        
        if len(heap) < k:
            heapq.heappush(heap, (-dist_sq, point))  # Negative for max-heap
        elif dist_sq < -heap[0][0]:  # Current point is closer
            heapq.heapreplace(heap, (-dist_sq, point))
    
    return [point for _, point in heap]


def k_smallest_pairs(nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    """
    Find k pairs with smallest sums from two sorted arrays.
    
    Time Complexity: O(k log k)
    Space Complexity: O(k)
    
    Args:
        nums1: First sorted array
        nums2: Second sorted array
        k: Number of pairs to return
        
    Returns:
        k pairs with smallest sums
        
    Examples:
        >>> k_smallest_pairs([1,7,11], [2,4,6], 3)
        [[1,2],[1,4],[1,6]]
    """
    if not nums1 or not nums2 or k <= 0:
        return []
    
    # Min-heap: (sum, i, j) where i is index in nums1, j is index in nums2
    heap = [(nums1[0] + nums2[0], 0, 0)]
    visited = {(0, 0)}
    result = []
    
    while heap and len(result) < k:
        current_sum, i, j = heapq.heappop(heap)
        result.append([nums1[i], nums2[j]])
        
        # Add adjacent pairs
        if i + 1 < len(nums1) and (i + 1, j) not in visited:
            heapq.heappush(heap, (nums1[i + 1] + nums2[j], i + 1, j))
            visited.add((i + 1, j))
        
        if j + 1 < len(nums2) and (i, j + 1) not in visited:
            heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
            visited.add((i, j + 1))
    
    return result


def top_k_frequent_words(words: List[str], k: int) -> List[str]:
    """
    Find k most frequent words with lexicographic ordering for ties.
    
    Time Complexity: O(n log k)
    Space Complexity: O(n)
    
    Args:
        words: List of words
        k: Number of most frequent words to return
        
    Returns:
        k most frequent words in descending frequency, ascending lexicographic order
        
    Examples:
        >>> top_k_frequent_words(["i", "love", "leetcode", "i", "love", "coding"], 2)
        ['i', 'love']
    """
    # Count word frequencies
    word_count = Counter(words)
    
    # Custom comparator: higher frequency first, then lexicographically smaller
    # Note: heapq is min-heap, so we need to reverse the comparison
    class WordFreq:
        def __init__(self, word, freq):
            self.word = word
            self.freq = freq
        
        def __lt__(self, other):
            # For min-heap to work as max-heap for our purpose
            if self.freq != other.freq:
                return self.freq < other.freq  # Lower frequency has higher priority (opposite of what we want)
            return self.word > other.word  # Lexicographically larger has higher priority (opposite of what we want)
    
    heap = []
    
    for word, freq in word_count.items():
        if len(heap) < k:
            heapq.heappush(heap, WordFreq(word, freq))
        else:
            # Check if current word should replace the least frequent word
            if freq > heap[0].freq or (freq == heap[0].freq and word < heap[0].word):
                heapq.heapreplace(heap, WordFreq(word, freq))
    
    # Extract words and sort properly
    result = [(wf.word, wf.freq) for wf in heap]
    result.sort(key=lambda x: (-x[1], x[0]))  # Sort by frequency desc, then lexicographically
    
    return [word for word, _ in result]


def kth_smallest_in_matrix(matrix: List[List[int]], k: int) -> int:
    """
    Find kth smallest element in row and column sorted matrix.
    
    Time Complexity: O(k log min(k, n))
    Space Complexity: O(min(k, n))
    
    Args:
        matrix: n x n matrix sorted row-wise and column-wise
        k: Position of element to find (1-indexed)
        
    Returns:
        kth smallest element
        
    Examples:
        >>> kth_smallest_in_matrix([[1,5,9],[10,11,13],[12,13,15]], 8)
        13
    """
    n = len(matrix)
    
    # Min-heap: (value, row, col)
    heap = [(matrix[0][0], 0, 0)]
    visited = {(0, 0)}
    
    for _ in range(k):
        value, row, col = heapq.heappop(heap)
        
        if _ == k - 1:  # Found kth smallest
            return value
        
        # Add adjacent elements
        if row + 1 < n and (row + 1, col) not in visited:
            heapq.heappush(heap, (matrix[row + 1][col], row + 1, col))
            visited.add((row + 1, col))
        
        if col + 1 < n and (row, col + 1) not in visited:
            heapq.heappush(heap, (matrix[row][col + 1], row, col + 1))
            visited.add((row, col + 1))
    
    return -1  # Should not reach here


def reorganize_string(s: str) -> str:
    """
    Reorganize string so no two adjacent characters are the same.
    
    Time Complexity: O(n log k) where k is number of unique characters
    Space Complexity: O(k)
    
    Args:
        s: Input string
        
    Returns:
        Reorganized string, or empty string if impossible
        
    Examples:
        >>> reorganize_string("aab")
        'aba'
        >>> reorganize_string("aaab")
        ''
    """
    # Count character frequencies
    char_count = Counter(s)
    
    # Check if reorganization is possible
    max_freq = max(char_count.values())
    if max_freq > (len(s) + 1) // 2:
        return ""
    
    # Max-heap with character frequencies
    heap = [(-freq, char) for char, freq in char_count.items()]
    heapq.heapify(heap)
    
    result = []
    prev_char = None
    prev_freq = 0
    
    while heap:
        # Get most frequent character
        freq1, char1 = heapq.heappop(heap)
        freq1 = -freq1
        
        result.append(char1)
        
        # Put back previous character if it still has frequency
        if prev_freq > 0:
            heapq.heappush(heap, (-prev_freq, prev_char))
        
        # Update for next iteration
        prev_char = char1
        prev_freq = freq1 - 1
    
    return ''.join(result)


class KthLargest:
    """
    Design class to find kth largest element in stream using min-heap.
    """
    
    def __init__(self, k: int, nums: List[int]):
        """
        Initialize with k and initial array.
        
        Time Complexity: O(n log k)
        Space Complexity: O(k)
        """
        self.k = k
        self.heap = []
        
        # Add all numbers to heap
        for num in nums:
            self.add(num)
    
    def add(self, val: int) -> int:
        """
        Add value to stream and return kth largest.
        
        Time Complexity: O(log k)
        Space Complexity: O(1)
        """
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heapreplace(self.heap, val)
        
        return self.heap[0]


# Test functions
def test_top_k_problems():
    """Test all top-k problem functions."""
    print("Testing Top-K Problems")
    print("=" * 50)
    
    # Test kth largest
    kth_largest = find_kth_largest([3, 2, 1, 5, 6, 4], 2)
    print(f"2nd largest in [3,2,1,5,6,4]: {kth_largest}")
    assert kth_largest == 5
    
    # Test top k frequent elements
    top_freq = top_k_frequent_elements([1,1,1,2,2,3], 2)
    print(f"Top 2 frequent in [1,1,1,2,2,3]: {top_freq}")
    assert set(top_freq) == {1, 2}
    
    # Test k closest points
    points = [[1,1],[3,3],[2,2]]
    closest = k_closest_points_to_origin(points, 2)
    print(f"2 closest points to origin: {closest}")
    assert len(closest) == 2
    
    # Test k smallest pairs
    pairs = k_smallest_pairs([1,7,11], [2,4,6], 3)
    print(f"3 smallest pairs: {pairs}")
    assert len(pairs) == 3
    assert pairs[0] == [1, 2]  # Smallest sum
    
    # Test top k frequent words
    words = ["i", "love", "leetcode", "i", "love", "coding"]
    top_words = top_k_frequent_words(words, 2)
    print(f"Top 2 frequent words: {top_words}")
    assert top_words[0] in ["i", "love"]  # Both have frequency 2
    
    # Test kth smallest in matrix
    matrix = [[1,5,9],[10,11,13],[12,13,15]]
    kth_matrix = kth_smallest_in_matrix(matrix, 8)
    print(f"8th smallest in matrix: {kth_matrix}")
    assert kth_matrix == 13
    
    # Test string reorganization
    reorganized = reorganize_string("aab")
    print(f"Reorganized 'aab': {reorganized}")
    assert len(reorganized) == 3
    # Check no adjacent characters are same
    for i in range(len(reorganized) - 1):
        assert reorganized[i] != reorganized[i + 1]
    
    # Test KthLargest class
    kth_largest_obj = KthLargest(3, [4, 5, 8, 2])
    results = []
    for val in [3, 5, 10, 9, 4]:
        results.append(kth_largest_obj.add(val))
    print(f"KthLargest stream results: {results}")
    assert results == [4, 5, 5, 8, 8]
    
    # Test bucket sort approach
    bucket_result = top_k_frequent_bucket_sort([1,1,1,2,2,3], 2)
    print(f"Top 2 frequent (bucket sort): {bucket_result}")
    assert set(bucket_result) == {1, 2}
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_top_k_problems()