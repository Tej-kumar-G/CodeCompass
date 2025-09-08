"""
Hashing Basics - HashMap and HashSet Operations
==============================================

This module demonstrates fundamental hashing patterns including:
- HashMap/Dictionary operations and techniques
- HashSet operations for uniqueness and membership
- Frequency counting patterns
- Common hashing techniques in problem solving

Key Concepts:
- O(1) average case lookup, insertion, deletion
- Hash collision handling
- Space-time tradeoffs using hash tables
"""

from typing import List, Dict, Set, Optional
from collections import defaultdict, Counter


def frequency_counter(items: List[str]) -> Dict[str, int]:
    """
    Count frequency of items using hash map.
    
    Time Complexity: O(n)
    Space Complexity: O(k) where k is number of unique items
    
    Args:
        items: List of items to count
        
    Returns:
        Dictionary mapping item to frequency
        
    Examples:
        >>> frequency_counter(['a', 'b', 'a', 'c', 'b', 'a'])
        {'a': 3, 'b': 2, 'c': 1}
    """
    freq_map = {}
    
    for item in items:
        freq_map[item] = freq_map.get(item, 0) + 1
    
    return freq_map


def frequency_counter_defaultdict(items: List[str]) -> Dict[str, int]:
    """
    Alternative frequency counter using defaultdict.
    
    Time Complexity: O(n)
    Space Complexity: O(k) where k is number of unique items
    """
    freq_map = defaultdict(int)
    
    for item in items:
        freq_map[item] += 1
    
    return dict(freq_map)


def frequency_counter_collections(items: List[str]) -> Dict[str, int]:
    """
    Most Pythonic frequency counter using Counter.
    
    Time Complexity: O(n)
    Space Complexity: O(k) where k is number of unique items
    """
    return dict(Counter(items))


def find_unique_elements(arr1: List[int], arr2: List[int]) -> List[int]:
    """
    Find elements that exist in arr1 but not in arr2 using HashSet.
    
    Time Complexity: O(n + m) where n, m are lengths of arrays
    Space Complexity: O(m) for the set
    
    Args:
        arr1: First array
        arr2: Second array
        
    Returns:
        List of unique elements in arr1
        
    Examples:
        >>> find_unique_elements([1, 2, 3, 4], [2, 4, 5, 6])
        [1, 3]
    """
    set2 = set(arr2)
    unique_elements = []
    
    for num in arr1:
        if num not in set2:
            unique_elements.append(num)
    
    return unique_elements


def find_intersection(arr1: List[int], arr2: List[int]) -> List[int]:
    """
    Find intersection of two arrays using HashSet.
    
    Time Complexity: O(n + m)
    Space Complexity: O(min(n, m))
    
    Args:
        arr1: First array
        arr2: Second array
        
    Returns:
        List of common elements
        
    Examples:
        >>> find_intersection([1, 2, 3, 4], [2, 4, 5, 6])
        [2, 4]
    """
    # Use smaller array for set to optimize space
    if len(arr1) > len(arr2):
        arr1, arr2 = arr2, arr1
    
    set1 = set(arr1)
    intersection = []
    
    for num in arr2:
        if num in set1:
            intersection.append(num)
            set1.remove(num)  # Handle duplicates
    
    return intersection


def has_duplicate(nums: List[int]) -> bool:
    """
    Check if array contains duplicates using HashSet.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums: Array to check
        
    Returns:
        True if duplicates exist, False otherwise
        
    Examples:
        >>> has_duplicate([1, 2, 3, 1])
        True
        >>> has_duplicate([1, 2, 3, 4])
        False
    """
    seen = set()
    
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    
    return False


def first_unique_character(s: str) -> Optional[str]:
    """
    Find first unique character in string using frequency map.
    
    Time Complexity: O(n)
    Space Complexity: O(k) where k is number of unique characters
    
    Args:
        s: Input string
        
    Returns:
        First unique character or None if not found
        
    Examples:
        >>> first_unique_character("leetcode")
        'l'
        >>> first_unique_character("loveleetcode")
        'v'
    """
    char_count = {}
    
    # Count frequencies
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Find first unique
    for char in s:
        if char_count[char] == 1:
            return char
    
    return None


