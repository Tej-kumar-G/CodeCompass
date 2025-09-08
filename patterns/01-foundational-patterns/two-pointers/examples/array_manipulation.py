def remove_duplicates_sorted(nums):
    """
    Remove duplicates from sorted array in-place, return new length.
    
    Args:
        nums: List[int] - Sorted array with possible duplicates
    
    Returns:
        int: Length of array after removing duplicates
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Note: Modifies the input array in-place
    """
    if not nums:
        return 0
    
    # First element is always unique
    write_index = 1
    
    for read_index in range(1, len(nums)):
        if nums[read_index] != nums[read_index - 1]:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_duplicates_at_most_twice(nums):
    """
    Remove duplicates from sorted array allowing at most 2 occurrences.
    
    Args:
        nums: List[int] - Sorted array with possible duplicates
    
    Returns:
        int: Length of array after removing excess duplicates
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if len(nums) <= 2:
        return len(nums)
    
    write_index = 2  # First two elements are always kept
    
    for read_index in range(2, len(nums)):
        # Keep element if it's different from element two positions back
        if nums[read_index] != nums[write_index - 2]:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_element(nums, val):
    """
    Remove all instances of val from array in-place, return new length.
    
    Args:
        nums: List[int] - Array of integers
        val: int - Value to remove
    
    Returns:
        int: Length of array after removing val
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    write_index = 0
    
    for read_index in range(len(nums)):
        if nums[read_index] != val:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def move_zeros_to_end(nums):
    """
    Move all zeros to the end while maintaining relative order of non-zeros.
    
    Args:
        nums: List[int] - Array of integers
    
    Returns:
        None: Modifies array in-place
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    write_index = 0
    
    # Move all non-zero elements to front
    for read_index in range(len(nums)):
        if nums[read_index] != 0:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    # Fill remaining positions with zeros
    while write_index < len(nums):
        nums[write_index] = 0
        write_index += 1


def sort_colors(nums):
    """
    Sort array of 0s, 1s, and 2s in-place (Dutch National Flag problem).
    
    Args:
        nums: List[int] - Array containing only 0, 1, 2
    
    Returns:
        None: Modifies array in-place
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    # Three pointers: low (boundary of 0s), mid (current), high (boundary of 2s)
    low = mid = 0
    high = len(nums) - 1
    
    while mid <= high:
        if nums[mid] == 0:
            # Swap with low boundary and advance both pointers
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            # 1 is in correct position, just advance mid
            mid += 1
        else:  # nums[mid] == 2
            # Swap with high boundary, advance high, don't advance mid
            # (need to check what was swapped from high)
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1


def reverse_string(s):
    """
    Reverse a string represented as list of characters in-place.
    
    Args:
        s: List[str] - List of characters
    
    Returns:
        None: Modifies list in-place
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left, right = 0, len(s) - 1
    
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1


def reverse_words_in_string(s):
    """
    Reverse words in a string while preserving word order.
    Each word is reversed, but word positions remain the same.
    
    Args:
        s: List[str] - List of characters representing a sentence
    
    Returns:
        None: Modifies list in-place
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    def reverse_range(start, end):
        while start < end:
            s[start], s[end] = s[end], s[start]
            start += 1
            end -= 1
    
    # First, reverse the entire string
    reverse_range(0, len(s) - 1)
    
    # Then reverse each word back to correct orientation
    start = 0
    for i in range(len(s)):
        if s[i] == ' ':
            reverse_range(start, i - 1)
            start = i + 1
    
    # Don't forget to reverse the last word
    reverse_range(start, len(s) - 1)


def container_with_most_water(height):
    """
    Find two lines that together with x-axis forms container holding most water.
    
    Args:
        height: List[int] - Array of non-negative integers representing heights
    
    Returns:
        int: Maximum area of water that can be contained
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left, right = 0, len(height) - 1
    max_area = 0
    
    while left < right:
        # Calculate current area
        width = right - left
        current_height = min(height[left], height[right])
        current_area = width * current_height
        max_area = max(max_area, current_area)
        
        # Move the pointer with smaller height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_area


def trapping_rain_water(height):
    """
    Calculate how much rain water can be trapped after raining.
    
    Args:
        height: List[int] - Array representing elevation map
    
    Returns:
        int: Total amount of trapped rain water
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if len(height) < 3:
        return 0
    
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    trapped_water = 0
    
    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                trapped_water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                trapped_water += right_max - height[right]
            right -= 1
    
    return trapped_water


