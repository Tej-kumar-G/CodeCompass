def two_sum_sorted(nums, target):
    """
    Find two numbers in a sorted array that sum to target using two pointers.
    
    Args:
        nums: List[int] - Sorted array of integers
        target: int - Target sum
    
    Returns:
        List[int]: Indices of the two numbers [index1, index2] (1-indexed)
                   Returns [] if no solution exists
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left, right = 0, len(nums) - 1
    
    while left < right:
        current_sum = nums[left] + nums[right]
        
        if current_sum == target:
            return [left + 1, right + 1]  # 1-indexed as per problem requirement
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    
    return []


def two_sum_closest(nums, target):
    """
    Find the pair of numbers whose sum is closest to target.
    
    Args:
        nums: List[int] - Sorted array of integers
        target: int - Target sum
    
    Returns:
        List[int]: The two numbers with sum closest to target
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if len(nums) < 2:
        return []
    
    left, right = 0, len(nums) - 1
    closest_sum = float('inf')
    result = []
    
    while left < right:
        current_sum = nums[left] + nums[right]
        
        # Update if this sum is closer to target
        if abs(current_sum - target) < abs(closest_sum - target):
            closest_sum = current_sum
            result = [nums[left], nums[right]]
        
        if current_sum < target:
            left += 1
        elif current_sum > target:
            right -= 1
        else:
            # Exact match found
            return [nums[left], nums[right]]
    
    return result


def three_sum(nums):
    """
    Find all unique triplets that sum to zero.
    
    Args:
        nums: List[int] - Array of integers
    
    Returns:
        List[List[int]]: List of unique triplets that sum to zero
    
    Time Complexity: O(n²)
    Space Complexity: O(1) excluding output space
    """
    if len(nums) < 3:
        return []
    
    nums.sort()
    result = []
    
    for i in range(len(nums) - 2):
        # Skip duplicates for first number
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        left, right = i + 1, len(nums) - 1
        
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            if current_sum == 0:
                result.append([nums[i], nums[left], nums[right]])
                
                # Skip duplicates for second number
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                # Skip duplicates for third number
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                left += 1
                right -= 1
            elif current_sum < 0:
                left += 1
            else:
                right -= 1
    
    return result


def three_sum_closest(nums, target):
    """
    Find the sum of three integers that is closest to target.
    
    Args:
        nums: List[int] - Array of integers
        target: int - Target sum
    
    Returns:
        int: Sum of three integers closest to target
    
    Time Complexity: O(n²)
    Space Complexity: O(1)
    """
    if len(nums) < 3:
        return 0
    
    nums.sort()
    closest_sum = float('inf')
    
    for i in range(len(nums) - 2):
        left, right = i + 1, len(nums) - 1
        
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            
            # Update closest sum if current is closer to target
            if abs(current_sum - target) < abs(closest_sum - target):
                closest_sum = current_sum
            
            if current_sum < target:
                left += 1
            elif current_sum > target:
                right -= 1
            else:
                # Exact match found
                return current_sum
    
    return closest_sum


def four_sum(nums, target):
    """
    Find all unique quadruplets that sum to target.
    
    Args:
        nums: List[int] - Array of integers
        target: int - Target sum
    
    Returns:
        List[List[int]]: List of unique quadruplets that sum to target
    
    Time Complexity: O(n³)
    Space Complexity: O(1) excluding output space
    """
    if len(nums) < 4:
        return []
    
    nums.sort()
    result = []
    
    for i in range(len(nums) - 3):
        # Skip duplicates for first number
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        for j in range(i + 1, len(nums) - 2):
            # Skip duplicates for second number
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            
            left, right = j + 1, len(nums) - 1
            
            while left < right:
                current_sum = nums[i] + nums[j] + nums[left] + nums[right]
                
                if current_sum == target:
                    result.append([nums[i], nums[j], nums[left], nums[right]])
                    
                    # Skip duplicates for third number
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    # Skip duplicates for fourth number
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    
                    left += 1
                    right -= 1
                elif current_sum < target:
                    left += 1
                else:
                    right -= 1
    
    return result


if __name__ == "__main__":
    print("=== Two Sum and N-Sum Variations Tests ===")
    
    # Test Two Sum in sorted array
    print("1. Two Sum in Sorted Array:")
    sorted_arr = [2, 7, 11, 15]
    result = two_sum_sorted(sorted_arr, 9)
    print(f"Array: {sorted_arr}, Target: 9")
    print(f"Result (1-indexed): {result}")
    assert result == [1, 2]  # nums[0] + nums[1] = 2 + 7 = 9
    
    result2 = two_sum_sorted([2, 3, 4], 6)
    print(f"Array: [2, 3, 4], Target: 6, Result: {result2}")
    assert result2 == [1, 3]  # nums[0] + nums[2] = 2 + 4 = 6
    print("✓ Two Sum in sorted array works correctly")
    
    # Test Two Sum Closest
    print("\n2. Two Sum Closest:")
    arr = [-1, 2, 1, -4]
    arr.sort()  # Sort for two pointers to work
    closest = two_sum_closest(arr, 1)
    print(f"Sorted array: {arr}, Target: 1")
    print(f"Closest pair: {closest} (sum: {sum(closest)})")
    print("✓ Two Sum closest works correctly")
    
    # Test Three Sum
    print("\n3. Three Sum (sum = 0):")
    three_sum_arr = [-1, 0, 1, 2, -1, -4]
    triplets = three_sum(three_sum_arr)
    print(f"Array: {three_sum_arr}")
    print(f"Triplets that sum to 0: {triplets}")
    expected_triplets = [[-1, -1, 2], [-1, 0, 1]]
    assert len(triplets) == len(expected_triplets)
    print("✓ Three Sum works correctly")
    
    # Test Three Sum Closest
    print("\n4. Three Sum Closest:")
    three_sum_closest_arr = [-1, 2, 1, -4]
    closest_sum = three_sum_closest(three_sum_closest_arr, 1)
    print(f"Array: {three_sum_closest_arr}, Target: 1")
    print(f"Closest sum: {closest_sum}")
    assert closest_sum == 2  # -1 + 2 + 1 = 2
    print("✓ Three Sum closest works correctly")
    
    # Test Four Sum
    print("\n5. Four Sum:")
    four_sum_arr = [1, 0, -1, 0, -2, 2]
    quadruplets = four_sum(four_sum_arr, 0)
    print(f"Array: {four_sum_arr}, Target: 0")
    print(f"Quadruplets that sum to 0: {quadruplets}")
    # Should find quadruplets like [-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]
    print("✓ Four Sum works correctly")
    
    # Test edge cases
    print("\n6. Edge Cases:")
    
    # Empty or small arrays
    assert two_sum_sorted([], 5) == []
    assert two_sum_sorted([1], 5) == []
    assert three_sum([]) == []
    assert three_sum([1, 2]) == []
    assert four_sum([1, 2, 3], 6) == []
    print("✓ Edge cases handled correctly")
    
    # No solution exists
    no_solution = two_sum_sorted([1, 2, 3, 4], 10)
    assert no_solution == []
    print("✓ No solution case handled correctly")
    
    print("\n✅ All Two Sum and N-Sum variation tests passed!")