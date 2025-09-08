"""
Permutations - Backtracking Algorithms
=====================================

This module demonstrates backtracking algorithms for generating permutations
with various constraints and optimizations. These problems showcase recursive
decision making and state management in backtracking.

Key Concepts:
- Swapping technique for in-place permutation generation
- Handling duplicates with sorting and pruning
- Constraint satisfaction with visited tracking
- Next permutation algorithm for lexicographic ordering
"""

from typing import List, Set
import copy


def generate_permutations(nums: List[int]) -> List[List[int]]:
    """
    Generate all permutations of unique numbers using backtracking.
    
    Time Complexity: O(n! * n) - n! permutations, each taking O(n) to copy
    Space Complexity: O(n! * n) - space for storing all permutations
    
    Args:
        nums: List of unique integers
        
    Returns:
        List of all possible permutations
        
    Examples:
        >>> generate_permutations([1, 2, 3])
        [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    result = []
    
    def backtrack(current_perm: List[int], remaining: List[int]):
        # Base case: no more elements to add
        if not remaining:
            result.append(current_perm[:])  # Make a copy
            return
        
        # Try each remaining element as next choice
        for i in range(len(remaining)):
            # Choose
            current_perm.append(remaining[i])
            new_remaining = remaining[:i] + remaining[i+1:]
            
            # Recurse
            backtrack(current_perm, new_remaining)
            
            # Backtrack (undo choice)
            current_perm.pop()
    
    backtrack([], nums)
    return result


def generate_permutations_visited(nums: List[int]) -> List[List[int]]:
    """
    Generate permutations using visited array approach.
    
    Time Complexity: O(n! * n)
    Space Complexity: O(n! * n)
    """
    result = []
    visited = [False] * len(nums)
    
    def backtrack(current_perm: List[int]):
        if len(current_perm) == len(nums):
            result.append(current_perm[:])
            return
        
        for i in range(len(nums)):
            if not visited[i]:
                # Choose
                visited[i] = True
                current_perm.append(nums[i])
                
                # Recurse
                backtrack(current_perm)
                
                # Backtrack
                current_perm.pop()
                visited[i] = False
    
    backtrack([])
    return result


def generate_permutations_swap(nums: List[int]) -> List[List[int]]:
    """
    Generate permutations using in-place swapping technique.
    
    Time Complexity: O(n! * n)
    Space Complexity: O(n!) - only for result storage
    
    This is more memory efficient as it modifies the input array in-place.
    """
    result = []
    
    def backtrack(start: int):
        # Base case: fixed all positions
        if start == len(nums):
            result.append(nums[:])  # Make a copy
            return
        
        # Try each element from start to end as the element at position start
        for i in range(start, len(nums)):
            # Swap to put nums[i] at position start
            nums[start], nums[i] = nums[i], nums[start]
            
            # Recurse for remaining positions
            backtrack(start + 1)
            
            # Backtrack (restore original order)
            nums[start], nums[i] = nums[i], nums[start]
    
    backtrack(0)
    return result


def permutations_with_duplicates(nums: List[int]) -> List[List[int]]:
    """
    Generate all unique permutations from array that may contain duplicates.
    
    Time Complexity: O(n! * n)
    Space Complexity: O(n! * n)
    
    Args:
        nums: List of integers (may contain duplicates)
        
    Returns:
        List of unique permutations
        
    Examples:
        >>> permutations_with_duplicates([1, 1, 2])
        [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    """
    nums.sort()  # Sort to group duplicates together
    result = []
    visited = [False] * len(nums)
    
    def backtrack(current_perm: List[int]):
        if len(current_perm) == len(nums):
            result.append(current_perm[:])
            return
        
        for i in range(len(nums)):
            # Skip if already used
            if visited[i]:
                continue
            
            # Skip duplicates: if current element equals previous and
            # previous element is not used, skip current
            if i > 0 and nums[i] == nums[i-1] and not visited[i-1]:
                continue
            
            # Choose
            visited[i] = True
            current_perm.append(nums[i])
            
            # Recurse
            backtrack(current_perm)
            
            # Backtrack
            current_perm.pop()
            visited[i] = False
    
    backtrack([])
    return result


def next_permutation(nums: List[int]) -> None:
    """
    Find the next lexicographically greater permutation in-place.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Args:
        nums: List to modify in-place
        
    Examples:
        >>> nums = [1, 2, 3]; next_permutation(nums); nums
        [1, 3, 2]
        >>> nums = [3, 2, 1]; next_permutation(nums); nums
        [1, 2, 3]
    """
    # Find the largest index i such that nums[i] < nums[i + 1]
    i = len(nums) - 2
    while i >= 0 and nums[i] >= nums[i + 1]:
        i -= 1
    
    if i >= 0:  # If such index exists
        # Find the largest index j such that nums[i] < nums[j]
        j = len(nums) - 1
        while nums[j] <= nums[i]:
            j -= 1
        
        # Swap nums[i] and nums[j]
        nums[i], nums[j] = nums[j], nums[i]
    
    # Reverse the suffix starting at index i + 1
    nums[i + 1:] = reversed(nums[i + 1:])


def kth_permutation(n: int, k: int) -> str:
    """
    Find the kth permutation of numbers 1 to n.
    
    Time Complexity: O(n²)
    Space Complexity: O(n)
    
    Args:
        n: Range of numbers [1, n]
        k: Target permutation index (1-indexed)
        
    Returns:
        String representation of kth permutation
        
    Examples:
        >>> kth_permutation(3, 3)
        '213'
        >>> kth_permutation(4, 9)
        '2314'
    """
    from math import factorial
    
    # Available numbers
    numbers = list(range(1, n + 1))
    result = []
    k -= 1  # Convert to 0-indexed
    
    for i in range(n):
        # Calculate factorial for remaining positions
        fact = factorial(n - 1 - i)
        
        # Determine which number should be at current position
        index = k // fact
        result.append(str(numbers[index]))
        
        # Remove selected number and update k
        numbers.pop(index)
        k %= fact
    
    return ''.join(result)


def permute_string(s: str) -> List[str]:
    """
    Generate all permutations of characters in string.
    
    Time Complexity: O(n! * n)
    Space Complexity: O(n! * n)
    
    Args:
        s: Input string
        
    Returns:
        List of all string permutations
        
    Examples:
        >>> sorted(permute_string("abc"))
        ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
    """
    chars = list(s)
    result = []
    
    def backtrack(start: int):
        if start == len(chars):
            result.append(''.join(chars))
            return
        
        for i in range(start, len(chars)):
            chars[start], chars[i] = chars[i], chars[start]
            backtrack(start + 1)
            chars[start], chars[i] = chars[i], chars[start]
    
    backtrack(0)
    return result


def word_break_ii(s: str, word_dict: List[str]) -> List[str]:
    """
    Return all possible sentences from word break using backtracking.
    
    Time Complexity: O(2^n) in worst case
    Space Complexity: O(2^n * n)
    
    Args:
        s: Input string
        word_dict: Dictionary of valid words
        
    Returns:
        List of all possible sentences
        
    Examples:
        >>> word_break_ii("catsanddog", ["cat","cats","and","sand","dog"])
        ['cats and dog', 'cat sand dog']
    """
    word_set = set(word_dict)
    result = []
    
    def backtrack(start: int, current_sentence: List[str]):
        if start == len(s):
            result.append(' '.join(current_sentence))
            return
        
        # Try all possible words starting at current position
        for end in range(start + 1, len(s) + 1):
            word = s[start:end]
            if word in word_set:
                current_sentence.append(word)
                backtrack(end, current_sentence)
                current_sentence.pop()
    
    backtrack(0, [])
    return result


def palindrome_partitioning(s: str) -> List[List[str]]:
    """
    Partition string such that every substring is a palindrome.
    
    Time Complexity: O(2^n * n)
    Space Complexity: O(2^n * n)
    
    Args:
        s: Input string
        
    Returns:
        List of all palindrome partitions
        
    Examples:
        >>> palindrome_partitioning("aab")
        [['a', 'a', 'b'], ['aa', 'b']]
    """
    def is_palindrome(string: str) -> bool:
        return string == string[::-1]
    
    result = []
    
    def backtrack(start: int, current_partition: List[str]):
        if start == len(s):
            result.append(current_partition[:])
            return
        
        # Try all possible substrings starting at current position
        for end in range(start + 1, len(s) + 1):
            substring = s[start:end]
            if is_palindrome(substring):
                current_partition.append(substring)
                backtrack(end, current_partition)
                current_partition.pop()
    
    backtrack(0, [])
    return result


def generate_permutations_iterative(nums: List[int]) -> List[List[int]]:
    """
    Generate all permutations iteratively using next_permutation concept.
    
    Time Complexity: O(n! * n)
    Space Complexity: O(n! * n)
    """
    nums.sort()  # Start with lexicographically smallest
    result = [nums[:]]  # Add first permutation
    
    while True:
        # Find next permutation
        nums_copy = nums[:]
        next_permutation(nums_copy)
        
        # If we've cycled back to the beginning, we're done
        if nums_copy == sorted(nums):
            break
        
        result.append(nums_copy[:])
        nums = nums_copy
    
    return result


# Test functions
def test_permutations():
    """Test all permutation functions."""
    print("Testing Permutations")
    print("=" * 50)
    
    # Test basic permutations
    perms = generate_permutations([1, 2, 3])
    print(f"Permutations of [1,2,3]: {len(perms)} permutations")
    assert len(perms) == 6  # 3!
    
    # Test permutations with duplicates
    perms_dup = permutations_with_duplicates([1, 1, 2])
    print(f"Unique permutations of [1,1,2]: {perms_dup}")
    assert len(perms_dup) == 3
    
    # Test next permutation
    nums = [1, 2, 3]
    next_permutation(nums)
    print(f"Next permutation of [1,2,3]: {nums}")
    assert nums == [1, 3, 2]
    
    # Test kth permutation
    kth = kth_permutation(3, 3)
    print(f"3rd permutation of [1,2,3]: {kth}")
    assert kth == "213"
    
    # Test string permutations
    str_perms = permute_string("ab")
    print(f"String permutations of 'ab': {str_perms}")
    assert len(str_perms) == 2
    
    # Test word break
    sentences = word_break_ii("catsanddog", ["cat", "cats", "and", "sand", "dog"])
    print(f"Word break sentences: {sentences}")
    assert len(sentences) >= 2
    
    # Test palindrome partitioning
    partitions = palindrome_partitioning("aab")
    print(f"Palindrome partitions of 'aab': {partitions}")
    assert len(partitions) == 2
    
    # Test swap-based permutations
    nums2 = [1, 2, 3]
    perms_swap = generate_permutations_swap(nums2)
    print(f"Swap-based permutations: {len(perms_swap)} permutations")
    assert len(perms_swap) == 6
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_permutations()