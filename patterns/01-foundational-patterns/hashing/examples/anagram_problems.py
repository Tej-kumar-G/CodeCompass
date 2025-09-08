"""
Anagram Problems - Hash-Based String Manipulation
================================================

This module demonstrates various anagram-related problems that showcase
the power of hashing for string manipulation and character frequency analysis.

Key Concepts:
- Character frequency comparison using hash maps
- String signature generation for grouping
- Sliding window with character count for substring problems
"""

from typing import List, Dict, Tuple
from collections import defaultdict, Counter


def is_anagram(s: str, t: str) -> bool:
    """
    Check if two strings are anagrams using character frequency.
    
    Time Complexity: O(n)
    Space Complexity: O(k) where k is number of unique characters
    
    Args:
        s: First string
        t: Second string
        
    Returns:
        True if strings are anagrams, False otherwise
        
    Examples:
        >>> is_anagram("anagram", "nagaram")
        True
        >>> is_anagram("rat", "car")
        False
    """
    if len(s) != len(t):
        return False
    
    char_count = {}
    
    # Count characters in first string
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Decrement count for second string
    for char in t:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] == 0:
            del char_count[char]
    
    return len(char_count) == 0


def is_anagram_counter(s: str, t: str) -> bool:
    """
    Check if two strings are anagrams using Counter.
    
    Time Complexity: O(n)
    Space Complexity: O(k)
    """
    return Counter(s) == Counter(t)


