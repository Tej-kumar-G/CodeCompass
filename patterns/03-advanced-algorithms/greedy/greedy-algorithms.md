# Greedy Algorithms

## Recognition Triggers
- Problems asking for optimal solutions where local optimal choices lead to global optimum
- Scheduling, interval, or activity selection problems
- Problems involving sorting followed by greedy selection
- Optimization problems where "being greedy" (taking the best immediate choice) works
- Problems with exchange argument or stays-ahead proof applicability
- Resource allocation or task assignment problems

## Core Concept
- Make locally optimal choices at each step hoping to find global optimum
- Key insight: Greedy works when local optimal choices never need to be reconsidered
- Requires proof that greedy choice property and optimal substructure hold

## Time & Space Complexity
- **Time**: Usually O(n log n) due to sorting, O(n) for the greedy selection
- **Space**: O(1) additional space in most cases

## Implementation Template
```python
def activity_selection(activities):
    """Select maximum number of non-overlapping activities"""
    # Sort by end time
    activities.sort(key=lambda x: x[1])
    
    selected = [activities[0]]
    last_end_time = activities[0][1]
    
    for start, end in activities[1:]:
        if start >= last_end_time:
            selected.append((start, end))
            last_end_time = end
    
    return selected

def fractional_knapsack(items, capacity):
    """Fractional knapsack - can take fractions of items"""
    # Sort by value-to-weight ratio (descending)
    items.sort(key=lambda x: x[1]/x[0], reverse=True)
    
    total_value = 0
    remaining_capacity = capacity
    
    for weight, value in items:
        if remaining_capacity >= weight:
            # Take entire item
            total_value += value
            remaining_capacity -= weight
        else:
            # Take fraction of item
            fraction = remaining_capacity / weight
            total_value += value * fraction
            break
    
    return total_value

def job_scheduling_maximize_profit(jobs):
    """Schedule jobs to maximize profit (with deadlines)"""
    # Sort by profit (descending)
    jobs.sort(key=lambda x: x[1], reverse=True)
    
    # Find maximum deadline
    max_deadline = max(job[2] for job in jobs)
    
    # Track time slots
    time_slots = [-1] * max_deadline
    total_profit = 0
    
    for job_id, profit, deadline in jobs:
        # Find latest available slot before deadline
        for i in range(min(deadline, max_deadline) - 1, -1, -1):
            if time_slots[i] == -1:
                time_slots[i] = job_id
                total_profit += profit
                break
    
    return total_profit

def minimum_platforms(arrivals, departures):
    """Minimum number of platforms needed for trains"""
    arrivals.sort()
    departures.sort()
    
    platforms_needed = 1
    max_platforms = 1
    i = j = 0
    
    while i < len(arrivals) and j < len(departures):
        if arrivals[i] <= departures[j]:
            platforms_needed += 1
            i += 1
            max_platforms = max(max_platforms, platforms_needed)
        else:
            platforms_needed -= 1
            j += 1
    
    return max_platforms

def gas_station_circuit(gas, cost):
    """Find starting gas station to complete circuit"""
    total_gas = total_cost = current_gas = start = 0
    
    for i in range(len(gas)):
        total_gas += gas[i]
        total_cost += cost[i]
        current_gas += gas[i] - cost[i]
        
        # If current gas becomes negative, start from next station
        if current_gas < 0:
            start = i + 1
            current_gas = 0
    
    return start if total_gas >= total_cost else -1

def jump_game_minimum_jumps(nums):
    """Minimum jumps to reach end of array"""
    if len(nums) <= 1:
        return 0
    
    jumps = 0
    current_max_reach = 0
    next_max_reach = 0
    
    for i in range(len(nums)):
        next_max_reach = max(next_max_reach, i + nums[i])
        
        # If we've reached the limit of current jump
        if i == current_max_reach:
            jumps += 1
            current_max_reach = next_max_reach
            
            # If we can reach the end
            if current_max_reach >= len(nums) - 1:
                break
    
    return jumps

def candy_distribution(ratings):
    """Minimum candies to distribute to children based on ratings"""
    n = len(ratings)
    candies = [1] * n
    
    # Left to right pass
    for i in range(1, n):
        if ratings[i] > ratings[i-1]:
            candies[i] = candies[i-1] + 1
    
    # Right to left pass
    for i in range(n-2, -1, -1):
        if ratings[i] > ratings[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)
    
    return sum(candies)

def merge_intervals(intervals):
    """Merge overlapping intervals"""
    if not intervals:
        return []
    
    # Sort by start time
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    
    for current in intervals[1:]:
        last_merged = merged[-1]
        
        if current[0] <= last_merged[1]:
            # Overlapping intervals, merge them
            merged[-1] = [last_merged[0], max(last_merged[1], current[1])]
        else:
            # Non-overlapping interval, add to result
            merged.append(current)
    
    return merged

def minimum_arrows_burst_balloons(points):
    """Minimum arrows to burst all balloons"""
    if not points:
        return 0
    
    # Sort by end coordinate
    points.sort(key=lambda x: x[1])
    
    arrows = 1
    arrow_position = points[0][1]
    
    for start, end in points[1:]:
        # If current balloon can't be burst by current arrow
        if start > arrow_position:
            arrows += 1
            arrow_position = end
    
    return arrows

def task_scheduler_minimum_time(tasks, n):
    """Minimum time to execute all tasks with cooldown"""
    from collections import Counter
    
    task_count = Counter(tasks)
    max_freq = max(task_count.values())
    
    # Count tasks with maximum frequency
    max_freq_count = sum(1 for count in task_count.values() if count == max_freq)
    
    # Minimum time needed
    min_time = (max_freq - 1) * (n + 1) + max_freq_count
    
    # Can't be less than total number of tasks
    return max(min_time, len(tasks))

def wiggle_subsequence_max_length(nums):
    """Maximum length of wiggle subsequence"""
    if len(nums) < 2:
        return len(nums)
    
    up = down = 1
    
    for i in range(1, len(nums)):
        if nums[i] > nums[i-1]:
            up = down + 1
        elif nums[i] < nums[i-1]:
            down = up + 1
    
    return max(up, down)

def non_overlapping_intervals_min_removal(intervals):
    """Minimum intervals to remove to make non-overlapping"""
    if not intervals:
        return 0
    
    # Sort by end time
    intervals.sort(key=lambda x: x[1])
    
    count = 0
    end = intervals[0][1]
    
    for start, interval_end in intervals[1:]:
        if start < end:
            # Overlapping interval, remove it
            count += 1
        else:
            # Non-overlapping, update end
            end = interval_end
    
    return count

def partition_labels(s):
    """Partition string into as many parts as possible"""
    # Find last occurrence of each character
    last_occurrence = {}
    for i, char in enumerate(s):
        last_occurrence[char] = i
    
    partitions = []
    start = 0
    end = 0
    
    for i, char in enumerate(s):
        end = max(end, last_occurrence[char])
        
        # If we've reached the end of current partition
        if i == end:
            partitions.append(end - start + 1)
            start = i + 1
    
    return partitions

def assign_cookies(children, cookies):
    """Maximum children that can be satisfied with cookies"""
    children.sort()
    cookies.sort()
    
    child = cookie = satisfied = 0
    
    while child < len(children) and cookie < len(cookies):
        # If current cookie can satisfy current child
        if cookies[cookie] >= children[child]:
            satisfied += 1
            child += 1
        cookie += 1
    
    return satisfied
```

## Common Variations
1. **Activity/Interval Selection**: Choose maximum non-overlapping activities
2. **Scheduling Problems**: Job scheduling, task assignment with constraints
3. **Resource Allocation**: Platform assignment, bandwidth allocation
4. **Optimization Problems**: Knapsack (fractional), minimum spanning tree
5. **Array Problems**: Jump game, candy distribution, wiggle subsequence
6. **String Problems**: Partition labels, remove to make valid

## Example Problems
- **LeetCode 435**: Non-overlapping Intervals
- **LeetCode 452**: Minimum Number of Arrows to Burst Balloons
- **LeetCode 55**: Jump Game
- **LeetCode 45**: Jump Game II
- **LeetCode 134**: Gas Station
- **LeetCode 135**: Candy
- **LeetCode 56**: Merge Intervals
- **LeetCode 621**: Task Scheduler
- **LeetCode 376**: Wiggle Subsequence
- **LeetCode 763**: Partition Labels
- **LeetCode 455**: Assign Cookies