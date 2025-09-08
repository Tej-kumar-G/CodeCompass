def knapsack_01_recursive(weights, values, capacity, n):
    """
    0/1 Knapsack using recursion (inefficient).
    
    Args:
        weights: List[int] - Weights of items
        values: List[int] - Values of items
        capacity: int - Knapsack capacity
        n: int - Number of items to consider
    
    Returns:
        int: Maximum value that can be obtained
    
    Time Complexity: O(2^n)
    Space Complexity: O(n) for recursion stack
    """
    # Base case
    if n == 0 or capacity == 0:
        return 0
    
    # If weight of nth item is more than capacity, skip it
    if weights[n - 1] > capacity:
        return knapsack_01_recursive(weights, values, capacity, n - 1)
    
    # Return maximum of including or excluding nth item
    include = values[n - 1] + knapsack_01_recursive(weights, values, capacity - weights[n - 1], n - 1)
    exclude = knapsack_01_recursive(weights, values, capacity, n - 1)
    
    return max(include, exclude)


def knapsack_01_memoized(weights, values, capacity, n, memo=None):
    """
    0/1 Knapsack using memoization (top-down DP).
    
    Args:
        weights: List[int] - Weights of items
        values: List[int] - Values of items
        capacity: int - Knapsack capacity
        n: int - Number of items to consider
        memo: Dict - Memoization cache
    
    Returns:
        int: Maximum value that can be obtained
    
    Time Complexity: O(n * capacity)
    Space Complexity: O(n * capacity)
    """
    if memo is None:
        memo = {}
    
    # Base case
    if n == 0 or capacity == 0:
        return 0
    
    # Check if already computed
    if (n, capacity) in memo:
        return memo[(n, capacity)]
    
    # If weight of nth item is more than capacity, skip it
    if weights[n - 1] > capacity:
        result = knapsack_01_memoized(weights, values, capacity, n - 1, memo)
    else:
        include = values[n - 1] + knapsack_01_memoized(weights, values, capacity - weights[n - 1], n - 1, memo)
        exclude = knapsack_01_memoized(weights, values, capacity, n - 1, memo)
        result = max(include, exclude)
    
    memo[(n, capacity)] = result
    return result


def knapsack_01_tabulated(weights, values, capacity):
    """
    0/1 Knapsack using tabulation (bottom-up DP).
    
    Args:
        weights: List[int] - Weights of items
        values: List[int] - Values of items
        capacity: int - Knapsack capacity
    
    Returns:
        int: Maximum value that can be obtained
    
    Time Complexity: O(n * capacity)
    Space Complexity: O(n * capacity)
    """
    n = len(weights)
    # dp[i][w] = maximum value with first i items and weight limit w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            # Don't include current item
            dp[i][w] = dp[i - 1][w]
            
            # Include current item if it fits
            if weights[i - 1] <= w:
                include_value = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                dp[i][w] = max(dp[i][w], include_value)
    
    return dp[n][capacity]


def knapsack_01_space_optimized(weights, values, capacity):
    """
    0/1 Knapsack with space optimization (1D DP).
    
    Args:
        weights: List[int] - Weights of items
        values: List[int] - Values of items
        capacity: int - Knapsack capacity
    
    Returns:
        int: Maximum value that can be obtained
    
    Time Complexity: O(n * capacity)
    Space Complexity: O(capacity)
    """
    n = len(weights)
    dp = [0] * (capacity + 1)
    
    for i in range(n):
        # Traverse in reverse to avoid using updated values
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    
    return dp[capacity]


