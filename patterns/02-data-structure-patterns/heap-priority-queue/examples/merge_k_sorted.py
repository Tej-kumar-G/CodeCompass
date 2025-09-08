"""
Merge K Sorted - Heap-Based Merging Algorithms
=============================================

This module demonstrates algorithms for merging multiple sorted sequences
using heaps. These problems are fundamental for understanding how to
efficiently combine sorted data structures.

Key Concepts:
- Multi-way merge using min-heap
- Maintaining sorted order during merge
- Handling different data structures (arrays, linked lists)
- Space-time tradeoffs in merging strategies
"""

import heapq
from typing import List, Optional


# Definition for singly-linked list
class ListNode:
    """Simple linked list node definition."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __repr__(self):
        """String representation for debugging."""
        result = []
        current = self
        while current:
            result.append(str(current.val))
            current = current.next
        return " -> ".join(result)


def merge_k_sorted_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Merge k sorted linked lists using min-heap.
    
    Time Complexity: O(n log k) where n is total number of nodes
    Space Complexity: O(k) for the heap
    
    Args:
        lists: List of sorted linked list heads
        
    Returns:
        Head of merged sorted linked list
        
    Examples:
        >>> # [[1,4,5],[1,3,4],[2,6]]
        >>> # Result: [1,1,2,3,4,4,5,6]
    """
    if not lists:
        return None
    
    # Min-heap: (value, list_index, node)
    # We include list_index to handle nodes with same values
    heap = []
    
    # Initialize heap with first node from each non-empty list
    for i, head in enumerate(lists):
        if head:
            heapq.heappush(heap, (head.val, i, head))
    
    # Create dummy head for result
    dummy = ListNode(0)
    current = dummy
    
    while heap:
        val, list_idx, node = heapq.heappop(heap)
        
        # Add node to result
        current.next = ListNode(val)
        current = current.next
        
        # If there's a next node in the same list, add it to heap
        if node.next:
            heapq.heappush(heap, (node.next.val, list_idx, node.next))
    
    return dummy.next


def merge_k_sorted_arrays(arrays: List[List[int]]) -> List[int]:
    """
    Merge k sorted arrays into single sorted array.
    
    Time Complexity: O(n log k) where n is total elements
    Space Complexity: O(k) for heap + O(n) for result
    
    Args:
        arrays: List of sorted arrays
        
    Returns:
        Single merged sorted array
        
    Examples:
        >>> merge_k_sorted_arrays([[1,4,5],[1,3,4],[2,6]])
        [1, 1, 2, 3, 4, 4, 5, 6]
    """
    if not arrays:
        return []
    
    result = []
    # Min-heap: (value, array_index, element_index)
    heap = []
    
    # Initialize heap with first element from each non-empty array
    for i, arr in enumerate(arrays):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))
    
    while heap:
        val, array_idx, elem_idx = heapq.heappop(heap)
        result.append(val)
        
        # If there are more elements in this array, add next one
        if elem_idx + 1 < len(arrays[array_idx]):
            next_val = arrays[array_idx][elem_idx + 1]
            heapq.heappush(heap, (next_val, array_idx, elem_idx + 1))
    
    return result


