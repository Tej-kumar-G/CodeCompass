from collections import deque


def next_greater_elements_circular(nums):
    """
    Find next greater element for each element in circular array.
    
    Args:
        nums: List[int] - Circular array
    
    Returns:
        List[int]: Next greater elements (-1 if none exists)
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []
    
    # Process array twice to handle circular nature
    for i in range(2 * n):
        while stack and nums[stack[-1]] < nums[i % n]:
            result[stack.pop()] = nums[i % n]
        
        if i < n:
            stack.append(i)
    
    return result


def sliding_window_maximum_monotonic_deque(nums, k):
    """
    Find maximum in each sliding window using monotonic deque.
    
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
    
    dq = deque()  # Monotonic decreasing deque (stores indices)
    result = []
    
    for i in range(len(nums)):
        # Remove elements outside current window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Maintain monotonic decreasing property
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # Window is complete
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result


def sliding_window_minimum(nums, k):
    """
    Find minimum in each sliding window using monotonic deque.
    
    Args:
        nums: List[int] - Array of integers
        k: int - Window size
    
    Returns:
        List[int]: Minimum in each window
    
    Time Complexity: O(n)
    Space Complexity: O(k)
    """
    if not nums or k == 0:
        return []
    
    dq = deque()  # Monotonic increasing deque (stores indices)
    result = []
    
    for i in range(len(nums)):
        # Remove elements outside current window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Maintain monotonic increasing property
        while dq and nums[dq[-1]] >= nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # Window is complete
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result


def largest_rectangle_monotonic_stack(heights):
    """
    Find largest rectangle in histogram using monotonic stack.
    
    Args:
        heights: List[int] - Heights of histogram bars
    
    Returns:
        int: Area of largest rectangle
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []  # Monotonic increasing stack (stores indices)
    max_area = 0
    
    for i, height in enumerate(heights):
        while stack and heights[stack[-1]] > height:
            h = heights[stack.pop()]
            w = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, h * w)
        stack.append(i)
    
    # Process remaining bars
    while stack:
        h = heights[stack.pop()]
        w = len(heights) if not stack else len(heights) - stack[-1] - 1
        max_area = max(max_area, h * w)
    
    return max_area


def maximal_rectangle(matrix):
    """
    Find largest rectangle in binary matrix using monotonic stack.
    
    Args:
        matrix: List[List[str]] - Binary matrix ('0' and '1')
    
    Returns:
        int: Area of maximal rectangle
    
    Time Complexity: O(m * n)
    Space Complexity: O(n)
    """
    if not matrix or not matrix[0]:
        return 0
    
    rows, cols = len(matrix), len(matrix[0])
    heights = [0] * cols
    max_area = 0
    
    for row in matrix:
        # Update heights array
        for j in range(cols):
            if row[j] == '1':
                heights[j] += 1
            else:
                heights[j] = 0
        
        # Find largest rectangle in current histogram
        max_area = max(max_area, largest_rectangle_monotonic_stack(heights))
    
    return max_area


def shortest_unsorted_continuous_subarray(nums):
    """
    Find shortest subarray that needs to be sorted to make entire array sorted.
    
    Args:
        nums: List[int] - Array of integers
    
    Returns:
        int: Length of shortest subarray to sort
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    n = len(nums)
    left_most = n
    right_most = -1
    
    # Find elements that are out of order from left
    stack = []  # Monotonic increasing stack
    for i in range(n):
        while stack and nums[stack[-1]] > nums[i]:
            left_most = min(left_most, stack.pop())
        stack.append(i)
    
    # Find elements that are out of order from right
    stack = []  # Monotonic decreasing stack
    for i in range(n - 1, -1, -1):
        while stack and nums[stack[-1]] < nums[i]:
            right_most = max(right_most, stack.pop())
        stack.append(i)
    
    return 0 if right_most == -1 else right_most - left_most + 1


