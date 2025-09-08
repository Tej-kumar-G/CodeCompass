# Dynamic Programming Patterns

## Recognition Triggers
- Problems with overlapping subproblems and optimal substructure
- Questions asking for "maximum/minimum", "number of ways", or "optimal solution"
- Recursive solutions with repeated calculations
- Problems involving sequences, grids, or decision-making
- Optimization problems where greedy approach doesn't work
- Combinatorial problems asking for counts or possibilities

## Core Concept
- Break down complex problems into simpler subproblems
- Key insight: Store solutions to avoid recomputing the same subproblems
- Either top-down (memoization) or bottom-up (tabulation) approach

### 📊 Visual Learning Resources
- **DP Visualization**: [VisuAlgo Dynamic Programming](https://visualgo.net/en/recursion)
- **Interactive DP**: [DP Grid Animations](https://www.cs.usfca.edu/~galles/visualization/DynamicProg.html)
- **Complete Guide**: [GeeksforGeeks Dynamic Programming](https://www.geeksforgeeks.org/dynamic-programming/)

```
Visual Example - Fibonacci DP:
F(5) calculation tree (without DP):
        F(5)
       /    \
    F(4)    F(3)     ← F(3) calculated multiple times
   /   \   /    \
 F(3) F(2) F(2) F(1) ← Repeated subproblems!
 
DP Table (with memoization):
F(0)=0, F(1)=1, F(2)=1, F(3)=2, F(4)=3, F(5)=5
      ↑ Calculate once, reuse multiple times
```

## Time & Space Complexity
- **Time**: Typically O(n×m) for 2D DP, O(n) for 1D DP where n,m are problem dimensions
- **Space**: Can often be optimized from O(n×m) to O(n) or O(1) using space optimization

## Implementation Template
```python
def fibonacci_memoization(n, memo={}):
    """Top-down DP with memoization"""
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memoization(n-1, memo) + fibonacci_memoization(n-2, memo)
    return memo[n]

def fibonacci_tabulation(n):
    """Bottom-up DP with tabulation"""
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n]

def fibonacci_space_optimized(n):
    """Space-optimized DP O(1) space"""
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1

def coin_change_min_coins(coins, amount):
    """Minimum number of coins to make amount"""
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1

def coin_change_ways(coins, amount):
    """Number of ways to make amount with coins"""
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    
    return dp[amount]

def longest_increasing_subsequence(nums):
    """Length of longest increasing subsequence"""
    if not nums:
        return 0
    
    dp = [1] * len(nums)
    
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)

def longest_common_subsequence(text1, text2):
    """Length of longest common subsequence"""
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]

def edit_distance(word1, word2):
    """Minimum edit distance between two strings"""
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Initialize base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],    # deletion
                    dp[i][j-1],    # insertion
                    dp[i-1][j-1]   # substitution
                )
    
    return dp[m][n]

def knapsack_01(weights, values, capacity):
    """0/1 Knapsack problem"""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # Don't take item i
            dp[i][w] = dp[i-1][w]
            
            # Take item i if possible
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w - weights[i-1]] + values[i-1])
    
    return dp[n][capacity]

def unique_paths(m, n):
    """Number of unique paths in m×n grid"""
    dp = [[1] * n for _ in range(m)]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    
    return dp[m-1][n-1]

def unique_paths_with_obstacles(grid):
    """Unique paths with obstacles"""
    if not grid or grid[0][0] == 1:
        return 0
    
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]
    dp[0][0] = 1
    
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                dp[i][j] = 0
            elif i == 0 and j == 0:
                continue
            else:
                if i > 0:
                    dp[i][j] += dp[i-1][j]
                if j > 0:
                    dp[i][j] += dp[i][j-1]
    
    return dp[m-1][n-1]

def max_subarray_sum(nums):
    """Maximum subarray sum (Kadane's algorithm)"""
    max_sum = current_sum = nums[0]
    
    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)
    
    return max_sum

def house_robber(nums):
    """Maximum money that can be robbed without robbing adjacent houses"""
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    prev2 = nums[0]
    prev1 = max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        current = max(prev1, prev2 + nums[i])
        prev2, prev1 = prev1, current
    
    return prev1

def word_break(s, word_dict):
    """Check if string can be segmented using dictionary words"""
    word_set = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[len(s)]

def palindrome_partitioning_min_cuts(s):
    """Minimum cuts needed to partition string into palindromes"""
    n = len(s)
    
    # Precompute palindrome information
    is_palindrome = [[False] * n for _ in range(n)]
    for i in range(n):
        is_palindrome[i][i] = True
    
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                if length == 2:
                    is_palindrome[i][j] = True
                else:
                    is_palindrome[i][j] = is_palindrome[i+1][j-1]
    
    # DP for minimum cuts
    dp = [0] * n
    for i in range(n):
        if is_palindrome[0][i]:
            dp[i] = 0
        else:
            dp[i] = i  # Maximum cuts needed
            for j in range(i):
                if is_palindrome[j+1][i]:
                    dp[i] = min(dp[i], dp[j] + 1)
    
    return dp[n-1]

def matrix_chain_multiplication(matrices):
    """Minimum multiplications needed for matrix chain"""
    n = len(matrices)
    dp = [[0] * n for _ in range(n)]
    
    for length in range(2, n):
        for i in range(n - length):
            j = i + length
            dp[i][j] = float('inf')
            
            for k in range(i + 1, j):
                cost = (dp[i][k] + dp[k][j] + 
                       matrices[i][0] * matrices[k][1] * matrices[j][1])
                dp[i][j] = min(dp[i][j], cost)
    
    return dp[0][n-1]
```

## Common Variations
1. **Linear DP**: Fibonacci, climbing stairs, house robber
2. **2D Grid DP**: Unique paths, minimum path sum
3. **String DP**: Edit distance, longest common subsequence
4. **Knapsack Variants**: 0/1, unbounded, multiple knapsacks
5. **Interval DP**: Matrix chain multiplication, palindrome partitioning
6. **Tree DP**: Maximum path sum in tree, diameter
7. **Bitmask DP**: Traveling salesman, subset problems with states

## Example Problems
- **LeetCode 70**: Climbing Stairs
- **LeetCode 322**: Coin Change
- **LeetCode 300**: Longest Increasing Subsequence
- **LeetCode 1143**: Longest Common Subsequence
- **LeetCode 72**: Edit Distance
- **LeetCode 198**: House Robber
- **LeetCode 53**: Maximum Subarray
- **LeetCode 139**: Word Break
- **LeetCode 62**: Unique Paths
- **LeetCode 416**: Partition Equal Subset Sum