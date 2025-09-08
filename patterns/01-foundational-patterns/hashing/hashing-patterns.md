# Hashing Patterns

## Recognition Triggers
- Need to find duplicates, frequencies, or counts quickly
- Problems asking "does X exist?" or "how many times does X appear?"
- Need to track seen elements or maintain mappings
- Looking for pairs, complements, or specific relationships
- Need O(1) average lookup time
- Problems involving anagrams, grouping, or categorization

## Core Concept
- Use hash tables (dictionaries/maps) for fast lookups and storage
- Key insight: Trade space for time - store information for instant retrieval
- HashMap for key-value pairs, HashSet for existence checks

## Time & Space Complexity
- **Time**: O(1) average for insert/lookup/delete, O(n) worst case
- **Space**: O(n) for storing elements/mappings

## Implementation Template
```python
def two_sum_with_hashmap(arr, target):
    """Find two numbers that sum to target using HashMap"""
    seen = {}  # number -> index
    
    for i, num in enumerate(arr):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    
    return [-1, -1]

def count_frequencies(arr):
    """Count frequency of each element"""
    frequency = {}
    
    for num in arr:
        frequency[num] = frequency.get(num, 0) + 1
    
    return frequency

def group_anagrams(strs):
    """Group strings that are anagrams of each other"""
    anagram_groups = {}
    
    for s in strs:
        # Use sorted string as key
        key = ''.join(sorted(s))
        if key not in anagram_groups:
            anagram_groups[key] = []
        anagram_groups[key].append(s)
    
    return list(anagram_groups.values())

def first_unique_character(s):
    """Find first non-repeating character in string"""
    char_count = {}
    
    # Count frequencies
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Find first unique
    for i, char in enumerate(s):
        if char_count[char] == 1:
            return i
    
    return -1

def subarray_sum_equals_k(arr, k):
    """Count number of subarrays with sum equal to k"""
    count = 0
    prefix_sum = 0
    sum_frequency = {0: 1}  # Handle case where prefix_sum == k
    
    for num in arr:
        prefix_sum += num
        
        # Check if (prefix_sum - k) exists
        if prefix_sum - k in sum_frequency:
            count += sum_frequency[prefix_sum - k]
        
        # Update frequency of current prefix sum
        sum_frequency[prefix_sum] = sum_frequency.get(prefix_sum, 0) + 1
    
    return count

def longest_consecutive_sequence(nums):
    """Find length of longest consecutive sequence"""
    num_set = set(nums)
    max_length = 0
    
    for num in num_set:
        # Check if this is the start of a sequence
        if num - 1 not in num_set:
            current_num = num
            current_length = 1
            
            # Count consecutive numbers
            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1
            
            max_length = max(max_length, current_length)
    
    return max_length
```

## Common Variations
1. **Frequency Counting**: Count occurrences of elements
2. **Complement Finding**: Find pairs that sum to target (Two Sum pattern)
3. **Grouping**: Group elements by some property (anagrams, patterns)
4. **Prefix Sum + HashMap**: For subarray sum problems
5. **Set Operations**: Union, intersection, difference using HashSet
6. **Caching/Memoization**: Store computed results for reuse

## Example Problems
- **LeetCode 1**: Two Sum
- **LeetCode 49**: Group Anagrams
- **LeetCode 128**: Longest Consecutive Sequence
- **LeetCode 560**: Subarray Sum Equals K
- **LeetCode 387**: First Unique Character in a String
- **LeetCode 242**: Valid Anagram
- **LeetCode 202**: Happy Number
- **LeetCode 349**: Intersection of Two Arrays
- **LeetCode 383**: Ransom Note
- **LeetCode 217**: Contains Duplicate