def group_by_frequency(words: List[str]) -> Dict[int, List[str]]:
    """
    Group words by their character frequency using nested hashing.
    
    Time Complexity: O(n * m) where n is number of words, m is avg word length
    Space Complexity: O(n * m)
    
    Args:
        words: List of words to group
        
    Returns:
        Dictionary mapping frequency count to list of words
        
    Examples:
        >>> group_by_frequency(["abc", "def", "abcc", "xyz"])
        {3: ['abc', 'def', 'xyz'], 4: ['abcc']}
    """
    frequency_groups = defaultdict(list)
    
    for word in words:
        char_count = len(set(word))  # Unique character count
        frequency_groups[char_count].append(word)
    
    return dict(frequency_groups)


def longest_substring_without_repeating(s: str) -> int:
    """
    Find length of longest substring without repeating characters.
    Uses sliding window with hash set.
    
    Time Complexity: O(n)
    Space Complexity: O(min(m, n)) where m is charset size
    
    Args:
        s: Input string
        
    Returns:
        Length of longest substring without repeating characters
        
    Examples:
        >>> longest_substring_without_repeating("abcabcbb")
        3
        >>> longest_substring_without_repeating("pwwkew")
        3
    """
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        # Shrink window until no duplicate
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length


def can_form_pairs(nums: List[int]) -> bool:
    """
    Check if all numbers can be paired (each number appears even times).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        nums: List of numbers
        
    Returns:
        True if all numbers can be paired
        
    Examples:
        >>> can_form_pairs([1, 2, 3, 1, 2, 3])
        True
        >>> can_form_pairs([1, 2, 3, 1, 2])
        False
    """
    count_map = {}
    
    for num in nums:
        count_map[num] = count_map.get(num, 0) + 1
    
    # Check if all counts are even
    for count in count_map.values():
        if count % 2 != 0:
            return False
    
    return True


# Test functions
def test_hashing_basics():
    """Test all hashing basic functions."""
    print("Testing Hashing Basics")
    print("=" * 50)
    
    # Test frequency counter
    items = ['a', 'b', 'a', 'c', 'b', 'a']
    result = frequency_counter(items)
    print(f"Frequency counter: {items} -> {result}")
    assert result == {'a': 3, 'b': 2, 'c': 1}
    
    # Test unique elements
    arr1, arr2 = [1, 2, 3, 4], [2, 4, 5, 6]
    unique = find_unique_elements(arr1, arr2)
    print(f"Unique in arr1: {unique}")
    assert set(unique) == {1, 3}
    
    # Test intersection
    intersection = find_intersection(arr1, arr2)
    print(f"Intersection: {intersection}")
    assert set(intersection) == {2, 4}
    
    # Test duplicate detection
    has_dup1 = has_duplicate([1, 2, 3, 1])
    has_dup2 = has_duplicate([1, 2, 3, 4])
    print(f"Has duplicate [1,2,3,1]: {has_dup1}")
    print(f"Has duplicate [1,2,3,4]: {has_dup2}")
    assert has_dup1 == True
    assert has_dup2 == False
    
    # Test first unique character
    first_unique1 = first_unique_character("leetcode")
    first_unique2 = first_unique_character("loveleetcode")
    print(f"First unique in 'leetcode': {first_unique1}")
    print(f"First unique in 'loveleetcode': {first_unique2}")
    assert first_unique1 == 'l'
    assert first_unique2 == 'v'
    
    # Test longest substring
    longest1 = longest_substring_without_repeating("abcabcbb")
    longest2 = longest_substring_without_repeating("pwwkew")
    print(f"Longest substring 'abcabcbb': {longest1}")
    print(f"Longest substring 'pwwkew': {longest2}")
    assert longest1 == 3
    assert longest2 == 3
    
    # Test pairing
    can_pair1 = can_form_pairs([1, 2, 3, 1, 2, 3])
    can_pair2 = can_form_pairs([1, 2, 3, 1, 2])
    print(f"Can form pairs [1,2,3,1,2,3]: {can_pair1}")
    print(f"Can form pairs [1,2,3,1,2]: {can_pair2}")
    assert can_pair1 == True
    assert can_pair2 == False
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_hashing_basics()