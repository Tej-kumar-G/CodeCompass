def is_palindrome_string(s):
    """
    Check if a string is a palindrome (case-insensitive, alphanumeric only).
    
    Args:
        s: str - Input string
    
    Returns:
        bool: True if string is palindrome, False otherwise
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    left, right = 0, len(s) - 1
    
    while left < right:
        # Skip non-alphanumeric characters from left
        while left < right and not s[left].isalnum():
            left += 1
        
        # Skip non-alphanumeric characters from right
        while left < right and not s[right].isalnum():
            right -= 1
        
        # Compare characters (case-insensitive)
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True


def is_palindrome_number(x):
    """
    Check if an integer is a palindrome without converting to string.
    
    Args:
        x: int - Input integer
    
    Returns:
        bool: True if integer is palindrome, False otherwise
    
    Time Complexity: O(log n) where n is the input number
    Space Complexity: O(1)
    """
    # Negative numbers are not palindromes
    if x < 0:
        return False
    
    # Single digit numbers are palindromes
    if x < 10:
        return True
    
    # Numbers ending in 0 (except 0 itself) are not palindromes
    if x % 10 == 0:
        return False
    
    reversed_half = 0
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10
        x //= 10
    
    # For even number of digits: x == reversed_half
    # For odd number of digits: x == reversed_half // 10
    return x == reversed_half or x == reversed_half // 10


def longest_palindromic_substring(s):
    """
    Find the longest palindromic substring using expand around centers.
    
    Args:
        s: str - Input string
    
    Returns:
        str: Longest palindromic substring
    
    Time Complexity: O(n²)
    Space Complexity: O(1)
    """
    if not s:
        return ""
    
    start = 0
    max_len = 1
    
    def expand_around_center(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1  # Length of palindrome
    
    for i in range(len(s)):
        # Check for odd-length palindromes (center at i)
        len1 = expand_around_center(i, i)
        
        # Check for even-length palindromes (center between i and i+1)
        len2 = expand_around_center(i, i + 1)
        
        # Update maximum length palindrome found
        current_max = max(len1, len2)
        if current_max > max_len:
            max_len = current_max
            start = i - (current_max - 1) // 2
    
    return s[start:start + max_len]


def can_form_palindrome(s):
    """
    Check if a string can be rearranged to form a palindrome.
    
    Args:
        s: str - Input string
    
    Returns:
        bool: True if string can form palindrome, False otherwise
    
    Time Complexity: O(n)
    Space Complexity: O(1) - at most 26 characters for lowercase letters
    """
    char_count = {}
    
    # Count frequency of each character
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Count how many characters have odd frequency
    odd_count = 0
    for count in char_count.values():
        if count % 2 == 1:
            odd_count += 1
    
    # A palindrome can have at most one character with odd frequency
    return odd_count <= 1


def valid_palindrome_with_deletion(s):
    """
    Check if a string is a palindrome after deleting at most one character.
    
    Args:
        s: str - Input string
    
    Returns:
        bool: True if valid palindrome after at most one deletion
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    def is_palindrome_range(left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
    
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            # Try deleting character at left or right position
            return (is_palindrome_range(left + 1, right) or 
                    is_palindrome_range(left, right - 1))
        left += 1
        right -= 1
    
    return True  # Already a palindrome


def count_palindromic_substrings(s):
    """
    Count the number of palindromic substrings in a string.
    
    Args:
        s: str - Input string
    
    Returns:
        int: Number of palindromic substrings
    
    Time Complexity: O(n²)
    Space Complexity: O(1)
    """
    if not s:
        return 0
    
    count = 0
    
    def expand_and_count(left, right):
        count = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            count += 1
            left -= 1
            right += 1
        return count
    
    for i in range(len(s)):
        # Count odd-length palindromes centered at i
        count += expand_and_count(i, i)
        
        # Count even-length palindromes centered between i and i+1
        count += expand_and_count(i, i + 1)
    
    return count


def shortest_palindrome_by_prepending(s):
    """
    Find the shortest palindrome by adding characters to the front.
    
    Args:
        s: str - Input string
    
    Returns:
        str: Shortest palindrome by prepending characters
    
    Time Complexity: O(n²)
    Space Complexity: O(n)
    """
    if not s:
        return s
    
    # Find the longest prefix that is also a suffix when reversed
    def get_failure_function(pattern):
        """KMP failure function for pattern matching"""
        lps = [0] * len(pattern)
        length = 0
        i = 1
        
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps
    
    # Create a new string: s + '#' + reverse(s)
    # This helps find the longest prefix of s that is also suffix of reverse(s)
    combined = s + '#' + s[::-1]
    lps = get_failure_function(combined)
    
    # The value at the end tells us the length of longest prefix of s
    # that matches a suffix of reverse(s)
    overlap = lps[-1]
    
    # Prepend the remaining characters from reverse of s
    return s[::-1][:-overlap] + s


if __name__ == "__main__":
    print("=== Palindrome Problems Tests ===")
    
    # Test string palindrome
    print("1. String Palindrome Check:")
    test_strings = [
        "A man, a plan, a canal: Panama",
        "race a car",
        "Was it a car or a cat I saw?",
        "",
        "a"
    ]
    
    for test_str in test_strings:
        result = is_palindrome_string(test_str)
        print(f"'{test_str}' -> {result}")
    
    assert is_palindrome_string("A man, a plan, a canal: Panama") == True
    assert is_palindrome_string("race a car") == False
    assert is_palindrome_string("") == True
    print("✓ String palindrome check works correctly")
    
    # Test number palindrome
    print("\n2. Number Palindrome Check:")
    test_numbers = [121, -121, 10, 12321, 123454321, 0]
    
    for num in test_numbers:
        result = is_palindrome_number(num)
        print(f"{num} -> {result}")
    
    assert is_palindrome_number(121) == True
    assert is_palindrome_number(-121) == False
    assert is_palindrome_number(10) == False
    assert is_palindrome_number(12321) == True
    print("✓ Number palindrome check works correctly")
    
    # Test longest palindromic substring
    print("\n3. Longest Palindromic Substring:")
    test_lps = ["babad", "cbbd", "ac", "racecar"]
    
    for s in test_lps:
        result = longest_palindromic_substring(s)
        print(f"'{s}' -> '{result}'")
    
    assert longest_palindromic_substring("babad") in ["bab", "aba"]
    assert longest_palindromic_substring("cbbd") == "bb"
    assert longest_palindromic_substring("racecar") == "racecar"
    print("✓ Longest palindromic substring works correctly")
    
    # Test can form palindrome
    print("\n4. Can Form Palindrome:")
    test_form = ["aab", "abc", "aabbcc", "aabbccc"]
    
    for s in test_form:
        result = can_form_palindrome(s)
        print(f"'{s}' -> {result}")
    
    assert can_form_palindrome("aab") == True  # -> "aba"
    assert can_form_palindrome("abc") == False
    assert can_form_palindrome("aabbcc") == True  # -> "abccba"
    print("✓ Can form palindrome works correctly")
    
    # Test valid palindrome with deletion
    print("\n5. Valid Palindrome with One Deletion:")
    test_deletion = ["aba", "abca", "abc", "raceacar"]
    
    for s in test_deletion:
        result = valid_palindrome_with_deletion(s)
        print(f"'{s}' -> {result}")
    
    assert valid_palindrome_with_deletion("aba") == True
    assert valid_palindrome_with_deletion("abca") == True  # Remove 'c' -> "aba"
    assert valid_palindrome_with_deletion("abc") == False
    print("✓ Valid palindrome with deletion works correctly")
    
    # Test count palindromic substrings
    print("\n6. Count Palindromic Substrings:")
    test_count = ["abc", "aaa", "aba"]
    
    for s in test_count:
        result = count_palindromic_substrings(s)
        print(f"'{s}' -> {result} palindromic substrings")
    
    assert count_palindromic_substrings("abc") == 3  # "a", "b", "c"
    assert count_palindromic_substrings("aaa") == 6  # "a", "a", "a", "aa", "aa", "aaa"
    assert count_palindromic_substrings("aba") == 4  # "a", "b", "a", "aba"
    print("✓ Count palindromic substrings works correctly")
    
    # Test shortest palindrome by prepending
    print("\n7. Shortest Palindrome by Prepending:")
    test_prepend = ["aacecaaa", "abcd", "a"]
    
    for s in test_prepend:
        result = shortest_palindrome_by_prepending(s)
        print(f"'{s}' -> '{result}'")
    
    assert shortest_palindrome_by_prepending("aacecaaa") == "aaacecaaa"
    assert shortest_palindrome_by_prepending("abcd") == "dcbabcd"
    print("✓ Shortest palindrome by prepending works correctly")
    
    print("\n✅ All palindrome problem tests passed!")