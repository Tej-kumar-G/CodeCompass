def fibonacci_recursive(n):
    """
    Calculate nth Fibonacci number using recursion (inefficient).
    
    Args:
        n: int - Position in Fibonacci sequence
    
    Returns:
        int: nth Fibonacci number
    
    Time Complexity: O(2^n)
    Space Complexity: O(n) for recursion stack
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_memoized(n, memo=None):
    """
    Calculate nth Fibonacci number using memoization (top-down DP).
    
    Args:
        n: int - Position in Fibonacci sequence
        memo: dict - Memoization cache
    
    Returns:
        int: nth Fibonacci number
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memoized(n - 1, memo) + fibonacci_memoized(n - 2, memo)
    return memo[n]


def fibonacci_tabulated(n):
    """
    Calculate nth Fibonacci number using tabulation (bottom-up DP).
    
    Args:
        n: int - Position in Fibonacci sequence
    
    Returns:
        int: nth Fibonacci number
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


def fibonacci_optimized(n):
    """
    Calculate nth Fibonacci number with optimized space.
    
    Args:
        n: int - Position in Fibonacci sequence
    
    Returns:
        int: nth Fibonacci number
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 1:
        return n
    
    prev2, prev1 = 0, 1
    
    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1


def climb_stairs(n):
    """
    Count ways to climb stairs (1 or 2 steps at a time).
    
    Args:
        n: int - Number of stairs
    
    Returns:
        int: Number of ways to climb n stairs
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if n <= 2:
        return n
    
    prev2, prev1 = 1, 2
    
    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current
    
    return prev1


def min_cost_climbing_stairs(cost):
    """
    Find minimum cost to climb stairs (can start from step 0 or 1).
    
    Args:
        cost: List[int] - Cost array where cost[i] is cost of step i
    
    Returns:
        int: Minimum cost to reach top
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    n = len(cost)
    if n <= 2:
        return min(cost) if cost else 0
    
    prev2, prev1 = cost[0], cost[1]
    
    for i in range(2, n):
        current = cost[i] + min(prev1, prev2)
        prev2, prev1 = prev1, current
    
    return min(prev1, prev2)


def house_robber(nums):
    """
    Rob houses without robbing adjacent houses (maximize money).
    
    Args:
        nums: List[int] - Money in each house
    
    Returns:
        int: Maximum money that can be robbed
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        current = max(prev1, prev2 + nums[i])
        prev2, prev1 = prev1, current
    
    return prev1


def house_robber_circular(nums):
    """
    Rob houses in circular arrangement (first and last houses are adjacent).
    
    Args:
        nums: List[int] - Money in each house
    
    Returns:
        int: Maximum money that can be robbed
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    def rob_linear(houses):
        prev2, prev1 = 0, 0
        for money in houses:
            current = max(prev1, prev2 + money)
            prev2, prev1 = prev1, current
        return prev1
    
    # Case 1: Rob houses 0 to n-2 (exclude last house)
    # Case 2: Rob houses 1 to n-1 (exclude first house)
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))


def coin_change(coins, amount):
    """
    Find minimum number of coins to make amount.
    
    Args:
        coins: List[int] - Available coin denominations
        amount: int - Target amount
    
    Returns:
        int: Minimum coins needed, -1 if impossible
    
    Time Complexity: O(amount * len(coins))
    Space Complexity: O(amount)
    """
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1


def coin_change_combinations(coins, amount):
    """
    Count number of ways to make amount using given coins.
    
    Args:
        coins: List[int] - Available coin denominations
        amount: int - Target amount
    
    Returns:
        int: Number of ways to make amount
    
    Time Complexity: O(amount * len(coins))
    Space Complexity: O(amount)
    """
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] += dp[i - coin]
    
    return dp[amount]


def longest_increasing_subsequence(nums):
    """
    Find length of longest increasing subsequence.
    
    Args:
        nums: List[int] - Input array
    
    Returns:
        int: Length of LIS
    
    Time Complexity: O(n²) basic DP, O(n log n) with binary search
    Space Complexity: O(n)
    """
    if not nums:
        return 0
    
    n = len(nums)
    dp = [1] * n
    
    for i in range(1, n):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)


def longest_increasing_subsequence_optimized(nums):
    """
    Find length of LIS using binary search optimization.
    
    Args:
        nums: List[int] - Input array
    
    Returns:
        int: Length of LIS
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    if not nums:
        return 0
    
    import bisect
    tails = []
    
    for num in nums:
        pos = bisect.bisect_left(tails, num)
        if pos == len(tails):
            tails.append(num)
        else:
            tails[pos] = num
    
    return len(tails)


def longest_common_subsequence(text1, text2):
    """
    Find length of longest common subsequence between two strings.
    
    Args:
        text1: str - First string
        text2: str - Second string
    
    Returns:
        int: Length of LCS
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return dp[m][n]