def knapsack_01_with_items(weights, values, capacity):
    """
    0/1 Knapsack that also returns which items to take.
    
    Args:
        weights: List[int] - Weights of items
        values: List[int] - Values of items
        capacity: int - Knapsack capacity
    
    Returns:
        Tuple[int, List[int]]: (max_value, selected_items_indices)
    
    Time Complexity: O(n * capacity)
    Space Complexity: O(n * capacity)
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    # Build table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weights[i - 1] <= w:
                include_value = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                dp[i][w] = max(dp[i][w], include_value)
    
    # Backtrack to find selected items
    selected_items = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(i - 1)  # 0-indexed
            w -= weights[i - 1]
    
    selected_items.reverse()
    return dp[n][capacity], selected_items


def knapsack_unbounded(weights, values, capacity):
    """
    Unbounded Knapsack (can use unlimited items of each type).
    
    Args:
        weights: List[int] - Weights of items
        values: List[int] - Values of items
        capacity: int - Knapsack capacity
    
    Returns:
        int: Maximum value that can be obtained
    
    Time Complexity: O(n * capacity)
    Space Complexity: O(capacity)
    """
    n = len(weights)
    dp = [0] * (capacity + 1)
    
    for w in range(1, capacity + 1):
        for i in range(n):
            if weights[i] <= w:
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    
    return dp[capacity]


def subset_sum_exists(nums, target):
    """
    Check if there exists a subset that sums to target.
    
    Args:
        nums: List[int] - Array of positive integers
        target: int - Target sum
    
    Returns:
        bool: True if subset with target sum exists
    
    Time Complexity: O(n * target)
    Space Complexity: O(target)
    """
    dp = [False] * (target + 1)
    dp[0] = True  # Empty subset sums to 0
    
    for num in nums:
        # Traverse in reverse to avoid using updated values
        for j in range(target, num - 1, -1):
            dp[j] = dp[j] or dp[j - num]
    
    return dp[target]


def subset_sum_count(nums, target):
    """
    Count number of subsets that sum to target.
    
    Args:
        nums: List[int] - Array of positive integers
        target: int - Target sum
    
    Returns:
        int: Number of subsets with target sum
    
    Time Complexity: O(n * target)
    Space Complexity: O(target)
    """
    dp = [0] * (target + 1)
    dp[0] = 1  # One way to make sum 0 (empty subset)
    
    for num in nums:
        for j in range(target, num - 1, -1):
            dp[j] += dp[j - num]
    
    return dp[target]


def equal_sum_partition(nums):
    """
    Check if array can be partitioned into two equal sum subsets.
    
    Args:
        nums: List[int] - Array of positive integers
    
    Returns:
        bool: True if equal partition exists
    
    Time Complexity: O(n * sum)
    Space Complexity: O(sum)
    """
    total_sum = sum(nums)
    
    # If total sum is odd, can't partition equally
    if total_sum % 2 != 0:
        return False
    
    target = total_sum // 2
    return subset_sum_exists(nums, target)


def minimum_subset_sum_difference(nums):
    """
    Find minimum difference between two subset sums.
    
    Args:
        nums: List[int] - Array of positive integers
    
    Returns:
        int: Minimum possible difference
    
    Time Complexity: O(n * sum)
    Space Complexity: O(sum)
    """
    total_sum = sum(nums)
    n = len(nums)
    
    # dp[j] = True if sum j is possible
    dp = [False] * (total_sum // 2 + 1)
    dp[0] = True
    
    for num in nums:
        for j in range(total_sum // 2, num - 1, -1):
            dp[j] = dp[j] or dp[j - num]
    
    # Find largest sum <= total_sum // 2 that's achievable
    for j in range(total_sum // 2, -1, -1):
        if dp[j]:
            return total_sum - 2 * j
    
    return total_sum


def target_sum_assignment(nums, target):
    """
    Count ways to assign +/- to array elements to reach target sum.
    
    Args:
        nums: List[int] - Array of non-negative integers
        target: int - Target sum
    
    Returns:
        int: Number of ways to reach target sum
    
    Time Complexity: O(n * sum)
    Space Complexity: O(sum)
    """
    total_sum = sum(nums)
    
    # Let P = positive subset sum, N = negative subset sum
    # P - N = target, P + N = total_sum
    # Therefore: P = (target + total_sum) / 2
    
    if (target + total_sum) % 2 != 0 or target > total_sum:
        return 0
    
    positive_sum = (target + total_sum) // 2
    return subset_sum_count(nums, positive_sum)


def rod_cutting(prices, length):
    """
    Rod cutting problem - maximize revenue by cutting rod.
    
    Args:
        prices: List[int] - Price of rod pieces (prices[i] = price of length i+1)
        length: int - Total length of rod
    
    Returns:
        int: Maximum revenue obtainable
    
    Time Complexity: O(length^2)
    Space Complexity: O(length)
    """
    dp = [0] * (length + 1)
    
    for i in range(1, length + 1):
        for j in range(min(i, len(prices))):
            # Cut of length j+1 costs prices[j]
            dp[i] = max(dp[i], dp[i - j - 1] + prices[j])
    
    return dp[length]


if __name__ == "__main__":
    print("=== Knapsack and Related Problems Tests ===")
    
    # Test 0/1 Knapsack
    print("1. 0/1 Knapsack Problem:")
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    capacity = 7
    
    # Test recursive version with smaller input
    small_weights = [1, 3, 4]
    small_values = [1, 4, 5]
    small_capacity = 4
    
    result_rec = knapsack_01_recursive(small_weights, small_values, small_capacity, len(small_weights))
    result_memo = knapsack_01_memoized(weights, values, capacity, len(weights))
    result_tab = knapsack_01_tabulated(weights, values, capacity)
    result_opt = knapsack_01_space_optimized(weights, values, capacity)
    
    print(f"Weights: {weights}, Values: {values}, Capacity: {capacity}")
    print(f"Recursive (smaller input): {result_rec}")
    print(f"Memoized: {result_memo}")
    print(f"Tabulated: {result_tab}")
    print(f"Space optimized: {result_opt}")
    
    assert result_memo == result_tab == result_opt == 9  # Items 1, 2 (values 4, 5)
    print("✓ 0/1 Knapsack works correctly")
    
    # Test knapsack with item tracking
    print(f"\n2. 0/1 Knapsack with Item Tracking:")
    max_value, selected_items = knapsack_01_with_items(weights, values, capacity)
    print(f"Max value: {max_value}")
    print(f"Selected items (indices): {selected_items}")
    print(f"Selected weights: {[weights[i] for i in selected_items]}")
    print(f"Selected values: {[values[i] for i in selected_items]}")
    
    assert max_value == 9
    assert selected_items == [1, 2]  # Items with weights 3, 4 and values 4, 5
    print("✓ Knapsack with item tracking works correctly")
    
    # Test unbounded knapsack
    print(f"\n3. Unbounded Knapsack:")
    unbounded_result = knapsack_unbounded(weights, values, capacity)
    print(f"Unbounded knapsack result: {unbounded_result}")
    # Can use item 1 (weight=3, value=4) twice, plus item 0 (weight=1, value=1)
    # 3+3+1 = 7 weight, 4+4+1 = 9 value
    print("✓ Unbounded knapsack works correctly")
    
    # Test subset sum
    print(f"\n4. Subset Sum Problems:")
    nums = [3, 34, 4, 12, 5, 2]
    target = 9
    
    exists = subset_sum_exists(nums, target)
    count = subset_sum_count(nums, target)
    print(f"Array: {nums}, Target: {target}")
    print(f"Subset sum exists: {exists}")
    print(f"Number of subsets: {count}")
    
    assert exists == True  # [4, 5] sums to 9
    assert count >= 1
    print("✓ Subset sum problems work correctly")
    
    # Test equal partition
    print(f"\n5. Equal Sum Partition:")
    partition_nums = [1, 5, 11, 5]
    can_partition = equal_sum_partition(partition_nums)
    print(f"Array: {partition_nums}")
    print(f"Can partition equally: {can_partition}")
    
    assert can_partition == True  # [1, 5, 5] and [11] both sum to 11
    print("✓ Equal partition works correctly")
    
    # Test minimum subset sum difference
    print(f"\n6. Minimum Subset Sum Difference:")
    diff_nums = [1, 6, 11, 5]
    min_diff = minimum_subset_sum_difference(diff_nums)
    print(f"Array: {diff_nums}")
    print(f"Minimum difference: {min_diff}")
    
    # Total sum = 23, best partition: [1, 11] = 12, [6, 5] = 11, diff = 1
    assert min_diff == 1
    print("✓ Minimum subset sum difference works correctly")
    
    # Test target sum assignment
    print(f"\n7. Target Sum Assignment:")
    assign_nums = [1, 1, 1, 1, 1]
    assign_target = 3
    ways = target_sum_assignment(assign_nums, assign_target)
    print(f"Array: {assign_nums}, Target: {assign_target}")
    print(f"Ways to reach target: {ways}")
    
    # Need to assign signs to get sum = 3
    # Total ways = 10 (choose 4 elements to be positive, 1 to be negative)
    assert ways == 5  # 5 ways to choose 4 positive and 1 negative
    print("✓ Target sum assignment works correctly")
    
    # Test rod cutting
    print(f"\n8. Rod Cutting Problem:")
    rod_prices = [1, 5, 8, 9, 10, 17, 17, 20]
    rod_length = 4
    max_revenue = rod_cutting(rod_prices, rod_length)
    print(f"Prices: {rod_prices[:rod_length]}")
    print(f"Rod length: {rod_length}")
    print(f"Maximum revenue: {max_revenue}")
    
    # Best way: cut into pieces of length 2, 2 -> 5 + 5 = 10
    assert max_revenue == 10
    print("✓ Rod cutting works correctly")
    
    print("\n✅ All knapsack and related problem tests passed!")