def remove_k_digits_monotonic(num, k):
    """
    Remove k digits to form smallest possible number using monotonic stack.
    
    Args:
        num: str - Number as string
        k: int - Number of digits to remove
    
    Returns:
        str: Smallest possible number
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []  # Monotonic increasing stack
    
    for digit in num:
        while stack and k > 0 and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    
    # Remove remaining k digits from end
    while k > 0:
        stack.pop()
        k -= 1
    
    # Build result and handle leading zeros
    result = ''.join(stack).lstrip('0')
    return result if result else '0'


def create_maximum_number(nums1, nums2, k):
    """
    Create maximum number of length k from two arrays.
    
    Args:
        nums1: List[int] - First array
        nums2: List[int] - Second array
        k: int - Length of result
    
    Returns:
        List[int]: Maximum number of length k
    
    Time Complexity: O(k * (m + n)²)
    Space Complexity: O(k)
    """
    def max_subsequence(nums, k):
        """Get maximum subsequence of length k from nums."""
        stack = []
        to_remove = len(nums) - k
        
        for num in nums:
            while stack and to_remove > 0 and stack[-1] < num:
                stack.pop()
                to_remove -= 1
            stack.append(num)
        
        return stack[:k]
    
    def merge_arrays(nums1, nums2):
        """Merge two arrays to get maximum result."""
        result = []
        i = j = 0
        
        while i < len(nums1) and j < len(nums2):
            if nums1[i:] > nums2[j:]:
                result.append(nums1[i])
                i += 1
            else:
                result.append(nums2[j])
                j += 1
        
        result.extend(nums1[i:])
        result.extend(nums2[j:])
        return result
    
    max_result = []
    
    # Try all possible splits
    for i in range(max(0, k - len(nums2)), min(k + 1, len(nums1) + 1)):
        j = k - i
        if j <= len(nums2):
            subseq1 = max_subsequence(nums1, i)
            subseq2 = max_subsequence(nums2, j)
            candidate = merge_arrays(subseq1, subseq2)
            
            if candidate > max_result:
                max_result = candidate
    
    return max_result


def constrained_subsequence_sum(nums, k):
    """
    Find maximum sum of non-empty subsequence with constraint that 
    any two consecutive elements are at most k indices apart.
    
    Args:
        nums: List[int] - Array of integers
        k: int - Maximum distance constraint
    
    Returns:
        int: Maximum constrained subsequence sum
    
    Time Complexity: O(n)
    Space Complexity: O(k)
    """
    n = len(nums)
    dp = [0] * n
    dp[0] = nums[0]
    
    dq = deque([0])  # Monotonic deque to track maximum dp values
    
    for i in range(1, n):
        # Remove elements outside window of size k
        while dq and dq[0] < i - k:
            dq.popleft()
        
        # Current maximum sum ending at i
        dp[i] = nums[i] + max(0, dp[dq[0]])
        
        # Maintain monotonic decreasing property for dp values
        while dq and dp[dq[-1]] <= dp[i]:
            dq.pop()
        
        dq.append(i)
    
    return max(dp)


def longest_continuous_subarray(nums, limit):
    """
    Find longest continuous subarray where absolute difference 
    between any two elements is at most limit.
    
    Args:
        nums: List[int] - Array of integers
        limit: int - Maximum absolute difference
    
    Returns:
        int: Length of longest valid subarray
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    max_dq = deque()  # Monotonic decreasing deque for maximum
    min_dq = deque()  # Monotonic increasing deque for minimum
    
    left = 0
    max_length = 0
    
    for right in range(len(nums)):
        # Add current element to both deques
        while max_dq and nums[max_dq[-1]] <= nums[right]:
            max_dq.pop()
        while min_dq and nums[min_dq[-1]] >= nums[right]:
            min_dq.pop()
        
        max_dq.append(right)
        min_dq.append(right)
        
        # Shrink window if difference exceeds limit
        while nums[max_dq[0]] - nums[min_dq[0]] > limit:
            if max_dq[0] == left:
                max_dq.popleft()
            if min_dq[0] == left:
                min_dq.popleft()
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length


