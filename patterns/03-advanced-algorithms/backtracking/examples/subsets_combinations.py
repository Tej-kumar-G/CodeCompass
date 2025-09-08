"""
Subsets and Combinations - Backtracking Patterns
===============================================

This module demonstrates backtracking algorithms for generating subsets,
combinations, and power sets. These problems showcase the fundamental
backtracking pattern of making choices, exploring, and backtracking.

Key Concepts:
- Decision tree exploration with include/exclude choices
- Pruning for optimization and duplicate handling
- Iterative vs recursive approaches
- Lexicographic ordering
"""

from typing import List, Set
import copy


def generate_subsets(nums: List[int]) -> List[List[int]]:
    """
    Generate all possible subsets (power set) using backtracking.
    
    Time Complexity: O(2^n * n) - 2^n subsets, each taking O(n) to copy
    Space Complexity: O(2^n * n) - space for storing all subsets
    
    Args:
        nums: List of unique integers
        
    Returns:
        List of all possible subsets
        
    Examples:
        >>> generate_subsets([1, 2, 3])
        [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
    """
    result = []
    
    def backtrack(start: int, current_subset: List[int]):
        # Add current subset to result
        result.append(current_subset[:])  # Make a copy
        
        # Try adding each remaining element
        for i in range(start, len(nums)):
            current_subset.append(nums[i])
            backtrack(i + 1, current_subset)
            current_subset.pop()  # Backtrack
    
    backtrack(0, [])
    return result


def generate_subsets_iterative(nums: List[int]) -> List[List[int]]:
    """
    Generate all subsets using iterative bit manipulation approach.
    
    Time Complexity: O(2^n * n)
    Space Complexity: O(2^n * n)
    """
    n = len(nums)
    result = []
    
    # Generate all possible bitmasks from 0 to 2^n - 1
    for mask in range(1 << n):  # 2^n possibilities
        subset = []
        for i in range(n):
            # Check if i-th bit is set in mask
            if mask & (1 << i):
                subset.append(nums[i])
        result.append(subset)
    
    return result


def subsets_with_duplicates(nums: List[int]) -> List[List[int]]:
    """
    Generate all subsets from array that may contain duplicates.
    
    Time Complexity: O(2^n * n)
    Space Complexity: O(2^n * n)
    
    Args:
        nums: List of integers (may contain duplicates)
        
    Returns:
        List of unique subsets
        
    Examples:
        >>> subsets_with_duplicates([1, 2, 2])
        [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
    """
    nums.sort()  # Sort to handle duplicates
    result = []
    
    def backtrack(start: int, current_subset: List[int]):
        result.append(current_subset[:])
        
        for i in range(start, len(nums)):
            # Skip duplicates: if current element equals previous and
            # we haven't used the previous element in this position
            if i > start and nums[i] == nums[i - 1]:
                continue
            
            current_subset.append(nums[i])
            backtrack(i + 1, current_subset)
            current_subset.pop()
    
    backtrack(0, [])
    return result


def generate_combinations(n: int, k: int) -> List[List[int]]:
    """
    Generate all combinations of k numbers chosen from range [1, n].
    
    Time Complexity: O(C(n,k) * k) - C(n,k) combinations, each taking O(k) to copy
    Space Complexity: O(C(n,k) * k)
    
    Args:
        n: Upper bound of range [1, n]
        k: Number of elements to choose
        
    Returns:
        List of all k-combinations
        
    Examples:
        >>> generate_combinations(4, 2)
        [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
    """
    result = []
    
    def backtrack(start: int, current_combo: List[int]):
        # Base case: combination is complete
        if len(current_combo) == k:
            result.append(current_combo[:])
            return
        
        # Pruning: if not enough elements left to complete combination
        remaining_needed = k - len(current_combo)
        remaining_available = n - start + 1
        if remaining_available < remaining_needed:
            return
        
        # Try each number from start to n
        for i in range(start, n + 1):
            current_combo.append(i)
            backtrack(i + 1, current_combo)
            current_combo.pop()
    
    backtrack(1, [])
    return result


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """
    Find all combinations where candidates sum to target (reuse allowed).
    
    Time Complexity: O(N^(T/M)) where N=len(candidates), T=target, M=minimal candidate
    Space Complexity: O(T/M) for recursion depth
    
    Args:
        candidates: List of unique positive integers
        target: Target sum
        
    Returns:
        List of combinations that sum to target
        
    Examples:
        >>> combination_sum([2, 3, 6, 7], 7)
        [[2, 2, 3], [7]]
    """
    result = []
    candidates.sort()  # Sort for optimization
    
    def backtrack(start: int, current_combo: List[int], remaining: int):
        if remaining == 0:
            result.append(current_combo[:])
            return
        
        if remaining < 0:
            return
        
        for i in range(start, len(candidates)):
            # Pruning: if current candidate is larger than remaining, skip rest
            if candidates[i] > remaining:
                break
            
            current_combo.append(candidates[i])
            # Can reuse same number, so pass i (not i+1)
            backtrack(i, current_combo, remaining - candidates[i])
            current_combo.pop()
    
    backtrack(0, [], target)
    return result


