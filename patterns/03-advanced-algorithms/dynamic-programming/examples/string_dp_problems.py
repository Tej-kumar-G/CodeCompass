def longest_palindromic_subsequence(s):
    """
    Find length of longest palindromic subsequence in string.
    
    Args:
        s: str - Input string
    
    Returns:
        int: Length of longest palindromic subsequence
    
    Time Complexity: O(n²)
    Space Complexity: O(n²)
    """
    n = len(s)
    # dp[i][j] = length of LPS in s[i:j+1]
    dp = [[0] * n for _ in range(n)]
    
    # Single characters are palindromes of length 1
    for i in range(n):
        dp[i][i] = 1
    
    # Fill for substrings of length 2 to n
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            
            if s[i] == s[j]:
                if length == 2:
                    dp[i][j] = 2
                else:
                    dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    
    return dp[0][n - 1]


def count_palindromic_subsequences(s):
    """
    Count number of distinct palindromic subsequences.
    
    Args:
        s: str - Input string
    
    Returns:
        int: Number of distinct palindromic subsequences
    
    Time Complexity: O(n²)
    Space Complexity: O(n²)
    """
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    # Single characters
    for i in range(n):
        dp[i][i] = 1
    
    # Fill for substrings of length 2 to n
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            
            if s[i] == s[j]:
                dp[i][j] = dp[i + 1][j] + dp[i][j - 1] + 1
            else:
                dp[i][j] = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1]
    
    return dp[0][n - 1]


def min_insertions_palindrome(s):
    """
    Find minimum insertions needed to make string palindrome.
    
    Args:
        s: str - Input string
    
    Returns:
        int: Minimum insertions needed
    
    Time Complexity: O(n²)
    Space Complexity: O(n²)
    """
    n = len(s)
    # Minimum insertions = n - LPS length
    lps_length = longest_palindromic_subsequence(s)
    return n - lps_length


def min_deletions_palindrome(s):
    """
    Find minimum deletions needed to make string palindrome.
    
    Args:
        s: str - Input string
    
    Returns:
        int: Minimum deletions needed
    
    Time Complexity: O(n²)
    Space Complexity: O(n²)
    """
    n = len(s)
    # Minimum deletions = n - LPS length
    lps_length = longest_palindromic_subsequence(s)
    return n - lps_length


def longest_common_substring(s1, s2):
    """
    Find length of longest common substring.
    
    Args:
        s1: str - First string
        s2: str - Second string
    
    Returns:
        int: Length of longest common substring
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_length = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                max_length = max(max_length, dp[i][j])
            else:
                dp[i][j] = 0
    
    return max_length


def shortest_common_supersequence(s1, s2):
    """
    Find length of shortest common supersequence.
    
    Args:
        s1: str - First string
        s2: str - Second string
    
    Returns:
        int: Length of shortest common supersequence
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s1), len(s2)
    
    # LCS length
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    lcs_length = dp[m][n]
    # SCS length = m + n - LCS length
    return m + n - lcs_length


def distinct_subsequences(s, t):
    """
    Count distinct subsequences of s that equal t.
    
    Args:
        s: str - Source string
        t: str - Target string
    
    Returns:
        int: Number of distinct subsequences
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Empty target can be formed by any source in 1 way
    for i in range(m + 1):
        dp[i][0] = 1
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i - 1][j]  # Don't use s[i-1]
            
            if s[i - 1] == t[j - 1]:
                dp[i][j] += dp[i - 1][j - 1]  # Use s[i-1]
    
    return dp[m][n]


def is_interleaving(s1, s2, s3):
    """
    Check if s3 is interleaving of s1 and s2.
    
    Args:
        s1: str - First string
        s2: str - Second string
        s3: str - Target string
    
    Returns:
        bool: True if s3 is interleaving of s1 and s2
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n, p = len(s1), len(s2), len(s3)
    
    if m + n != p:
        return False
    
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    
    # Fill first row
    for j in range(1, n + 1):
        dp[0][j] = dp[0][j - 1] and s2[j - 1] == s3[j - 1]
    
    # Fill first column
    for i in range(1, m + 1):
        dp[i][0] = dp[i - 1][0] and s1[i - 1] == s3[i - 1]
    
    # Fill rest of the table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = ((dp[i - 1][j] and s1[i - 1] == s3[i + j - 1]) or
                       (dp[i][j - 1] and s2[j - 1] == s3[i + j - 1]))
    
    return dp[m][n]


