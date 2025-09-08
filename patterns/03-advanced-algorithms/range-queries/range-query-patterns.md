# Range Query Patterns

## Recognition Triggers
- Problems involving multiple queries on array ranges
- Need to find sum, minimum, maximum, or other operations on subarrays
- Frequent updates to array elements with range queries
- Problems asking for "range sum", "range minimum", or "range maximum"
- Static array with many queries vs dynamic array with updates
- 2D range queries on matrices

## Core Concept
- Efficiently answer queries on ranges of an array or matrix
- Key insight: Preprocess data to answer queries quickly, choose technique based on update vs query frequency
- Trade-off between preprocessing time, query time, and update time

## Time & Space Complexity
- **Prefix Sums**: O(n) preprocessing, O(1) query, O(n) update
- **Segment Tree**: O(n) preprocessing, O(log n) query/update
- **Fenwick Tree**: O(n) preprocessing, O(log n) query/update, O(n) space

## Implementation Template
```python
class PrefixSum:
    """For static arrays with sum queries"""
    
    def __init__(self, nums):
        self.prefix = [0]
        for num in nums:
            self.prefix.append(self.prefix[-1] + num)
    
    def range_sum(self, left, right):
        """Sum of elements from index left to right (inclusive)"""
        return self.prefix[right + 1] - self.prefix[left]

class PrefixSum2D:
    """2D prefix sums for matrix range sum queries"""
    
    def __init__(self, matrix):
        if not matrix or not matrix[0]:
            return
        
        m, n = len(matrix), len(matrix[0])
        self.prefix = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                self.prefix[i][j] = (matrix[i-1][j-1] + 
                                   self.prefix[i-1][j] + 
                                   self.prefix[i][j-1] - 
                                   self.prefix[i-1][j-1])
    
    def range_sum(self, row1, col1, row2, col2):
        """Sum of rectangle from (row1,col1) to (row2,col2)"""
        return (self.prefix[row2+1][col2+1] - 
                self.prefix[row1][col2+1] - 
                self.prefix[row2+1][col1] + 
                self.prefix[row1][col1])

class SegmentTree:
    """For dynamic arrays with range queries and updates"""
    
    def __init__(self, nums):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        if nums:
            self._build(nums, 0, 0, self.n - 1)
    
    def _build(self, nums, node, start, end):
        if start == end:
            self.tree[node] = nums[start]
        else:
            mid = (start + end) // 2
            self._build(nums, 2*node+1, start, mid)
            self._build(nums, 2*node+2, mid+1, end)
            self.tree[node] = self.tree[2*node+1] + self.tree[2*node+2]
    
    def update(self, idx, val):
        """Update element at index idx to val"""
        self._update(0, 0, self.n - 1, idx, val)
    
    def _update(self, node, start, end, idx, val):
        if start == end:
            self.tree[node] = val
        else:
            mid = (start + end) // 2
            if idx <= mid:
                self._update(2*node+1, start, mid, idx, val)
            else:
                self._update(2*node+2, mid+1, end, idx, val)
            self.tree[node] = self.tree[2*node+1] + self.tree[2*node+2]
    
    def range_sum(self, left, right):
        """Sum of elements from left to right (inclusive)"""
        return self._range_sum(0, 0, self.n - 1, left, right)
    
    def _range_sum(self, node, start, end, l, r):
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        
        mid = (start + end) // 2
        left_sum = self._range_sum(2*node+1, start, mid, l, r)
        right_sum = self._range_sum(2*node+2, mid+1, end, l, r)
        return left_sum + right_sum

class FenwickTree:
    """Binary Indexed Tree for prefix sum queries and updates"""
    
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, idx, delta):
        """Add delta to element at index idx (0-indexed)"""
        idx += 1  # Convert to 1-indexed
        while idx <= self.n:
            self.tree[idx] += delta
            idx += idx & (-idx)
    
    def prefix_sum(self, idx):
        """Sum of elements from 0 to idx (inclusive)"""
        idx += 1  # Convert to 1-indexed
        total = 0
        while idx > 0:
            total += self.tree[idx]
            idx -= idx & (-idx)
        return total
    
    def range_sum(self, left, right):
        """Sum of elements from left to right (inclusive)"""
        if left == 0:
            return self.prefix_sum(right)
        return self.prefix_sum(right) - self.prefix_sum(left - 1)

class SparseTable:
    """For static range minimum queries in O(1) time"""
    
    def __init__(self, arr):
        import math
        n = len(arr)
        k = int(math.log2(n)) + 1
        
        self.st = [[0] * k for _ in range(n)]
        self.log_table = [0] * (n + 1)
        
        # Precompute log values
        for i in range(2, n + 1):
            self.log_table[i] = self.log_table[i // 2] + 1
        
        # Initialize for intervals of length 1
        for i in range(n):
            self.st[i][0] = arr[i]
        
        # Build sparse table
        j = 1
        while (1 << j) <= n:
            i = 0
            while (i + (1 << j) - 1) < n:
                self.st[i][j] = min(self.st[i][j-1], 
                                  self.st[i + (1 << (j-1))][j-1])
                i += 1
            j += 1
    
    def range_min(self, left, right):
        """Minimum element in range [left, right]"""
        j = self.log_table[right - left + 1]
        return min(self.st[left][j], self.st[right - (1 << j) + 1][j])

def subarray_sum_equals_k(nums, k):
    """Count subarrays with sum equal to k using prefix sums"""
    count = 0
    prefix_sum = 0
    sum_frequency = {0: 1}
    
    for num in nums:
        prefix_sum += num
        
        if prefix_sum - k in sum_frequency:
            count += sum_frequency[prefix_sum - k]
        
        sum_frequency[prefix_sum] = sum_frequency.get(prefix_sum, 0) + 1
    
    return count

def range_sum_query_immutable(nums):
    """Handle multiple range sum queries on immutable array"""
    prefix = [0]
    for num in nums:
        prefix.append(prefix[-1] + num)
    
    def sum_range(left, right):
        return prefix[right + 1] - prefix[left]
    
    return sum_range

def range_sum_query_mutable(nums):
    """Handle range sum queries with updates"""
    def NumArray():
        fenwick = FenwickTree(len(nums))
        
        # Initialize with original values
        for i, num in enumerate(nums):
            fenwick.update(i, num)
        
        def update(index, val):
            delta = val - nums[index]
            nums[index] = val
            fenwick.update(index, delta)
        
        def sum_range(left, right):
            return fenwick.range_sum(left, right)
        
        return update, sum_range
    
    return NumArray()

def maximum_subarray_sum_in_range(nums, queries):
    """Find maximum subarray sum for given ranges"""
    def max_subarray_sum(arr, start, end):
        max_sum = current_sum = arr[start]
        
        for i in range(start + 1, end + 1):
            current_sum = max(arr[i], current_sum + arr[i])
            max_sum = max(max_sum, current_sum)
        
        return max_sum
    
    results = []
    for left, right in queries:
        results.append(max_subarray_sum(nums, left, right))
    
    return results

def count_range_sum(nums, lower, upper):
    """Count range sums that lie in [lower, upper]"""
    prefix_sums = [0]
    for num in nums:
        prefix_sums.append(prefix_sums[-1] + num)
    
    count = 0
    for i in range(len(prefix_sums)):
        for j in range(i + 1, len(prefix_sums)):
            range_sum = prefix_sums[j] - prefix_sums[i]
            if lower <= range_sum <= upper:
                count += 1
    
    return count

class RangeSumQuery2D:
    """2D range sum queries with updates"""
    
    def __init__(self, matrix):
        if not matrix or not matrix[0]:
            return
        
        self.m, self.n = len(matrix), len(matrix[0])
        self.matrix = [[0] * self.n for _ in range(self.m)]
        self.bit = [[0] * (self.n + 1) for _ in range(self.m + 1)]
        
        for i in range(self.m):
            for j in range(self.n):
                self.update(i, j, matrix[i][j])
    
    def update(self, row, col, val):
        delta = val - self.matrix[row][col]
        self.matrix[row][col] = val
        
        i = row + 1
        while i <= self.m:
            j = col + 1
            while j <= self.n:
                self.bit[i][j] += delta
                j += j & (-j)
            i += i & (-i)
    
    def sum_region(self, row1, col1, row2, col2):
        return (self._sum(row2 + 1, col2 + 1) - 
                self._sum(row1, col2 + 1) - 
                self._sum(row2 + 1, col1) + 
                self._sum(row1, col1))
    
    def _sum(self, row, col):
        total = 0
        i = row
        while i > 0:
            j = col
            while j > 0:
                total += self.bit[i][j]
                j -= j & (-j)
            i -= i & (-i)
        return total
```

## Common Variations
1. **Static Range Queries**: Prefix sums, sparse table for immutable arrays
2. **Dynamic Range Queries**: Segment trees, Fenwick trees for mutable arrays
3. **2D Range Queries**: 2D prefix sums, 2D Fenwick trees for matrices
4. **Range Updates**: Lazy propagation, difference arrays
5. **Multiple Query Types**: Range sum + range minimum in single structure
6. **Offline Queries**: Mo's algorithm for complex range queries

## Example Problems
- **LeetCode 303**: Range Sum Query - Immutable
- **LeetCode 307**: Range Sum Query - Mutable
- **LeetCode 304**: Range Sum Query 2D - Immutable
- **LeetCode 308**: Range Sum Query 2D - Mutable
- **LeetCode 560**: Subarray Sum Equals K
- **LeetCode 327**: Count of Range Sum
- **LeetCode 1589**: Maximum Sum Obtained of Any Permutation
- **LeetCode 1893**: Check if All the Integers in a Range Are Covered