# Binary Search

## Recognition Triggers
- Array or list is sorted (ascending or descending)
- Need to find a specific element, insertion point, or boundary
- Search space can be reduced by half in each iteration
- Problems asking for "find first/last occurrence", "search in rotated array"
- Any problem where you can eliminate half the possibilities based on a condition

## Core Concept
- Divide and conquer approach on sorted data
- Compare target with middle element to decide which half to search
- Key insight: If we can determine that the answer lies in one half, we can discard the other half

### 📊 Visual Learning Resources
- **Binary Search Visualization**: [VisuAlgo Binary Search](https://visualgo.net/en/bst)
- **Interactive Demo**: [Binary Search Animation](https://www.cs.usfca.edu/~galles/visualization/Search.html)
- **Step-by-Step Guide**: [GeeksforGeeks Binary Search](https://www.geeksforgeeks.org/binary-search/)

```
Visual Example:
Array: [1, 3, 5, 7, 9, 11, 13], Target: 7

Step 1: left=0, right=6, mid=3 → arr[3]=7 ✓ FOUND!
       [1, 3, 5, 7, 9, 11, 13]
                  ↑ 
                found
```

## Time & Space Complexity
- **Time**: O(log n) - we halve the search space in each iteration
- **Space**: O(1) for iterative, O(log n) for recursive due to call stack

## Implementation Template
```python
def binary_search(arr, target):
    """Standard binary search implementation"""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # Search right half
        else:
            right = mid - 1  # Search left half
    
    return -1  # Target not found

def find_first_occurrence(arr, target):
    """Find the first occurrence of target"""
    left, right = 0, len(arr) - 1
    result = -1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if arr[mid] == target:
            result = mid
            right = mid - 1  # Continue searching left
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return result

def find_insertion_point(arr, target):
    """Find the insertion point for target to maintain sorted order"""
    left, right = 0, len(arr)
    
    while left < right:
        mid = left + (right - left) // 2
        
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    
    return left
```

## Common Variations
1. **Find First/Last Occurrence**: Modify condition to continue searching even after finding target
2. **Search in Rotated Array**: Find pivot point first, then apply binary search
3. **Search in 2D Matrix**: Apply binary search on flattened indices
4. **Peak Finding**: Use binary search principle with different comparison logic
5. **Square Root/Power**: Binary search on answer space rather than array indices

## Example Problems
- **LeetCode 704**: Binary Search
- **LeetCode 34**: Find First and Last Position of Element in Sorted Array
- **LeetCode 33**: Search in Rotated Sorted Array
- **LeetCode 69**: Sqrt(x)
- **LeetCode 162**: Find Peak Element
- **LeetCode 74**: Search a 2D Matrix
- **LeetCode 35**: Search Insert Position