# Two Pointers

## Recognition Triggers
- Array or string is sorted, or sorting doesn't affect the solution
- Need to find pairs, triplets, or elements that satisfy a condition
- Problems involving palindromes or symmetric properties
- Merging or comparing two sequences
- Finding elements at specific distances or relationships
- Need to reduce time complexity from O(n²) to O(n)

## Core Concept
- Use two pointers moving towards each other or in the same direction
- Key insight: By maintaining two pointers, we can explore the solution space more efficiently than nested loops
- Different strategies: opposite ends, same direction (fast/slow), or separate arrays

### 📊 Visual Learning Resources
- **Two Pointers Visualization**: [LeetCode Two Pointers](https://leetcode.com/tag/two-pointers/)
- **Interactive Demo**: [Two Pointers Animation](https://www.cs.usfca.edu/~galles/visualization/Search.html)
- **Complete Guide**: [GeeksforGeeks Two Pointers](https://www.geeksforgeeks.org/two-pointers-technique/)

```
Visual Example - Two Sum in Sorted Array:
Array: [1, 2, 4, 6, 8, 9, 14, 15], Target: 13

Step 1: left=0, right=7 → 1+15=16 > 13 → right--
       [1, 2, 4, 6, 8, 9, 14, 15]
        ↑                   ↑
       left               right

Step 2: left=0, right=6 → 1+14=15 > 13 → right--
Step 3: left=0, right=5 → 1+9=10 < 13 → left++
Step 4: left=1, right=5 → 2+9=11 < 13 → left++  
Step 5: left=2, right=5 → 4+9=13 ✓ FOUND!
```

## Time & Space Complexity
- **Time**: O(n) for single pass, O(n log n) if sorting is required first
- **Space**: O(1) additional space (not counting input)

## Implementation Template
```python
def two_pointers_opposite_ends(arr, target):
    """Two pointers starting from opposite ends"""
    left, right = 0, len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            left += 1  # Need larger sum
        else:
            right -= 1  # Need smaller sum
    
    return [-1, -1]  # Not found

def remove_duplicates(arr):
    """Two pointers same direction - slow/fast"""
    if not arr:
        return 0
    
    slow = 0  # Position for next unique element
    
    for fast in range(1, len(arr)):
        if arr[fast] != arr[slow]:
            slow += 1
            arr[slow] = arr[fast]
    
    return slow + 1  # Length of unique elements

def is_palindrome(s):
    """Check if string is palindrome"""
    left, right = 0, len(s) - 1
    
    while left < right:
        # Skip non-alphanumeric characters
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True

def merge_sorted_arrays(arr1, arr2):
    """Merge two sorted arrays using two pointers"""
    result = []
    i, j = 0, 0
    
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    
    # Add remaining elements
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    
    return result
```

## Common Variations
1. **Opposite Ends**: Start from both ends, move towards center (2Sum, palindrome)
2. **Same Direction**: Fast and slow pointers (remove duplicates, cycle detection)
3. **Different Arrays**: One pointer per array (merge sorted arrays)
4. **Triple Pointers**: Extension for 3Sum problems
5. **Sliding Window**: Two pointers maintaining a window of elements

## Example Problems
- **LeetCode 1**: Two Sum (after sorting)
- **LeetCode 15**: 3Sum
- **LeetCode 11**: Container With Most Water
- **LeetCode 125**: Valid Palindrome
- **LeetCode 26**: Remove Duplicates from Sorted Array
- **LeetCode 27**: Remove Element
- **LeetCode 88**: Merge Sorted Array
- **LeetCode 141**: Linked List Cycle (Floyd's Algorithm)
- **LeetCode 167**: Two Sum II - Input Array Is Sorted