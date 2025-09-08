def search_rotated_array(nums, target):
    """
    Search for target in a rotated sorted array.
    
    Args:
        nums: List[int] - Rotated sorted array (no duplicates)
        target: int - Target value to find
    
    Returns:
        int: Index of target if found, -1 otherwise
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Example: [4,5,6,7,0,1,2] rotated at index 4
    """
    if not nums:
        return -1
    
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        
        # Check if left half is sorted
        if nums[left] <= nums[mid]:
            # Target is in the left sorted half
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            # Right half is sorted
            # Target is in the right sorted half
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return -1


def search_rotated_array_with_duplicates(nums, target):
    """
    Search for target in a rotated sorted array that may contain duplicates.
    
    Args:
        nums: List[int] - Rotated sorted array (may contain duplicates)
        target: int - Target value to find
    
    Returns:
        bool: True if target exists, False otherwise
    
    Time Complexity: O(log n) average, O(n) worst case (when all elements are same)
    Space Complexity: O(1)
    """
    if not nums:
        return False
    
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return True
        
        # Handle duplicates: when nums[left] == nums[mid] == nums[right]
        if nums[left] == nums[mid] == nums[right]:
            left += 1
            right -= 1
        elif nums[left] <= nums[mid]:
            # Left half is sorted
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            # Right half is sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return False


def find_minimum_rotated_array(nums):
    """
    Find the minimum element in a rotated sorted array.
    
    Args:
        nums: List[int] - Rotated sorted array (no duplicates)
    
    Returns:
        int: Minimum element in the array
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    if not nums:
        return None
    
    left, right = 0, len(nums) - 1
    
    # Array is not rotated
    if nums[left] < nums[right]:
        return nums[left]
    
    while left < right:
        mid = left + (right - left) // 2
        
        # Minimum is in the right half
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            # Minimum is in the left half (including mid)
            right = mid
    
    return nums[left]


def find_rotation_point(nums):
    """
    Find the index of the rotation point (minimum element) in a rotated sorted array.
    
    Args:
        nums: List[int] - Rotated sorted array (no duplicates)
    
    Returns:
        int: Index of the minimum element (rotation point)
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    if not nums:
        return -1
    
    left, right = 0, len(nums) - 1
    
    # Array is not rotated
    if nums[left] < nums[right]:
        return left
    
    while left < right:
        mid = left + (right - left) // 2
        
        # Minimum is in the right half
        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            # Minimum is in the left half (including mid)
            right = mid
    
    return left


if __name__ == "__main__":
    # Test cases for rotated array search
    print("=== Search in Rotated Array Tests ===")
    
    # Test case 1: Basic rotated array
    rotated_arr1 = [4, 5, 6, 7, 0, 1, 2]
    print(f"Array: {rotated_arr1}")
    
    assert search_rotated_array(rotated_arr1, 0) == 4
    assert search_rotated_array(rotated_arr1, 7) == 3
    assert search_rotated_array(rotated_arr1, 3) == -1
    print("✓ Basic rotated array search works correctly")
    
    # Test case 2: Array rotated at different points
    rotated_arr2 = [7, 0, 1, 2, 4, 5, 6]
    assert search_rotated_array(rotated_arr2, 0) == 1
    assert search_rotated_array(rotated_arr2, 6) == 6
    print("✓ Different rotation point works correctly")
    
    # Test case 3: No rotation
    no_rotation = [1, 2, 3, 4, 5]
    assert search_rotated_array(no_rotation, 3) == 2
    assert search_rotated_array(no_rotation, 6) == -1
    print("✓ Non-rotated array works correctly")
    
    # Test case 4: Array with duplicates
    print(f"\n=== Search in Rotated Array with Duplicates ===")
    duplicates_arr = [2, 5, 6, 0, 0, 1, 2]
    print(f"Array with duplicates: {duplicates_arr}")
    
    assert search_rotated_array_with_duplicates(duplicates_arr, 0) == True
    assert search_rotated_array_with_duplicates(duplicates_arr, 3) == False
    print("✓ Rotated array with duplicates works correctly")
    
    # Test edge case: all elements same
    all_same = [1, 1, 1, 1, 1]
    assert search_rotated_array_with_duplicates(all_same, 1) == True
    assert search_rotated_array_with_duplicates(all_same, 2) == False
    print("✓ Array with all same elements works correctly")
    
    # Test minimum element finding
    print(f"\n=== Find Minimum in Rotated Array ===")
    print(f"Array: {rotated_arr1}")
    min_val = find_minimum_rotated_array(rotated_arr1)
    rotation_idx = find_rotation_point(rotated_arr1)
    print(f"Minimum element: {min_val}")
    print(f"Rotation point index: {rotation_idx}")
    
    assert min_val == 0
    assert rotation_idx == 4
    assert rotated_arr1[rotation_idx] == min_val
    print("✓ Minimum finding works correctly")
    
    # Test with no rotation
    min_val_no_rot = find_minimum_rotated_array(no_rotation)
    rotation_idx_no_rot = find_rotation_point(no_rotation)
    assert min_val_no_rot == 1
    assert rotation_idx_no_rot == 0
    print("✓ Minimum finding with no rotation works correctly")
    
    print("\n✅ All rotated array search tests passed!")