def edit_distance(word1, word2):
    """
    Find minimum edit distance (Levenshtein distance) between two strings.
    Operations: insert, delete, replace
    
    Args:
        word1: str - First string
        word2: str - Second string
    
    Returns:
        int: Minimum edit distance
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Initialize base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],     # Delete
                    dp[i][j - 1],     # Insert
                    dp[i - 1][j - 1]  # Replace
                )
    
    return dp[m][n]


def max_subarray_sum(nums):
    """
    Find maximum sum of contiguous subarray (Kadane's Algorithm).
    
    Args:
        nums: List[int] - Input array
    
    Returns:
        int: Maximum subarray sum
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums:
        return 0
    
    max_ending_here = max_so_far = nums[0]
    
    for i in range(1, len(nums)):
        max_ending_here = max(nums[i], max_ending_here + nums[i])
        max_so_far = max(max_so_far, max_ending_here)
    
    return max_so_far


def max_product_subarray(nums):
    """
    Find maximum product of contiguous subarray.
    
    Args:
        nums: List[int] - Input array
    
    Returns:
        int: Maximum subarray product
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not nums:
        return 0
    
    max_prod = min_prod = result = nums[0]
    
    for i in range(1, len(nums)):
        # If current number is negative, swap max and min
        if nums[i] < 0:
            max_prod, min_prod = min_prod, max_prod
        
        max_prod = max(nums[i], max_prod * nums[i])
        min_prod = min(nums[i], min_prod * nums[i])
        
        result = max(result, max_prod)
    
    return result


if __name__ == "__main__":
    print("=== Classic Dynamic Programming Problems Tests ===")
    
    # Test Fibonacci variations
    print("1. Fibonacci Sequence:")
    n = 10
    fib_rec = fibonacci_recursive(8)  # Use smaller n for recursive
    fib_memo = fibonacci_memoized(n)
    fib_tab = fibonacci_tabulated(n)
    fib_opt = fibonacci_optimized(n)
    
    print(f"Fibonacci({n}):")
    print(f"  Recursive (n=8): {fib_rec}")
    print(f"  Memoized: {fib_memo}")
    print(f"  Tabulated: {fib_tab}")
    print(f"  Optimized: {fib_opt}")
    
    assert fib_memo == fib_tab == fib_opt == 55
    print("✓ Fibonacci implementations work correctly")
    
    # Test climbing stairs
    print(f"\n2. Climbing Stairs:")
    stairs = climb_stairs(5)
    print(f"Ways to climb 5 stairs: {stairs}")
    assert stairs == 8
    
    cost_stairs = min_cost_climbing_stairs([10, 15, 20])
    print(f"Min cost to climb stairs [10, 15, 20]: {cost_stairs}")
    assert cost_stairs == 15
    print("✓ Climbing stairs works correctly")
    
    # Test house robber
    print(f"\n3. House Robber:")
    houses = [2, 7, 9, 3, 1]
    max_rob = house_robber(houses)
    print(f"Max money from {houses}: {max_rob}")
    assert max_rob == 12  # Rob houses 0, 2, 4 -> 2 + 9 + 1 = 12
    
    circular_houses = [2, 3, 2]
    max_rob_circular = house_robber_circular(circular_houses)
    print(f"Max money from circular {circular_houses}: {max_rob_circular}")
    assert max_rob_circular == 3
    print("✓ House robber works correctly")
    
    # Test coin change
    print(f"\n4. Coin Change:")
    coins = [1, 3, 4]
    amount = 6
    min_coins = coin_change(coins, amount)
    print(f"Min coins for amount {amount} with {coins}: {min_coins}")
    assert min_coins == 2  # 3 + 3 = 6
    
    ways = coin_change_combinations(coins, amount)
    print(f"Ways to make amount {amount}: {ways}")
    assert ways == 4  # [3,3], [1,1,4], [1,1,1,3], [1,1,1,1,1,1]
    print("✓ Coin change works correctly")
    
    # Test longest increasing subsequence
    print(f"\n5. Longest Increasing Subsequence:")
    lis_nums = [10, 9, 2, 5, 3, 7, 101, 18]
    lis_len = longest_increasing_subsequence(lis_nums)
    lis_len_opt = longest_increasing_subsequence_optimized(lis_nums)
    print(f"LIS length in {lis_nums}: {lis_len}")
    print(f"LIS length (optimized): {lis_len_opt}")
    assert lis_len == lis_len_opt == 4  # [2, 3, 7, 18]
    print("✓ Longest increasing subsequence works correctly")
    
    # Test longest common subsequence
    print(f"\n6. Longest Common Subsequence:")
    text1, text2 = "abcde", "ace"
    lcs_len = longest_common_subsequence(text1, text2)
    print(f"LCS length between '{text1}' and '{text2}': {lcs_len}")
    assert lcs_len == 3  # "ace"
    print("✓ Longest common subsequence works correctly")
    
    # Test edit distance
    print(f"\n7. Edit Distance:")
    word1, word2 = "horse", "ros"
    edit_dist = edit_distance(word1, word2)
    print(f"Edit distance between '{word1}' and '{word2}': {edit_dist}")
    assert edit_dist == 3  # horse -> rorse -> rose -> ros
    print("✓ Edit distance works correctly")
    
    # Test maximum subarray sum
    print(f"\n8. Maximum Subarray Sum (Kadane's Algorithm):")
    kadane_nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    max_sum = max_subarray_sum(kadane_nums)
    print(f"Max subarray sum in {kadane_nums}: {max_sum}")
    assert max_sum == 6  # [4, -1, 2, 1]
    print("✓ Maximum subarray sum works correctly")
    
    # Test maximum product subarray
    print(f"\n9. Maximum Product Subarray:")
    product_nums = [2, 3, -2, 4]
    max_prod = max_product_subarray(product_nums)
    print(f"Max product subarray in {product_nums}: {max_prod}")
    assert max_prod == 6  # [2, 3]
    
    product_nums2 = [-2, 0, -1]
    max_prod2 = max_product_subarray(product_nums2)
    print(f"Max product subarray in {product_nums2}: {max_prod2}")
    assert max_prod2 == 0
    print("✓ Maximum product subarray works correctly")
    
    print("\n✅ All classic DP problem tests passed!")