if __name__ == "__main__":
    print("=== Monotonic Structures Tests ===")
    
    # Test next greater elements in circular array
    print("1. Next Greater Elements (Circular):")
    circular_nums = [1, 2, 1]
    next_greater = next_greater_elements_circular(circular_nums)
    print(f"Array: {circular_nums}")
    print(f"Next greater (circular): {next_greater}")
    assert next_greater == [2, -1, 2]
    print("✓ Next greater elements (circular) works correctly")
    
    # Test sliding window maximum with monotonic deque
    print(f"\n2. Sliding Window Maximum (Monotonic Deque):")
    window_nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    max_values = sliding_window_maximum_monotonic_deque(window_nums, k)
    print(f"Array: {window_nums}, k={k}")
    print(f"Window maximums: {max_values}")
    assert max_values == [3, 3, 5, 5, 6, 7]
    
    # Test sliding window minimum
    min_values = sliding_window_minimum(window_nums, k)
    print(f"Window minimums: {min_values}")
    assert min_values == [-1, -3, -3, -3, 3, 3]
    print("✓ Sliding window max/min works correctly")
    
    # Test largest rectangle in histogram
    print(f"\n3. Largest Rectangle in Histogram:")
    heights = [2, 1, 5, 6, 2, 3]
    max_area = largest_rectangle_monotonic_stack(heights)
    print(f"Heights: {heights}")
    print(f"Largest rectangle area: {max_area}")
    assert max_area == 10
    print("✓ Largest rectangle works correctly")
    
    # Test maximal rectangle in binary matrix
    print(f"\n4. Maximal Rectangle in Binary Matrix:")
    matrix = [
        ["1", "0", "1", "0", "0"],
        ["1", "0", "1", "1", "1"],
        ["1", "1", "1", "1", "1"],
        ["1", "0", "0", "1", "0"]
    ]
    max_rect_area = maximal_rectangle(matrix)
    print("Matrix:")
    for row in matrix:
        print(" ".join(row))
    print(f"Maximal rectangle area: {max_rect_area}")
    assert max_rect_area == 6
    print("✓ Maximal rectangle works correctly")
    
    # Test shortest unsorted continuous subarray
    print(f"\n5. Shortest Unsorted Continuous Subarray:")
    unsorted_tests = [
        ([2, 6, 4, 8, 10, 9, 15], 5),
        ([1, 2, 3, 4], 0),
        ([1, 3, 2, 4, 5], 2)
    ]
    
    for nums, expected in unsorted_tests:
        result = shortest_unsorted_continuous_subarray(nums)
        print(f"Array: {nums} -> Length: {result} (expected: {expected})")
        assert result == expected
    print("✓ Shortest unsorted subarray works correctly")
    
    # Test remove k digits
    print(f"\n6. Remove K Digits (Monotonic):")
    remove_tests = [
        ("1432219", 3, "1219"),
        ("10200", 1, "200"),
        ("10", 2, "0"),
        ("54321", 2, "321")
    ]
    
    for num, k, expected in remove_tests:
        result = remove_k_digits_monotonic(num, k)
        print(f"Remove {k} from '{num}' -> '{result}' (expected: '{expected}')")
        assert result == expected
    print("✓ Remove k digits works correctly")
    
    # Test create maximum number
    print(f"\n7. Create Maximum Number:")
    nums1 = [3, 4, 6, 5]
    nums2 = [9, 1, 2, 5, 8, 3]
    k = 5
    max_number = create_maximum_number(nums1, nums2, k)
    print(f"nums1: {nums1}, nums2: {nums2}, k={k}")
    print(f"Maximum number: {max_number}")
    assert max_number == [9, 8, 6, 5, 3]
    print("✓ Create maximum number works correctly")
    
    # Test constrained subsequence sum
    print(f"\n8. Constrained Subsequence Sum:")
    constrained_tests = [
        ([10, 2, -10, 5, 20], 2, 37),  # [10, 2, 5, 20]
        ([-1, -2, -3], 1, -1),
        ([10, -2, -10, -5, 20], 2, 23)  # [10, 20]
    ]
    
    for nums, k, expected in constrained_tests:
        result = constrained_subsequence_sum(nums, k)
        print(f"Array: {nums}, k={k} -> Sum: {result} (expected: {expected})")
        assert result == expected
    print("✓ Constrained subsequence sum works correctly")
    
    # Test longest continuous subarray
    print(f"\n9. Longest Continuous Subarray:")
    continuous_tests = [
        ([8, 2, 4, 7], 4, 2),  # [2, 4] or [4, 7]
        ([10, 1, 2, 4, 7, 2], 5, 4),  # [2, 4, 7, 2]
        ([4, 2, 2, 2, 4, 4, 2, 2], 0, 3)  # [2, 2, 2]
    ]
    
    for nums, limit, expected in continuous_tests:
        result = longest_continuous_subarray(nums, limit)
        print(f"Array: {nums}, limit={limit} -> Length: {result} (expected: {expected})")
        assert result == expected
    print("✓ Longest continuous subarray works correctly")
    
    print("\n✅ All monotonic structure tests passed!")