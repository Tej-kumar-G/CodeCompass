# Sliding Window

## Recognition Triggers
- Problems involving subarrays or substrings of fixed or variable size
- Need to find optimal subarray (maximum/minimum sum, length, etc.)
- Contiguous elements with specific conditions (all unique, specific count, etc.)
- Problems asking for "longest/shortest subarray with condition X"
- Need to track frequencies or counts within a window
- Can replace nested loops with a single pass

## Core Concept
- Maintain a window of elements using two pointers (left and right)
- Expand window by moving right pointer, shrink by moving left pointer
- Key insight: Instead of checking all possible subarrays, slide the window to avoid redundant calculations

## Time & Space Complexity
- **Time**: O(n) - each element is visited at most twice (once by each pointer)
- **Space**: O(1) for fixed window, O(k) for tracking frequencies where k is unique elements

## Implementation Template
```python
def fixed_window_maximum_sum(arr, k):
    """Fixed size sliding window - find maximum sum of k elements"""
    if len(arr) < k:
        return -1
    
    # Calculate sum of first window
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    # Slide the window
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i-k] + arr[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum

def variable_window_with_condition(arr, target):
    """Variable size window - find minimum length subarray with sum >= target"""
    left = 0
    min_length = float('inf')
    current_sum = 0
    
    for right in range(len(arr)):
        current_sum += arr[right]
        
        # Shrink window while condition is met
        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= arr[left]
            left += 1
    
    return min_length if min_length != float('inf') else 0

def longest_substring_with_k_unique(s, k):
    """Find longest substring with exactly k unique characters"""
    if len(s) == 0 or k == 0:
        return 0
    
    left = 0
    max_length = 0
    char_frequency = {}
    
    for right in range(len(s)):
        # Expand window
        char_frequency[s[right]] = char_frequency.get(s[right], 0) + 1
        
        # Shrink window if more than k unique characters
        while len(char_frequency) > k:
            char_frequency[s[left]] -= 1
            if char_frequency[s[left]] == 0:
                del char_frequency[s[left]]
            left += 1
        
        # Update maximum length if exactly k unique characters
        if len(char_frequency) == k:
            max_length = max(max_length, right - left + 1)
    
    return max_length

def longest_substring_without_repeating_chars(s):
    """Find longest substring with all unique characters"""
    left = 0
    max_length = 0
    char_set = set()
    
    for right in range(len(s)):
        # Shrink window until no duplicates
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        # Expand window
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

## Common Variations
1. **Fixed Size Window**: Window size is constant (maximum sum of k elements)
2. **Variable Size Window**: Window size changes based on conditions
3. **Frequency Tracking**: Use hash map to track character/element frequencies
4. **Two Arrays/Strings**: Compare patterns between strings using sliding window
5. **Monotonic Deque**: For min/max in sliding window in O(1) time

## Example Problems
- **LeetCode 3**: Longest Substring Without Repeating Characters
- **LeetCode 76**: Minimum Window Substring
- **LeetCode 209**: Minimum Size Subarray Sum
- **LeetCode 424**: Longest Repeating Character Replacement
- **LeetCode 438**: Find All Anagrams in a String
- **LeetCode 567**: Permutation in String
- **LeetCode 713**: Subarray Product Less Than K
- **LeetCode 1004**: Max Consecutive Ones III
- **LeetCode 239**: Sliding Window Maximum