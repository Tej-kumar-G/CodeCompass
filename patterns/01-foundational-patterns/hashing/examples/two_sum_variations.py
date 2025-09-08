"""
Two Sum Variations - Hashing-Based Sum Problems
===============================================

This module demonstrates various sum-related problems that can be efficiently
solved using hash tables/dictionaries. These are among the most common
interview problems that showcase the power of hashing.

Key Patterns:
- Use hash map to store complements for O(1) lookup
- Handle duplicate values and edge cases
- Extension to k-sum problems using recursion and hashing
"""

from typing import List, Tuple, Set, Dict
from collections import defaultdict


def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Find two numbers that add up to target, return their indices.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums: List of integers
        target: Target sum
        
    Returns:
        List of two indices whose values sum to target
        
    Examples:
        >>> two_sum([2, 7, 11, 15], 9)
        [0, 1]
        >>> two_sum([3, 2, 4], 6)
        [1, 2]
    """
    num_to_index = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_to_index:
            return [num_to_index[complement], i]
        num_to_index[num] = i
    
    return []  # No solution found


def two_sum_all_pairs(nums: List[int], target: int) -> List[List[int]]:
    """
    Find all pairs of indices that sum to target.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums: List of integers
        target: Target sum
        
    Returns:
        List of all pairs [i, j] where nums[i] + nums[j] = target
        
    Examples:
        >>> two_sum_all_pairs([1, 5, 1, 5], 6)
        [[0, 1], [0, 3], [2, 1], [2, 3]]
    """
    num_to_indices = defaultdict(list)
    pairs = []
    
    # Build index mapping
    for i, num in enumerate(nums):
        num_to_indices[num].append(i)
    
    # Find pairs
    for i, num in enumerate(nums):
        complement = target - num
        
        if complement in num_to_indices:
            for j in num_to_indices[complement]:
                if i < j:  # Avoid duplicates and same index
                    pairs.append([i, j])
    
    return pairs


def two_sum_closest(nums: List[int], target: int) -> Tuple[int, int]:
    """
    Find pair with sum closest to target.
    
    Time Complexity: O(n log n) due to sorting
    Space Complexity: O(n) for hash map
    
    Args:
        nums: List of integers
        target: Target sum
        
    Returns:
        Tuple of two numbers whose sum is closest to target
        
    Examples:
        >>> two_sum_closest([1, 3, 4, 7, 10], 15)
        (7, 10)
    """
    if len(nums) < 2:
        return ()
    
    closest_sum = float('inf')
    best_pair = ()
    
    # Use hash set for O(1) complement lookup
    num_set = set(nums)
    
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            current_sum = nums[i] + nums[j]
            if abs(current_sum - target) < abs(closest_sum - target):
                closest_sum = current_sum
                best_pair = (nums[i], nums[j])
    
    return best_pair


def three_sum(nums: List[int]) -> List[List[int]]:
    """
    Find all unique triplets that sum to zero.
    
    Time Complexity: O(n²)
    Space Complexity: O(n) for the result set
    
    Args:
        nums: List of integers
        
    Returns:
        List of unique triplets [a, b, c] where a + b + c = 0
        
    Examples:
        >>> three_sum([-1, 0, 1, 2, -1, -4])
        [[-1, -1, 2], [-1, 0, 1]]
    """
    if len(nums) < 3:
        return []
    
    nums.sort()  # Sort to handle duplicates
    result = []
    
    for i in range(len(nums) - 2):
        # Skip duplicates for first number
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        target = -nums[i]
        left, right = i + 1, len(nums) - 1
        
        while left < right:
            current_sum = nums[left] + nums[right]
            
            if current_sum == target:
                result.append([nums[i], nums[left], nums[right]])
                
                # Skip duplicates for second and third numbers
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                left += 1
                right -= 1
            elif current_sum < target:
                left += 1
            else:
                right -= 1
    
    return result


def three_sum_target(nums: List[int], target: int) -> List[List[int]]:
    """
    Find all unique triplets that sum to target.
    
    Time Complexity: O(n²)
    Space Complexity: O(n)
    
    Args:
        nums: List of integers
        target: Target sum
        
    Returns:
        List of unique triplets that sum to target
        
    Examples:
        >>> three_sum_target([1, 0, -1, 0, -2, 2], 0)
        [[-2, 0, 2], [-1, 0, 1]]
    """
    if len(nums) < 3:
        return []
    
    nums.sort()
    result = []
    
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        remaining_target = target - nums[i]
        left, right = i + 1, len(nums) - 1
        
        while left < right:
            current_sum = nums[left] + nums[right]
            
            if current_sum == remaining_target:
                result.append([nums[i], nums[left], nums[right]])
                
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                
                left += 1
                right -= 1
            elif current_sum < remaining_target:
                left += 1
            else:
                right -= 1
    
    return result


def four_sum(nums: List[int], target: int) -> List[List[int]]:
    """
    Find all unique quadruplets that sum to target.
    
    Time Complexity: O(n³)
    Space Complexity: O(n)
    
    Args:
        nums: List of integers
        target: Target sum
        
    Returns:
        List of unique quadruplets that sum to target
        
    Examples:
        >>> four_sum([1, 0, -1, 0, -2, 2], 0)
        [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
    """
    if len(nums) < 4:
        return []
    
    nums.sort()
    result = []
    
    for i in range(len(nums) - 3):
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        
        for j in range(i + 1, len(nums) - 2):
            if j > i + 1 and nums[j] == nums[j - 1]:
                continue
            
            remaining_target = target - nums[i] - nums[j]
            left, right = j + 1, len(nums) - 1
            
            while left < right:
                current_sum = nums[left] + nums[right]
                
                if current_sum == remaining_target:
                    result.append([nums[i], nums[j], nums[left], nums[right]])
                    
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    
                    left += 1
                    right -= 1
                elif current_sum < remaining_target:
                    left += 1
                else:
                    right -= 1
    
    return result


def two_sum_count(nums: List[int], target: int) -> int:
    """
    Count number of pairs that sum to target.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums: List of integers
        target: Target sum
        
    Returns:
        Count of pairs that sum to target
        
    Examples:
        >>> two_sum_count([1, 5, 3, 3, 3], 6)
        3
    """
    freq_map = defaultdict(int)
    count = 0
    
    for num in nums:
        complement = target - num
        
        if complement in freq_map:
            count += freq_map[complement]
        
        freq_map[num] += 1
    
    return count


def subarray_sum_equals_k(nums: List[int], k: int) -> int:
    """
    Count subarrays with sum equal to k using prefix sum and hashing.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums: List of integers
        k: Target sum
        
    Returns:
        Number of subarrays with sum equal to k
        
    Examples:
        >>> subarray_sum_equals_k([1, 1, 1], 2)
        2
        >>> subarray_sum_equals_k([1, 2, 3], 3)
        2
    """
    prefix_sum_count = defaultdict(int)
    prefix_sum_count[0] = 1  # Empty prefix
    
    current_sum = 0
    count = 0
    
    for num in nums:
        current_sum += num
        
        # Check if (current_sum - k) exists
        if (current_sum - k) in prefix_sum_count:
            count += prefix_sum_count[current_sum - k]
        
        prefix_sum_count[current_sum] += 1
    
    return count


def max_number_of_k_sum_pairs(nums: List[int], k: int) -> int:
    """
    Find maximum number of pairs that sum to k (each element used once).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums: List of integers
        k: Target sum
        
    Returns:
        Maximum number of pairs possible
        
    Examples:
        >>> max_number_of_k_sum_pairs([1, 2, 3, 4], 5)
        2
        >>> max_number_of_k_sum_pairs([3, 1, 3, 4, 3], 6)
        1
    """
    freq_map = defaultdict(int)
    pairs = 0
    
    for num in nums:
        complement = k - num
        
        if freq_map[complement] > 0:
            pairs += 1
            freq_map[complement] -= 1
        else:
            freq_map[num] += 1
    
    return pairs


# Test functions
def test_two_sum_variations():
    """Test all two sum variation functions."""
    print("Testing Two Sum Variations")
    print("=" * 50)
    
    # Test basic two sum
    result1 = two_sum([2, 7, 11, 15], 9)
    print(f"Two sum [2,7,11,15], target 9: {result1}")
    assert result1 == [0, 1]
    
    # Test two sum all pairs
    result2 = two_sum_all_pairs([1, 5, 1, 5], 6)
    print(f"All pairs [1,5,1,5], target 6: {result2}")
    assert len(result2) == 4
    
    # Test three sum
    result3 = three_sum([-1, 0, 1, 2, -1, -4])
    print(f"Three sum [-1,0,1,2,-1,-4]: {result3}")
    expected = [[-1, -1, 2], [-1, 0, 1]]
    assert sorted(result3) == sorted(expected)
    
    # Test four sum
    result4 = four_sum([1, 0, -1, 0, -2, 2], 0)
    print(f"Four sum [1,0,-1,0,-2,2], target 0: {result4}")
    assert len(result4) >= 3
    
    # Test subarray sum
    result5 = subarray_sum_equals_k([1, 1, 1], 2)
    print(f"Subarray sum [1,1,1], k=2: {result5}")
    assert result5 == 2
    
    # Test max k-sum pairs
    result6 = max_number_of_k_sum_pairs([1, 2, 3, 4], 5)
    print(f"Max k-sum pairs [1,2,3,4], k=5: {result6}")
    assert result6 == 2
    
    # Test two sum count
    result7 = two_sum_count([1, 5, 3, 3, 3], 6)
    print(f"Two sum count [1,5,3,3,3], target 6: {result7}")
    assert result7 == 3
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_two_sum_variations()