def merge_k_sorted_lists_divide_conquer(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Merge k sorted lists using divide and conquer approach.
    
    Time Complexity: O(n log k)
    Space Complexity: O(log k) for recursion stack
    
    This approach can be more efficient than heap-based for small k.
    """
    if not lists:
        return None
    
    def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """Merge two sorted linked lists."""
        dummy = ListNode(0)
        current = dummy
        
        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next
        
        # Attach remaining nodes
        current.next = l1 if l1 else l2
        return dummy.next
    
    def merge_lists_range(start: int, end: int) -> Optional[ListNode]:
        """Merge lists in range [start, end]."""
        if start == end:
            return lists[start]
        
        if start > end:
            return None
        
        mid = (start + end) // 2
        left = merge_lists_range(start, mid)
        right = merge_lists_range(mid + 1, end)
        
        return merge_two_lists(left, right)
    
    return merge_lists_range(0, len(lists) - 1)


def merge_sorted_arrays_two_way(arr1: List[int], arr2: List[int]) -> List[int]:
    """
    Merge two sorted arrays - foundation for k-way merge.
    
    Time Complexity: O(n + m)
    Space Complexity: O(n + m)
    
    Args:
        arr1: First sorted array
        arr2: Second sorted array
        
    Returns:
        Merged sorted array
    """
    result = []
    i = j = 0
    
    # Merge while both arrays have elements
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    # Add remaining elements
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    
    return result


def merge_sorted_arrays_in_place(arr1: List[int], m: int, arr2: List[int], n: int) -> None:
    """
    Merge arr2 into arr1 in-place (arr1 has enough space).
    
    Time Complexity: O(m + n)
    Space Complexity: O(1)
    
    Args:
        arr1: First array with extra space at end
        m: Number of elements in arr1
        arr2: Second array
        n: Number of elements in arr2
    """
    # Start from the end to avoid overwriting
    i = m - 1  # Last element in arr1
    j = n - 1  # Last element in arr2
    k = m + n - 1  # Last position in arr1
    
    while i >= 0 and j >= 0:
        if arr1[i] > arr2[j]:
            arr1[k] = arr1[i]
            i -= 1
        else:
            arr1[k] = arr2[j]
            j -= 1
        k -= 1
    
    # Copy remaining elements from arr2
    while j >= 0:
        arr1[k] = arr2[j]
        j -= 1
        k -= 1


def smallest_range_covering_k_lists(nums: List[List[int]]) -> List[int]:
    """
    Find smallest range that contains at least one element from each list.
    
    Time Complexity: O(n log k) where n is total elements
    Space Complexity: O(k)
    
    Args:
        nums: List of k sorted arrays
        
    Returns:
        [start, end] of smallest range
        
    Examples:
        >>> smallest_range_covering_k_lists([[4,10,15,24,26],[0,9,12,20],[5,18,22,30]])
        [20, 24]
    """
    # Min-heap: (value, list_index, element_index)
    heap = []
    max_val = float('-inf')
    
    # Initialize heap with first element from each list
    for i, arr in enumerate(nums):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))
            max_val = max(max_val, arr[0])
    
    min_range = float('inf')
    result_range = [0, 0]
    
    while len(heap) == len(nums):  # All lists must be represented
        min_val, list_idx, elem_idx = heapq.heappop(heap)
        
        # Update result if current range is smaller
        current_range = max_val - min_val
        if current_range < min_range:
            min_range = current_range
            result_range = [min_val, max_val]
        
        # Add next element from same list if available
        if elem_idx + 1 < len(nums[list_idx]):
            next_val = nums[list_idx][elem_idx + 1]
            heapq.heappush(heap, (next_val, list_idx, elem_idx + 1))
            max_val = max(max_val, next_val)
    
    return result_range


def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """
    Merge overlapping intervals (related to merging sorted sequences).
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    
    Args:
        intervals: List of [start, end] intervals
        
    Returns:
        List of merged intervals
        
    Examples:
        >>> merge_intervals([[1,3],[2,6],[8,10],[15,18]])
        [[1, 6], [8, 10], [15, 18]]
    """
    if not intervals:
        return []
    
    # Sort intervals by start time
    intervals.sort(key=lambda x: x[0])
    
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last_merged = merged[-1]
        
        if current[0] <= last_merged[1]:  # Overlapping
            # Merge by extending end time
            last_merged[1] = max(last_merged[1], current[1])
        else:
            # Non-overlapping, add as new interval
            merged.append(current)
    
    return merged


def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    """
    Find median of two sorted arrays (alternative to merging).
    
    Time Complexity: O(log(min(m, n)))
    Space Complexity: O(1)
    
    This uses binary search instead of merging for better efficiency.
    """
    # Ensure nums1 is smaller array
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    
    m, n = len(nums1), len(nums2)
    left, right = 0, m
    
    while left <= right:
        partition1 = (left + right) // 2
        partition2 = (m + n + 1) // 2 - partition1
        
        # Handle edge cases
        max_left1 = float('-inf') if partition1 == 0 else nums1[partition1 - 1]
        min_right1 = float('inf') if partition1 == m else nums1[partition1]
        
        max_left2 = float('-inf') if partition2 == 0 else nums2[partition2 - 1]
        min_right2 = float('inf') if partition2 == n else nums2[partition2]
        
        # Check if partition is correct
        if max_left1 <= min_right2 and max_left2 <= min_right1:
            # Found correct partition
            if (m + n) % 2 == 0:
                return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
            else:
                return max(max_left1, max_left2)
        elif max_left1 > min_right2:
            right = partition1 - 1
        else:
            left = partition1 + 1
    
    raise ValueError("Input arrays are not sorted")


def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """Helper function to create linked list from list of values."""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def linked_list_to_array(head: Optional[ListNode]) -> List[int]:
    """Helper function to convert linked list to array for testing."""
    result = []
    current = head
    
    while current:
        result.append(current.val)
        current = current.next
    
    return result


# Test functions
def test_merge_k_sorted():
    """Test all merge k sorted functions."""
    print("Testing Merge K Sorted")
    print("=" * 50)
    
    # Test merge k sorted arrays
    arrays = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_arrays = merge_k_sorted_arrays(arrays)
    print(f"Merged arrays: {merged_arrays}")
    assert merged_arrays == [1, 1, 2, 3, 4, 4, 5, 6]
    
    # Test merge k sorted linked lists
    lists = [
        create_linked_list([1, 4, 5]),
        create_linked_list([1, 3, 4]),
        create_linked_list([2, 6])
    ]
    merged_list = merge_k_sorted_lists(lists)
    merged_array = linked_list_to_array(merged_list)
    print(f"Merged linked lists: {merged_array}")
    assert merged_array == [1, 1, 2, 3, 4, 4, 5, 6]
    
    # Test divide and conquer approach
    lists_dc = [
        create_linked_list([1, 4, 5]),
        create_linked_list([1, 3, 4]),
        create_linked_list([2, 6])
    ]
    merged_dc = merge_k_sorted_lists_divide_conquer(lists_dc)
    merged_dc_array = linked_list_to_array(merged_dc)
    print(f"Merged (divide & conquer): {merged_dc_array}")
    assert merged_dc_array == [1, 1, 2, 3, 4, 4, 5, 6]
    
    # Test two-way merge
    two_way = merge_sorted_arrays_two_way([1, 3, 5], [2, 4, 6])
    print(f"Two-way merge: {two_way}")
    assert two_way == [1, 2, 3, 4, 5, 6]
    
    # Test in-place merge
    arr1 = [1, 2, 3, 0, 0, 0]
    arr2 = [2, 5, 6]
    merge_sorted_arrays_in_place(arr1, 3, arr2, 3)
    print(f"In-place merge: {arr1}")
    assert arr1 == [1, 2, 2, 3, 5, 6]
    
    # Test smallest range
    range_lists = [[4, 10, 15, 24, 26], [0, 9, 12, 20], [5, 18, 22, 30]]
    smallest_range = smallest_range_covering_k_lists(range_lists)
    print(f"Smallest range: {smallest_range}")
    assert len(smallest_range) == 2
    assert smallest_range[1] >= smallest_range[0]
    
    # Test merge intervals
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    merged_intervals = merge_intervals(intervals)
    print(f"Merged intervals: {merged_intervals}")
    assert merged_intervals == [[1, 6], [8, 10], [15, 18]]
    
    # Test median of two sorted arrays
    median = find_median_sorted_arrays([1, 3], [2])
    print(f"Median of [1,3] and [2]: {median}")
    assert median == 2.0
    
    median2 = find_median_sorted_arrays([1, 2], [3, 4])
    print(f"Median of [1,2] and [3,4]: {median2}")
    assert median2 == 2.5
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_merge_k_sorted()