def is_anagram_sorted(s: str, t: str) -> bool:
    """
    Check if two strings are anagrams by sorting.
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    return sorted(s) == sorted(t)


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """
    Group strings that are anagrams of each other.
    
    Time Complexity: O(n * m log m) where n is number of strings, m is avg length
    Space Complexity: O(n * m)
    
    Args:
        strs: List of strings to group
        
    Returns:
        List of groups where each group contains anagrams
        
    Examples:
        >>> group_anagrams(["eat","tea","tan","ate","nat","bat"])
        [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    """
    anagram_groups = defaultdict(list)
    
    for string in strs:
        # Use sorted string as key (canonical form)
        sorted_str = ''.join(sorted(string))
        anagram_groups[sorted_str].append(string)
    
    return list(anagram_groups.values())


def group_anagrams_frequency(strs: List[str]) -> List[List[str]]:
    """
    Group anagrams using character frequency as key.
    
    Time Complexity: O(n * m) where n is number of strings, m is avg length
    Space Complexity: O(n * m)
    """
    anagram_groups = defaultdict(list)
    
    for string in strs:
        # Create frequency signature
        char_count = [0] * 26
        for char in string:
            char_count[ord(char) - ord('a')] += 1
        
        # Use tuple of counts as key
        key = tuple(char_count)
        anagram_groups[key].append(string)
    
    return list(anagram_groups.values())


def find_anagrams_in_string(s: str, p: str) -> List[int]:
    """
    Find all start indices of anagrams of p in s using sliding window.
    
    Time Complexity: O(n + m)
    Space Complexity: O(k) where k is number of unique characters
    
    Args:
        s: String to search in
        p: Pattern string
        
    Returns:
        List of starting indices where anagram of p is found
        
    Examples:
        >>> find_anagrams_in_string("abab", "ab")
        [0, 2]
        >>> find_anagrams_in_string("abcdefab", "ab")
        [6]
    """
    if len(p) > len(s):
        return []
    
    result = []
    p_count = Counter(p)
    window_count = Counter()
    
    # Initial window
    for i in range(len(p)):
        window_count[s[i]] += 1
    
    # Check first window
    if window_count == p_count:
        result.append(0)
    
    # Slide the window
    for i in range(len(p), len(s)):
        # Add new character
        window_count[s[i]] += 1
        
        # Remove old character
        left_char = s[i - len(p)]
        window_count[left_char] -= 1
        if window_count[left_char] == 0:
            del window_count[left_char]
        
        # Check if current window is anagram
        if window_count == p_count:
            result.append(i - len(p) + 1)
    
    return result


def longest_anagram_substring(s1: str, s2: str) -> int:
    """
    Find length of longest substring of s1 that is anagram of substring of s2.
    
    Time Complexity: O(n * m)
    Space Complexity: O(k)
    
    Args:
        s1: First string
        s2: Second string
        
    Returns:
        Length of longest anagram substring
    """
    max_length = 0
    
    for i in range(len(s1)):
        for j in range(i + 1, len(s1) + 1):
            substring = s1[i:j]
            
            # Check if this substring is anagram of any substring in s2
            for k in range(len(s2) - len(substring) + 1):
                s2_substring = s2[k:k + len(substring)]
                if is_anagram(substring, s2_substring):
                    max_length = max(max_length, len(substring))
                    break
    
    return max_length


def minimum_window_substring(s: str, t: str) -> str:
    """
    Find minimum window substring of s that contains all characters of t.
    
    Time Complexity: O(n + m)
    Space Complexity: O(k)
    
    Args:
        s: Source string
        t: Target string (characters to include)
        
    Returns:
        Minimum window substring
        
    Examples:
        >>> minimum_window_substring("ADOBECODEBANC", "ABC")
        'BANC'
    """
    if len(t) > len(s):
        return ""
    
    t_count = Counter(t)
    required_chars = len(t_count)
    formed_chars = 0
    
    window_count = {}
    left = right = 0
    min_len = float('inf')
    min_left = 0
    
    while right < len(s):
        # Add character from right
        char = s[right]
        window_count[char] = window_count.get(char, 0) + 1
        
        if char in t_count and window_count[char] == t_count[char]:
            formed_chars += 1
        
        # Try to contract window
        while left <= right and formed_chars == required_chars:
            # Update minimum window if current is smaller
            if right - left + 1 < min_len:
                min_len = right - left + 1
                min_left = left
            
            # Remove character from left
            left_char = s[left]
            window_count[left_char] -= 1
            if left_char in t_count and window_count[left_char] < t_count[left_char]:
                formed_chars -= 1
            
            left += 1
        
        right += 1
    
    return "" if min_len == float('inf') else s[min_left:min_left + min_len]


def anagram_mappings(A: List[int], B: List[int]) -> List[int]:
    """
    Find anagram mappings where B is anagram of A.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        A: First array
        B: Second array (anagram of A)
        
    Returns:
        Array P where B[i] = A[P[i]]
        
    Examples:
        >>> anagram_mappings([12, 28, 46, 32, 50], [50, 12, 32, 46, 28])
        [4, 0, 3, 2, 1]
    """
    # Map value to indices in B
    value_to_index = {}
    for i, val in enumerate(B):
        if val not in value_to_index:
            value_to_index[val] = []
        value_to_index[val].append(i)
    
    result = []
    used_indices = defaultdict(int)
    
    for val in A:
        indices = value_to_index[val]
        index = indices[used_indices[val]]
        result.append(index)
        used_indices[val] += 1
    
    return result


def group_shifted_strings(strings: List[str]) -> List[List[str]]:
    """
    Group strings that can be shifted to form each other.
    
    Time Complexity: O(n * m)
    Space Complexity: O(n * m)
    
    Args:
        strings: List of strings to group
        
    Returns:
        Groups of strings that can be shifted to form each other
        
    Examples:
        >>> group_shifted_strings(["abc", "bcd", "acef", "xyz", "az", "ba", "a", "z"])
        [['abc', 'bcd', 'xyz'], ['acef'], ['az', 'ba'], ['a', 'z']]
    """
    def get_signature(s):
        """Get shift signature of string."""
        if len(s) <= 1:
            return ()
        
        signature = []
        for i in range(1, len(s)):
            diff = (ord(s[i]) - ord(s[i-1])) % 26
            signature.append(diff)
        
        return tuple(signature)
    
    groups = defaultdict(list)
    
    for string in strings:
        signature = get_signature(string)
        groups[signature].append(string)
    
    return list(groups.values())


def character_replacement(s: str, k: int) -> int:
    """
    Find length of longest substring with at most k character replacements.
    
    Time Complexity: O(n)
    Space Complexity: O(26) = O(1)
    
    Args:
        s: Input string
        k: Maximum replacements allowed
        
    Returns:
        Length of longest valid substring
        
    Examples:
        >>> character_replacement("ABAB", 2)
        4
        >>> character_replacement("AABABBA", 1)
        4
    """
    char_count = {}
    left = 0
    max_count = 0
    max_length = 0
    
    for right in range(len(s)):
        # Add current character
        char_count[s[right]] = char_count.get(s[right], 0) + 1
        max_count = max(max_count, char_count[s[right]])
        
        # Check if window is valid
        window_size = right - left + 1
        if window_size - max_count > k:
            # Shrink window
            char_count[s[left]] -= 1
            left += 1
        
        max_length = max(max_length, right - left + 1)
    
    return max_length


# Test functions
def test_anagram_problems():
    """Test all anagram problem functions."""
    print("Testing Anagram Problems")
    print("=" * 50)
    
    # Test basic anagram check
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False
    print("✓ Anagram detection working")
    
    # Test group anagrams
    groups = group_anagrams(["eat","tea","tan","ate","nat","bat"])
    print(f"Anagram groups: {groups}")
    assert len(groups) == 3
    
    # Test find anagrams in string
    indices = find_anagrams_in_string("abab", "ab")
    print(f"Anagram indices in 'abab' for 'ab': {indices}")
    assert indices == [0, 2]
    
    # Test minimum window substring
    window = minimum_window_substring("ADOBECODEBANC", "ABC")
    print(f"Minimum window for 'ABC' in 'ADOBECODEBANC': {window}")
    assert window == "BANC"
    
    # Test anagram mappings
    mappings = anagram_mappings([12, 28, 46, 32, 50], [50, 12, 32, 46, 28])
    print(f"Anagram mappings: {mappings}")
    assert mappings == [4, 0, 3, 2, 1]
    
    # Test shifted strings
    shifted_groups = group_shifted_strings(["abc", "bcd", "xyz", "az", "ba"])
    print(f"Shifted string groups: {shifted_groups}")
    assert len(shifted_groups) >= 2
    
    # Test character replacement
    max_len = character_replacement("ABAB", 2)
    print(f"Max length with 2 replacements in 'ABAB': {max_len}")
    assert max_len == 4
    
    print("\nAll tests passed!")


if __name__ == "__main__":
    test_anagram_problems()