def word_break(s, word_dict):
    """
    Check if string can be segmented into dictionary words.
    
    Args:
        s: str - Input string
        word_dict: List[str] - Dictionary of words
    
    Returns:
        bool: True if string can be segmented
    
    Time Complexity: O(n² * m) where n is string length, m is avg word length
    Space Complexity: O(n)
    """
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True  # Empty string can be segmented
    
    word_set = set(word_dict)
    
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[n]


def word_break_count(s, word_dict):
    """
    Count number of ways to segment string using dictionary words.
    
    Args:
        s: str - Input string
        word_dict: List[str] - Dictionary of words
    
    Returns:
        int: Number of ways to segment string
    
    Time Complexity: O(n² * m)
    Space Complexity: O(n)
    """
    n = len(s)
    dp = [0] * (n + 1)
    dp[0] = 1  # One way to segment empty string
    
    word_set = set(word_dict)
    
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] > 0 and s[j:i] in word_set:
                dp[i] += dp[j]
    
    return dp[n]


def palindrome_partitioning_min_cuts(s):
    """
    Find minimum cuts needed to partition string into palindromes.
    
    Args:
        s: str - Input string
    
    Returns:
        int: Minimum number of cuts needed
    
    Time Complexity: O(n²)
    Space Complexity: O(n²)
    """
    n = len(s)
    
    # is_palindrome[i][j] = True if s[i:j+1] is palindrome
    is_palindrome = [[False] * n for _ in range(n)]
    
    # Every single character is palindrome
    for i in range(n):
        is_palindrome[i][i] = True
    
    # Check for palindromes of length 2
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            is_palindrome[i][i + 1] = True
    
    # Check for palindromes of length 3 and more
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and is_palindrome[i + 1][j - 1]:
                is_palindrome[i][j] = True
    
    # dp[i] = minimum cuts needed for s[0:i+1]
    dp = [float('inf')] * n
    
    for i in range(n):
        if is_palindrome[0][i]:
            dp[i] = 0
        else:
            for j in range(i):
                if is_palindrome[j + 1][i]:
                    dp[i] = min(dp[i], dp[j] + 1)
    
    return dp[n - 1]