def combination_sum_ii(candidates: List[int], target: int) -> List[List[int]]:
    """
    Find combinations that sum to target (no reuse, may have duplicates).
    
    Time Complexity: O(2^n)
    Space Complexity: O(target) for recursion depth
    
    Args:
        candidates: List of integers (may contain duplicates)
        target: Target sum
        
    Returns:
        List of unique combinations that sum to target
        
    Examples:
        >>> combination_sum_ii([10, 1, 2, 7, 6, 1, 5], 8)
        [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    """
    candidates.sort()
    result = []
    
    def backtrack(start: int, current_combo: List[int], remaining: int):
        if remaining == 0:
            result.append(current_combo[:])
            return
        
        for i in range(start, len(candidates)):
            # Skip duplicates at same level
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            
            if candidates[i] > remaining:
                break
            
            current_combo.append(candidates[i])
            backtrack(i + 1, current_combo, remaining - candidates[i])
            current_combo.pop()
    
    backtrack(0, [], target)
    return result


def generate_parentheses(n: int) -> List[str]:
    """
    Generate all combinations of well-formed parentheses with n pairs.
    
    Time Complexity: O(4^n / sqrt(n)) - Catalan number
    Space Complexity: O(4^n / sqrt(n))
    
    Args:
        n: Number of pairs of parentheses
        
    Returns:
        List of all valid parentheses combinations
        
    Examples:
        >>> generate_parentheses(3)
        ['((()))', '(()())', '(())()', '()(())', '()()()']
    """
    result = []
    
    def backtrack(current: str, open_count: int, close_count: int):
        # Base case: used all n pairs
        if len(current) == 2 * n:
            result.append(current)
            return
        
        # Add opening parenthesis if we can
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)
        
        # Add closing parenthesis if it won't exceed opening count
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)
    
    backtrack('', 0, 0)
    return result


def letter_combinations(digits: str) -> List[str]:
    """
    Generate all letter combinations for phone number digits.
    
    Time Complexity: O(4^n * n) where n is length of digits
    Space Complexity: O(4^n * n)
    
    Args:
        digits: String of digits 2-9
        
    Returns:
        List of all possible letter combinations
        
    Examples:
        >>> letter_combinations("23")
        ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
    """
    if not digits:
        return []
    
    digit_to_letters = {
        '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
        '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }
    
    result = []
    
    def backtrack(index: int, current_combo: str):
        if index == len(digits):
            result.append(current_combo)
            return
        
        current_digit = digits[index]
        for letter in digit_to_letters[current_digit]:
            backtrack(index + 1, current_combo + letter)
    
    backtrack(0, '')
    return result


def restore_ip_addresses(s: str) -> List[str]:
    """
    Generate all possible valid IP addresses from string.
    
    Time Complexity: O(1) - bounded by constant number of possibilities
    Space Complexity: O(1)
    
    Args:
        s: String of digits
        
    Returns:
        List of all valid IP addresses
        
    Examples:
        >>> restore_ip_addresses("25525511135")
        ['255.255.11.135', '255.255.111.35']
    """
    result = []
    
    def is_valid_part(part: str) -> bool:
        if not part or len(part) > 3:
            return False
        if len(part) > 1 and part[0] == '0':  # No leading zeros
            return False
        return 0 <= int(part) <= 255
    
    def backtrack(start: int, parts: List[str]):
        if len(parts) == 4:
            if start == len(s):
                result.append('.'.join(parts))
            return
        
        # Try different lengths for current part
        for length in range(1, 4):
            if start + length > len(s):
                break
            
            part = s[start:start + length]
            if is_valid_part(part):
                parts.append(part)
                backtrack(start + length, parts)
                parts.pop()
    
    backtrack(0, [])
    return result


# Test functions
def test_subsets_combinations():
    """Test all subset and combination functions."""
    print("Testing Subsets and Combinations")
    print("=" * 50)
    
    # Test basic subsets
    subsets = generate_subsets([1, 2, 3])
    print(f"Subsets of [1,2,3]: {len(subsets)} subsets")
    assert len(subsets) == 8  # 2^3
    
    # Test subsets with duplicates
    subsets_dup = subsets_with_duplicates([1, 2, 2])
    print(f"Subsets of [1,2,2]: {subsets_dup}")
    assert len(subsets_dup) == 6  # Unique subsets only
    
    # Test combinations
    combinations = generate_combinations(4, 2)
    print(f"C(4,2): {combinations}")
    assert len(combinations) == 6  # 4 choose 2
    
    # Test combination sum
    combo_sum = combination_sum([2, 3, 6, 7], 7)
    print(f"Combination sum target 7: {combo_sum}")
    assert len(combo_sum) >= 2
    
    # Test parentheses generation
    parentheses = generate_parentheses(3)
    print(f"Valid parentheses n=3: {len(parentheses)} combinations")
    assert len(parentheses) == 5  # Catalan number C_3
    
    # Test letter combinations
    letters = letter_combinations("23")
    print(f"Letter combinations '23': {len(letters)} combinations")
    assert len(letters) == 9  # 3 * 3
    
    # Test IP addresses
    ips = restore_ip_addresses("25525511135")
    print(f"IP addresses from '25525511135': {ips}")
    assert len(ips) >= 2
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_subsets_combinations()