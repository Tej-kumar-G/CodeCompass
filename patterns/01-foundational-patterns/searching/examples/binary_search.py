def binary_search(arr, target):
    """
    Classic binary search on a sorted array.
    
    Args:
        arr: List[int] - Sorted array to search in
        target: int - Target value to find
    
    Returns:
        int: Index of target if found, -1 otherwise
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


def binary_search_recursive(arr, target, left=0, right=None):
    """
    Recursive implementation of binary search.
    
    Args:
        arr: List[int] - Sorted array to search in
        target: int - Target value to find
        left: int - Left boundary (inclusive)
        right: int - Right boundary (inclusive)
    
    Returns:
        int: Index of target if found, -1 otherwise
    
    Time Complexity: O(log n)
    Space Complexity: O(log n) due to recursion stack
    """
    if right is None:
        right = len(arr) - 1
    
    if left > right:
        return -1
    
    mid = left + (right - left) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


def find_first_occurrence(arr, target):
    """
    Find the first occurrence of target in a sorted array with duplicates.
    
    Args:
        arr: List[int] - Sorted array (may contain duplicates)
        target: int - Target value to find
    
    Returns:
        int: Index of first occurrence, -1 if not found
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1
    result = -1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            result = mid
            right = mid - 1  # Continue searching left for first occurrence
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result


def find_last_occurrence(arr, target):
    """
    Find the last occurrence of target in a sorted array with duplicates.
    
    Args:
        arr: List[int] - Sorted array (may contain duplicates)
        target: int - Target value to find
    
    Returns:
        int: Index of last occurrence, -1 if not found
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    left, right = 0, len(arr) - 1
    result = -1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            result = mid
            left = mid + 1  # Continue searching right for last occurrence
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result


if __name__ == "__main__":
    # Test cases for basic binary search
    test_arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    
    print("=== Binary Search Tests ===")
    print(f"Array: {test_arr}")
    
    # Test existing elements
    assert binary_search(test_arr, 7) == 3
    assert binary_search(test_arr, 1) == 0
    assert binary_search(test_arr, 19) == 9
    print("✓ Found existing elements correctly")
    
    # Test non-existing elements
    assert binary_search(test_arr, 4) == -1
    assert binary_search(test_arr, 20) == -1
    assert binary_search(test_arr, 0) == -1
    print("✓ Handled non-existing elements correctly")
    
    # Test recursive version
    assert binary_search_recursive(test_arr, 7) == 3
    assert binary_search_recursive(test_arr, 4) == -1
    print("✓ Recursive binary search works correctly")
    
    # Test with duplicates
    test_arr_duplicates = [1, 2, 2, 2, 3, 4, 4, 5, 5, 5, 5, 6]
    print(f"\n=== Tests with Duplicates ===")
    print(f"Array with duplicates: {test_arr_duplicates}")
    
    # Test first and last occurrence
    first_2 = find_first_occurrence(test_arr_duplicates, 2)
    last_2 = find_last_occurrence(test_arr_duplicates, 2)
    print(f"First occurrence of 2: index {first_2} (value: {test_arr_duplicates[first_2]})")
    print(f"Last occurrence of 2: index {last_2} (value: {test_arr_duplicates[last_2]})")
    
    first_5 = find_first_occurrence(test_arr_duplicates, 5)
    last_5 = find_last_occurrence(test_arr_duplicates, 5)
    print(f"First occurrence of 5: index {first_5} (value: {test_arr_duplicates[first_5]})")
    print(f"Last occurrence of 5: index {last_5} (value: {test_arr_duplicates[last_5]})")
    
    # Test non-existing in duplicates array
    assert find_first_occurrence(test_arr_duplicates, 7) == -1
    assert find_last_occurrence(test_arr_duplicates, 7) == -1
    print("✓ Handled non-existing elements in duplicates array")
    
    print("\n✅ All binary search tests passed!")