def regular_expression_matching(s, p):
    """
    Check if string matches pattern with '.' and '*' wildcards.
    
    Args:
        s: str - Input string
        p: str - Pattern with '.' (any char) and '*' (zero or more of preceding)
    
    Returns:
        bool: True if string matches pattern
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    
    # Empty pattern matches empty string
    dp[0][0] = True
    
    # Handle patterns like a*, a*b*, a*b*c* (can match empty string)
    for j in range(2, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == '*':
                # Two cases: use * (match one or more) or don't use * (match zero)
                dp[i][j] = dp[i][j - 2]  # Don't use *
                if p[j - 2] == s[i - 1] or p[j - 2] == '.':
                    dp[i][j] = dp[i][j] or dp[i - 1][j]  # Use *
            elif p[j - 1] == '.' or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
    
    return dp[m][n]


def wildcard_pattern_matching(s, p):
    """
    Check if string matches pattern with '?' and '*' wildcards.
    
    Args:
        s: str - Input string
        p: str - Pattern with '?' (any single char) and '*' (any sequence)
    
    Returns:
        bool: True if string matches pattern
    
    Time Complexity: O(m * n)
    Space Complexity: O(m * n)
    """
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    
    # Empty pattern matches empty string
    dp[0][0] = True
    
    # Handle patterns that start with *
    for j in range(1, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 1]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == '*':
                dp[i][j] = dp[i - 1][j] or dp[i][j - 1]
            elif p[j - 1] == '?' or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
    
    return dp[m][n]


if __name__ == "__main__":
    print("=== String Dynamic Programming Problems Tests ===")
    
    # Test longest palindromic subsequence
    print("1. Longest Palindromic Subsequence:")
    lps_string = "bbbab"
    lps_length = longest_palindromic_subsequence(lps_string)
    print(f"String: '{lps_string}', LPS length: {lps_length}")
    assert lps_length == 4  # "bbbb"
    print("✓ Longest palindromic subsequence works correctly")
    
    # Test count palindromic subsequences
    print(f"\n2. Count Palindromic Subsequences:")
    count_palindromes = count_palindromic_subsequences("aab")
    print(f"String: 'aab', palindromic subsequences: {count_palindromes}")
    # "a", "a", "b", "aa" = 4 subsequences
    assert count_palindromes == 4
    print("✓ Count palindromic subsequences works correctly")
    
    # Test minimum insertions/deletions for palindrome
    print(f"\n3. Minimum Operations for Palindrome:")
    palindrome_string = "abcda"
    min_insertions = min_insertions_palindrome(palindrome_string)
    min_deletions = min_deletions_palindrome(palindrome_string)
    print(f"String: '{palindrome_string}'")
    print(f"Min insertions: {min_insertions}")
    print(f"Min deletions: {min_deletions}")
    
    # Should be equal since both are n - LPS_length
    assert min_insertions == min_deletions
    print("✓ Minimum operations for palindrome work correctly")
    
    # Test longest common substring
    print(f"\n4. Longest Common Substring:")
    lcs_s1, lcs_s2 = "abcdxyz", "xyzabcd"
    lcs_substring_length = longest_common_substring(lcs_s1, lcs_s2)
    print(f"Strings: '{lcs_s1}', '{lcs_s2}'")
    print(f"Longest common substring length: {lcs_substring_length}")
    assert lcs_substring_length == 4  # "abcd"
    print("✓ Longest common substring works correctly")
    
    # Test shortest common supersequence
    print(f"\n5. Shortest Common Supersequence:")
    scs_s1, scs_s2 = "abac", "cab"
    scs_length = shortest_common_supersequence(scs_s1, scs_s2)
    print(f"Strings: '{scs_s1}', '{scs_s2}'")
    print(f"SCS length: {scs_length}")
    assert scs_length == 5  # "cabac"
    print("✓ Shortest common supersequence works correctly")
    
    # Test distinct subsequences
    print(f"\n6. Distinct Subsequences:")
    ds_s, ds_t = "rabbbit", "rabbit"
    ds_count = distinct_subsequences(ds_s, ds_t)
    print(f"String: '{ds_s}', Target: '{ds_t}'")
    print(f"Distinct subsequences: {ds_count}")
    assert ds_count == 3  # Three ways to pick "rabbit" from "rabbbit"
    print("✓ Distinct subsequences works correctly")
    
    # Test interleaving strings
    print(f"\n7. Interleaving Strings:")
    il_s1, il_s2, il_s3 = "aabcc", "dbbca", "aadbbcbcac"
    is_interleaved = is_interleaving(il_s1, il_s2, il_s3)
    print(f"s1: '{il_s1}', s2: '{il_s2}', s3: '{il_s3}'")
    print(f"Is interleaving: {is_interleaved}")
    assert is_interleaved == True
    print("✓ Interleaving strings works correctly")
    
    # Test word break
    print(f"\n8. Word Break:")
    wb_string = "leetcode"
    wb_dict = ["leet", "code"]
    can_break = word_break(wb_string, wb_dict)
    break_count = word_break_count(wb_string, wb_dict)
    print(f"String: '{wb_string}', Dictionary: {wb_dict}")
    print(f"Can break: {can_break}")
    print(f"Number of ways: {break_count}")
    
    assert can_break == True
    assert break_count == 1
    print("✓ Word break works correctly")
    
    # Test palindrome partitioning
    print(f"\n9. Palindrome Partitioning Min Cuts:")
    pp_string = "aab"
    min_cuts = palindrome_partitioning_min_cuts(pp_string)
    print(f"String: '{pp_string}'")
    print(f"Minimum cuts: {min_cuts}")
    assert min_cuts == 1  # "aa" | "b"
    print("✓ Palindrome partitioning min cuts works correctly")
    
    # Test regular expression matching
    print(f"\n10. Regular Expression Matching:")
    regex_test_cases = [
        ("aa", "a", False),
        ("aa", "a*", True),
        ("ab", ".*", True),
        ("aab", "c*a*b", True)
    ]
    
    for s, p, expected in regex_test_cases:
        result = regular_expression_matching(s, p)
        print(f"String: '{s}', Pattern: '{p}' -> {result} (expected: {expected})")
        assert result == expected
    print("✓ Regular expression matching works correctly")
    
    # Test wildcard pattern matching
    print(f"\n11. Wildcard Pattern Matching:")
    wildcard_test_cases = [
        ("aa", "a", False),
        ("aa", "*", True),
        ("cb", "?a", False),
        ("adceb", "*a*b*", True)
    ]
    
    for s, p, expected in wildcard_test_cases:
        result = wildcard_pattern_matching(s, p)
        print(f"String: '{s}', Pattern: '{p}' -> {result} (expected: {expected})")
        assert result == expected
    print("✓ Wildcard pattern matching works correctly")
    
    print("\n✅ All string DP problem tests passed!")