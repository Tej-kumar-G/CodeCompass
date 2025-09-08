def max_sum_subarray_size_k(nums, k):
    """
    Find maximum sum of subarray of size k using sliding window.
    
    Args:
        nums: List[int] - Array of integers
        k: int - Size of subarray
    
    Returns:
        int: Maximum sum of subarray of size k
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if len(nums) < k:
        return 0
    
    # Calculate sum of first window
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    # Slide the window
    for i in range(k, len(nums)):
        # Remove leftmost element, add rightmost element
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum


def average_of_subarrays_size_k(nums, k):
    """
    Find averages of all subarrays of size k.
    
    Args:
        nums: List[int] - Array of integers
        k: int - Size of subarray
    
    Returns:
        List[float]: List of averages of subarrays of size k
    
    Time Complexity: O(n)
    Space Complexity: O(n) for result array
    """
    if len(nums) < k:
        return []
    
    result = []
    window_sum = sum(nums[:k])
    result.append(window_sum / k)
    
    # Slide the window
    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i - k] + nums[i]
        result.append(window_sum / k)
    
    return result


def max_average_subarray_size_k(nums, k):
    """
    Find maximum average of subarray of size k.
    
    Args:
        nums: List[int] - Array of integers
        k: int - Size of subarray
    
    Returns:
        float: Maximum average of subarray of size k
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if len(nums) < k:
        return 0.0
    
    max_sum = sum(nums[:k])
    current_sum = max_sum
    
    for i in range(k, len(nums)):
        current_sum = current_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, current_sum)
    
    return max_sum / k


def contains_duplicates_within_k(nums, k):
    """
    Check if array contains duplicates within k distance.
    
    Args:
        nums: List[int] - Array of integers
        k: int - Maximum distance between duplicates
    
    Returns:
        bool: True if duplicates exist within k distance
    
    Time Complexity: O(n)
    Space Complexity: O(min(n, k))
    """
    if k <= 0:
        return False
    
    window_set = set()
    
    for i, num in enumerate(nums):
        # Remove element that's out of k-distance window
        if i > k:
            window_set.remove(nums[i - k - 1])
        
        # Check if current element is already in window
        if num in window_set:
            return True
        
        window_set.add(num)
    
    return False


def find_anagrams_fixed_window(s, p):
    """
    Find all start indices of p's anagrams in s using sliding window.
    
    Args:
        s: str - Source string
        p: str - Pattern string
    
    Returns:
        List[int]: Start indices of anagrams
    
    Time Complexity: O(n) where n is length of s
    Space Complexity: O(1) - at most 26 characters
    """
    if len(s) < len(p):
        return []
    
    # Count frequency of characters in pattern
    p_count = {}
    for char in p:
        p_count[char] = p_count.get(char, 0) + 1
    
    result = []
    window_count = {}
    window_size = len(p)
    
    # Initialize window
    for i in range(window_size):
        char = s[i]
        window_count[char] = window_count.get(char, 0) + 1
    
    # Check if first window is an anagram
    if window_count == p_count:
        result.append(0)
    
    # Slide the window
    for i in range(window_size, len(s)):
        # Add new character
        right_char = s[i]
        window_count[right_char] = window_count.get(right_char, 0) + 1
        
        # Remove old character
        left_char = s[i - window_size]
        window_count[left_char] -= 1
        if window_count[left_char] == 0:
            del window_count[left_char]
        
        # Check if current window is an anagram
        if window_count == p_count:
            result.append(i - window_size + 1)
    
    return result