if __name__ == "__main__":
    print("=== Array Manipulation with Two Pointers Tests ===")
    
    # Test remove duplicates
    print("1. Remove Duplicates from Sorted Array:")
    test_arr1 = [1, 1, 2, 2, 3, 4, 4, 5]
    original1 = test_arr1.copy()
    new_len1 = remove_duplicates_sorted(test_arr1)
    print(f"Original: {original1}")
    print(f"After removing duplicates: {test_arr1[:new_len1]} (length: {new_len1})")
    assert test_arr1[:new_len1] == [1, 2, 3, 4, 5]
    print("✓ Remove duplicates works correctly")
    
    # Test remove duplicates at most twice
    print("\n2. Remove Duplicates (At Most 2 Occurrences):")
    test_arr2 = [1, 1, 1, 2, 2, 3]
    original2 = test_arr2.copy()
    new_len2 = remove_duplicates_at_most_twice(test_arr2)
    print(f"Original: {original2}")
    print(f"After removing excess duplicates: {test_arr2[:new_len2]} (length: {new_len2})")
    assert test_arr2[:new_len2] == [1, 1, 2, 2, 3]
    print("✓ Remove duplicates (at most 2) works correctly")
    
    # Test remove element
    print("\n3. Remove Element:")
    test_arr3 = [3, 2, 2, 3, 4, 2, 1]
    original3 = test_arr3.copy()
    new_len3 = remove_element(test_arr3, 2)
    print(f"Original: {original3}, Remove: 2")
    print(f"After removing 2: {test_arr3[:new_len3]} (length: {new_len3})")
    assert sorted(test_arr3[:new_len3]) == [1, 3, 3, 4]
    print("✓ Remove element works correctly")
    
    # Test move zeros
    print("\n4. Move Zeros to End:")
    test_arr4 = [0, 1, 0, 3, 12]
    original4 = test_arr4.copy()
    move_zeros_to_end(test_arr4)
    print(f"Original: {original4}")
    print(f"After moving zeros: {test_arr4}")
    assert test_arr4 == [1, 3, 12, 0, 0]
    print("✓ Move zeros to end works correctly")
    
    # Test sort colors (Dutch National Flag)
    print("\n5. Sort Colors (0s, 1s, 2s):")
    test_arr5 = [2, 0, 2, 1, 1, 0]
    original5 = test_arr5.copy()
    sort_colors(test_arr5)
    print(f"Original: {original5}")
    print(f"After sorting: {test_arr5}")
    assert test_arr5 == [0, 0, 1, 1, 2, 2]
    print("✓ Sort colors works correctly")
    
    # Test reverse string
    print("\n6. Reverse String:")
    test_str = ['h', 'e', 'l', 'l', 'o']
    original_str = test_str.copy()
    reverse_string(test_str)
    print(f"Original: {''.join(original_str)}")
    print(f"Reversed: {''.join(test_str)}")
    assert test_str == ['o', 'l', 'l', 'e', 'h']
    print("✓ Reverse string works correctly")
    
    # Test reverse words in string
    print("\n7. Reverse Words in String:")
    test_words = list("the sky is blue")
    original_words = test_words.copy()
    reverse_words_in_string(test_words)
    print(f"Original: '{''.join(original_words)}'")
    print(f"Words reversed: '{''.join(test_words)}'")
    assert ''.join(test_words) == "eulb si yks eht"
    print("✓ Reverse words in string works correctly")
    
    # Test container with most water
    print("\n8. Container with Most Water:")
    heights1 = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    max_area = container_with_most_water(heights1)
    print(f"Heights: {heights1}")
    print(f"Maximum water area: {max_area}")
    assert max_area == 49  # Between indices 1 and 8: min(8,7) * (8-1) = 7 * 7 = 49
    print("✓ Container with most water works correctly")
    
    # Test trapping rain water
    print("\n9. Trapping Rain Water:")
    elevation = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    trapped = trapping_rain_water(elevation)
    print(f"Elevation map: {elevation}")
    print(f"Trapped water units: {trapped}")
    assert trapped == 6
    print("✓ Trapping rain water works correctly")
    
    print("\n✅ All array manipulation tests passed!")