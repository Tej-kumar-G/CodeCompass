import math

def search_insert_position(nums, target):
    """
    Find the index where target should be inserted in a sorted array.
    
    Args:
        nums: List[int] - Sorted array
        target: int - Target value to insert
    
    Returns:
        int: Index where target should be inserted
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    left, right = 0, len(nums)
    
    while left < right:
        mid = left + (right - left) // 2
        
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    
    return left


def find_peak_element(nums):
    """
    Find a peak element in an array (element greater than its neighbors).
    
    Args:
        nums: List[int] - Array of integers
    
    Returns:
        int: Index of any peak element
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Note: Array boundary elements are compared with negative infinity
    """
    if not nums:
        return -1
    
    if len(nums) == 1:
        return 0
    
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        
        if nums[mid] > nums[mid + 1]:
            # Peak is on the left side (including mid)
            right = mid
        else:
            # Peak is on the right side
            left = mid + 1
    
    return left


def search_2d_matrix(matrix, target):
    """
    Search for target in a 2D matrix where each row is sorted and 
    first element of each row is greater than last element of previous row.
    
    Args:
        matrix: List[List[int]] - Sorted 2D matrix
        target: int - Target value to find
    
    Returns:
        bool: True if target is found, False otherwise
    
    Time Complexity: O(log(m * n)) where m is rows, n is columns
    Space Complexity: O(1)
    """
    if not matrix or not matrix[0]:
        return False
    
    m, n = len(matrix), len(matrix[0])
    left, right = 0, m * n - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        # Convert 1D index to 2D coordinates
        row, col = divmod(mid, n)
        mid_val = matrix[row][col]
        
        if mid_val == target:
            return True
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return False


def find_closest_elements(arr, k, x):
    """
    Find k closest elements to x in a sorted array.
    
    Args:
        arr: List[int] - Sorted array
        k: int - Number of closest elements to return
        x: int - Target value
    
    Returns:
        List[int]: k closest elements in sorted order
    
    Time Complexity: O(log n + k)
    Space Complexity: O(k)
    """
    # Find the insertion point for x
    left, right = 0, len(arr) - k
    
    while left < right:
        mid = left + (right - left) // 2
        
        # Compare distance from x to arr[mid] and arr[mid + k]
        if x - arr[mid] > arr[mid + k] - x:
            left = mid + 1
        else:
            right = mid
    
    return arr[left:left + k]


def sqrt_binary_search(x):
    """
    Compute integer square root using binary search.
    
    Args:
        x: int - Non-negative integer
    
    Returns:
        int: Integer square root of x
    
    Time Complexity: O(log x)
    Space Complexity: O(1)
    """
    if x < 2:
        return x
    
    left, right = 1, x // 2
    
    while left <= right:
        mid = left + (right - left) // 2
        square = mid * mid
        
        if square == x:
            return mid
        elif square < x:
            left = mid + 1
        else:
            right = mid - 1
    
    return right  # Return floor of square root


def search_range(nums, target):
    """
    Find the starting and ending position of target in a sorted array.
    
    Args:
        nums: List[int] - Sorted array (may contain duplicates)
        target: int - Target value to find
    
    Returns:
        List[int]: [start_index, end_index] or [-1, -1] if not found
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    def find_boundary(nums, target, is_left):
        left, right = 0, len(nums) - 1
        boundary = -1
        
        while left <= right:
            mid = left + (right - left) // 2
            
            if nums[mid] == target:
                boundary = mid
                if is_left:
                    right = mid - 1  # Continue searching left
                else:
                    left = mid + 1   # Continue searching right
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return boundary
    
    start = find_boundary(nums, target, True)
    if start == -1:
        return [-1, -1]
    
    end = find_boundary(nums, target, False)
    return [start, end]


if __name__ == "__main__":
    print("=== Binary Search Variations Tests ===")
    
    # Test search insert position
    print("1. Search Insert Position:")
    arr = [1, 3, 5, 6]
    print(f"Array: {arr}")
    assert search_insert_position(arr, 5) == 2
    assert search_insert_position(arr, 2) == 1
    assert search_insert_position(arr, 7) == 4
    assert search_insert_position(arr, 0) == 0
    print("✓ Search insert position works correctly")
    
    # Test find peak element
    print("\n2. Find Peak Element:")
    peak_arr1 = [1, 2, 3, 1]
    peak_arr2 = [1, 2, 1, 3, 5, 6, 4]
    peak_idx1 = find_peak_element(peak_arr1)
    peak_idx2 = find_peak_element(peak_arr2)
    print(f"Array {peak_arr1}, peak at index {peak_idx1} (value: {peak_arr1[peak_idx1]})")
    print(f"Array {peak_arr2}, peak at index {peak_idx2} (value: {peak_arr2[peak_idx2]})")
    print("✓ Find peak element works correctly")
    
    # Test 2D matrix search
    print("\n3. Search 2D Matrix:")
    matrix = [
        [1,  4,  7,  11],
        [2,  5,  8,  12],
        [3,  6,  9,  16],
        [10, 13, 14, 17]
    ]
    print("Matrix:")
    for row in matrix:
        print(f"  {row}")
    
    assert search_2d_matrix(matrix, 5) == True
    assert search_2d_matrix(matrix, 11) == True
    assert search_2d_matrix(matrix, 13) == True
    assert search_2d_matrix(matrix, 20) == False
    print("✓ 2D matrix search works correctly")
    
    # Test find closest elements
    print("\n4. Find Closest Elements:")
    closest_arr = [1, 2, 3, 4, 5]
    closest = find_closest_elements(closest_arr, 4, 3)
    print(f"Array: {closest_arr}, k=4, x=3")
    print(f"4 closest elements to 3: {closest}")
    assert closest == [1, 2, 3, 4]
    
    closest2 = find_closest_elements([1, 2, 3, 4, 5], 4, -1)
    print(f"4 closest elements to -1: {closest2}")
    assert closest2 == [1, 2, 3, 4]
    print("✓ Find closest elements works correctly")
    
    # Test integer square root
    print("\n5. Integer Square Root:")
    test_nums = [4, 8, 16, 25, 100]
    for num in test_nums:
        sqrt_result = sqrt_binary_search(num)
        actual_sqrt = int(math.sqrt(num))
        print(f"sqrt({num}) = {sqrt_result} (actual: {actual_sqrt})")
        assert sqrt_result == actual_sqrt
    print("✓ Integer square root works correctly")
    
    # Test search range
    print("\n6. Search Range:")
    range_arr = [5, 7, 7, 8, 8, 10]
    print(f"Array: {range_arr}")
    range_8 = search_range(range_arr, 8)
    range_7 = search_range(range_arr, 7)
    range_6 = search_range(range_arr, 6)
    
    print(f"Range of 8: {range_8}")
    print(f"Range of 7: {range_7}")
    print(f"Range of 6: {range_6}")
    
    assert range_8 == [3, 4]
    assert range_7 == [1, 2]
    assert range_6 == [-1, -1]
    print("✓ Search range works correctly")
    
    print("\n✅ All binary search variations tests passed!")