def max_consecutive_ones_with_k_flips(nums, k):
    """
    Find maximum consecutive 1s after flipping at most k zeros.
    
    Args:
        nums: List[int] - Binary array (0s and 1s)
        k: int - Maximum number of zeros that can be flipped
    
    Returns:
        int: Maximum length of consecutive 1s
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left = 0
    max_length = 0
    zeros_count = 0
    
    for right in range(len(nums)):
        # Expand window by including nums[right]
        if nums[right] == 0:
            zeros_count += 1
        
        # Contract window if we have more than k zeros
        while zeros_count > k:
            if nums[left] == 0:
                zeros_count -= 1
            left += 1
        
        # Update maximum length
        max_length = max(max_length, right - left + 1)
    
    return max_length


def permutation_in_string(s1, s2):
    """
    Check if s2 contains any permutation of s1 as substring.
    
    Args:
        s1: str - Pattern string
        s2: str - Source string
    
    Returns:
        bool: True if s2 contains permutation of s1
    
    Time Complexity: O(n) where n is length of s2
    Space Complexity: O(1) - at most 26 characters
    """
    if len(s1) > len(s2):
        return False
    
    # Count frequency in s1
    s1_count = {}
    for char in s1:
        s1_count[char] = s1_count.get(char, 0) + 1
    
    window_count = {}
    window_size = len(s1)
    
    # Initialize first window
    for i in range(window_size):
        char = s2[i]
        window_count[char] = window_count.get(char, 0) + 1
    
    if window_count == s1_count:
        return True
    
    # Slide the window
    for i in range(window_size, len(s2)):
        # Add new character
        right_char = s2[i]
        window_count[right_char] = window_count.get(right_char, 0) + 1
        
        # Remove old character
        left_char = s2[i - window_size]
        window_count[left_char] -= 1
        if window_count[left_char] == 0:
            del window_count[left_char]
        
        if window_count == s1_count:
            return True
    
    return False


if __name__ == "__main__":
    print("=== Fixed Size Sliding Window Tests ===")
    
    # Test max sum subarray of size k
    print("1. Maximum Sum Subarray of Size K:")
    test_nums1 = [2, 1, 5, 1, 3, 2]
    k1 = 3
    max_sum = max_sum_subarray_size_k(test_nums1, k1)
    print(f"Array: {test_nums1}, k={k1}")
    print(f"Maximum sum of subarray size {k1}: {max_sum}")
    assert max_sum == 9  # [5, 1, 3]
    print("✓ Max sum subarray works correctly")
    
    # Test average of subarrays
    print("\n2. Average of Subarrays of Size K:")
    averages = average_of_subarrays_size_k(test_nums1, 3)
    print(f"Array: {test_nums1}, k=3")
    print(f"Averages: {averages}")
    expected_avgs = [8/3, 7/3, 9/3, 6/3]
    for i, avg in enumerate(averages):
        assert abs(avg - expected_avgs[i]) < 1e-9
    print("✓ Average of subarrays works correctly")
    
    # Test max average subarray
    print("\n3. Maximum Average Subarray:")
    max_avg = max_average_subarray_size_k(test_nums1, 3)
    print(f"Array: {test_nums1}, k=3")
    print(f"Maximum average: {max_avg}")
    assert abs(max_avg - 3.0) < 1e-9
    print("✓ Maximum average subarray works correctly")
    
    # Test contains duplicates within k
    print("\n4. Contains Duplicates Within K Distance:")
    test_cases_dup = [
        ([1, 2, 3, 1], 3, True),
        ([1, 0, 1, 1], 1, True),
        ([1, 2, 3, 1, 2, 3], 2, False)
    ]
    
    for nums, k, expected in test_cases_dup:
        result = contains_duplicates_within_k(nums, k)
        print(f"Array: {nums}, k={k} -> {result} (expected: {expected})")
        assert result == expected
    print("✓ Contains duplicates within k works correctly")
    
    # Test find anagrams
    print("\n5. Find All Anagrams in String:")
    s = "abab"
    p = "ab"
    anagram_indices = find_anagrams_fixed_window(s, p)
    print(f"String: '{s}', Pattern: '{p}'")
    print(f"Anagram start indices: {anagram_indices}")
    assert anagram_indices == [0, 2]
    
    s2 = "cbaebabacd"
    p2 = "abc"
    anagram_indices2 = find_anagrams_fixed_window(s2, p2)
    print(f"String: '{s2}', Pattern: '{p2}'")
    print(f"Anagram start indices: {anagram_indices2}")
    assert anagram_indices2 == [1, 6]
    print("✓ Find anagrams works correctly")
    
    # Test max consecutive ones with flips
    print("\n6. Max Consecutive 1s with K Flips:")
    test_binary = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
    k_flips = 2
    max_ones = max_consecutive_ones_with_k_flips(test_binary, k_flips)
    print(f"Binary array: {test_binary}, k={k_flips}")
    print(f"Max consecutive 1s after {k_flips} flips: {max_ones}")
    assert max_ones == 6  # [1,1,1,0,0,0] -> [1,1,1,1,1,1] (flip 2 zeros)
    print("✓ Max consecutive ones with flips works correctly")
    
    # Test permutation in string
    print("\n7. Permutation in String:")
    test_cases_perm = [
        ("ab", "eidbaooo", True),
        ("ab", "eidboaoo", False),
        ("adc", "dcda", True)
    ]
    
    for s1, s2, expected in test_cases_perm:
        result = permutation_in_string(s1, s2)
        print(f"s1='{s1}', s2='{s2}' -> {result} (expected: {expected})")
        assert result == expected
    print("✓ Permutation in string works correctly")
    
    print("\n✅ All fixed size sliding window tests passed!")