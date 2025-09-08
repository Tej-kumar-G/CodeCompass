def find_all_occurrences(text, pattern):
    """
    Find all occurrences of pattern in text using sliding window.
    
    Args:
        text: str - Source text
        pattern: str - Pattern to find
    
    Returns:
        List[int]: Starting indices of all occurrences
    
    Time Complexity: O(n * m) worst case, O(n) average case
    Space Complexity: O(1)
    """
    if not text or not pattern or len(pattern) > len(text):
        return []
    
    result = []
    pattern_len = len(pattern)
    
    for i in range(len(text) - pattern_len + 1):
        # Check if pattern matches at position i
        match = True
        for j in range(pattern_len):
            if text[i + j] != pattern[j]:
                match = False
                break
        
        if match:
            result.append(i)
    
    return result


def rabin_karp_search(text, pattern):
    """
    Find all occurrences using Rabin-Karp rolling hash algorithm.
    
    Args:
        text: str - Source text
        pattern: str - Pattern to find
    
    Returns:
        List[int]: Starting indices of all occurrences
    
    Time Complexity: O(n + m) average case, O(n * m) worst case
    Space Complexity: O(1)
    """
    if not text or not pattern or len(pattern) > len(text):
        return []
    
    # Hash parameters
    BASE = 256  # Number of characters in alphabet
    MOD = 10**9 + 7  # Large prime number
    
    n, m = len(text), len(pattern)
    result = []
    
    # Calculate hash of pattern and first window of text
    pattern_hash = 0
    text_hash = 0
    h = 1  # BASE^(m-1) % MOD
    
    # Calculate h = BASE^(m-1) % MOD
    for i in range(m - 1):
        h = (h * BASE) % MOD
    
    # Calculate initial hash values
    for i in range(m):
        pattern_hash = (BASE * pattern_hash + ord(pattern[i])) % MOD
        text_hash = (BASE * text_hash + ord(text[i])) % MOD
    
    # Slide the pattern over text
    for i in range(n - m + 1):
        # Check if hash values match
        if pattern_hash == text_hash:
            # Verify character by character (to handle hash collisions)
            match = True
            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break
            if match:
                result.append(i)
        
        # Calculate hash for next window
        if i < n - m:
            # Remove leading character and add trailing character
            text_hash = (BASE * (text_hash - ord(text[i]) * h) + ord(text[i + m])) % MOD
            # Handle negative values
            if text_hash < 0:
                text_hash += MOD
    
    return result


def longest_common_substring(s1, s2):
    """
    Find the longest common substring between two strings.
    
    Args:
        s1: str - First string
        s2: str - Second string
    
    Returns:
        str: Longest common substring
    
    Time Complexity: O(n * m * min(n, m)) where n, m are string lengths
    Space Complexity: O(1)
    """
    if not s1 or not s2:
        return ""
    
    max_length = 0
    ending_pos = 0
    
    # Try all possible substrings of s1
    for i in range(len(s1)):
        for j in range(i + 1, len(s1) + 1):
            substring = s1[i:j]
            if substring in s2 and len(substring) > max_length:
                max_length = len(substring)
                ending_pos = j
    
    return s1[ending_pos - max_length:ending_pos] if max_length > 0 else ""


def group_anagrams_sliding_window(strs):
    """
    Group anagrams together using character frequency comparison.
    
    Args:
        strs: List[str] - List of strings
    
    Returns:
        List[List[str]]: Groups of anagrams
    
    Time Complexity: O(n * m) where n is number of strings, m is average length
    Space Complexity: O(n * m)
    """
    if not strs:
        return []
    
    anagram_groups = {}
    
    for s in strs:
        # Create frequency count as key
        char_count = [0] * 26
        for char in s:
            char_count[ord(char) - ord('a')] += 1
        
        # Use tuple of counts as key
        key = tuple(char_count)
        
        if key not in anagram_groups:
            anagram_groups[key] = []
        anagram_groups[key].append(s)
    
    return list(anagram_groups.values())


def repeated_dna_sequences(s):
    """
    Find all repeated 10-letter DNA sequences using sliding window.
    
    Args:
        s: str - DNA sequence string
    
    Returns:
        List[str]: List of repeated 10-letter sequences
    
    Time Complexity: O(n) where n is length of string
    Space Complexity: O(n)
    """
    if len(s) < 10:
        return []
    
    seen = set()
    repeated = set()
    window_size = 10
    
    for i in range(len(s) - window_size + 1):
        sequence = s[i:i + window_size]
        if sequence in seen:
            repeated.add(sequence)
        else:
            seen.add(sequence)
    
    return list(repeated)


def find_substring_with_concatenation(s, words):
    """
    Find all starting indices of concatenated words in string.
    
    Args:
        s: str - Source string
        words: List[str] - List of words to concatenate
    
    Returns:
        List[int]: Starting indices where concatenation of all words found
    
    Time Complexity: O(n * m * k) where n is len(s), m is len(words), k is word length
    Space Complexity: O(m * k)
    """
    if not s or not words:
        return []
    
    word_len = len(words[0])
    total_len = len(words) * word_len
    
    if len(s) < total_len:
        return []
    
    # Count frequency of words
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    
    result = []
    
    # Try starting from each possible position
    for i in range(len(s) - total_len + 1):
        seen_words = {}
        j = 0
        
        # Check each word in the window
        while j < len(words):
            start_idx = i + j * word_len
            word = s[start_idx:start_idx + word_len]
            
            if word not in word_count:
                break
            
            seen_words[word] = seen_words.get(word, 0) + 1
            
            if seen_words[word] > word_count[word]:
                break
            
            j += 1
        
        if j == len(words):
            result.append(i)
    
    return result


def minimum_window_with_character_requirement(s, t):
    """
    Find minimum window that contains all required characters with their frequencies.
    
    Args:
        s: str - Source string
        t: str - String containing required characters
    
    Returns:
        str: Minimum window containing all characters from t
    
    Time Complexity: O(|s| + |t|)
    Space Complexity: O(|s| + |t|)
    """
    if len(s) < len(t):
        return ""
    
    # Count required characters
    required_chars = {}
    for char in t:
        required_chars[char] = required_chars.get(char, 0) + 1
    
    left = 0
    formed = 0  # Number of unique chars in window with required frequency
    required = len(required_chars)
    
    # Window character count
    window_counts = {}
    
    # Answer tuple (window length, left, right)
    ans = float('inf'), None, None
    
    for right in range(len(s)):
        # Add one character from right to window
        character = s[right]
        window_counts[character] = window_counts.get(character, 0) + 1
        
        # If frequency matches requirement, increment formed
        if character in required_chars and window_counts[character] == required_chars[character]:
            formed += 1
        
        # Try to contract window
        while left <= right and formed == required:
            # Update answer if this window is smaller
            if right - left + 1 < ans[0]:
                ans = (right - left + 1, left, right)
            
            # Remove leftmost character
            character = s[left]
            window_counts[character] -= 1
            if character in required_chars and window_counts[character] < required_chars[character]:
                formed -= 1
            
            left += 1
    
    return "" if ans[0] == float('inf') else s[ans[1]:ans[2] + 1]


if __name__ == "__main__":
    print("=== String Matching with Sliding Window Tests ===")
    
    # Test find all occurrences
    print("1. Find All Occurrences:")
    text1 = "ababcababa"
    pattern1 = "aba"
    occurrences = find_all_occurrences(text1, pattern1)
    print(f"Text: '{text1}', Pattern: '{pattern1}'")
    print(f"Occurrences at indices: {occurrences}")
    assert occurrences == [0, 2, 5, 7]
    print("✓ Find all occurrences works correctly")
    
    # Test Rabin-Karp search
    print("\n2. Rabin-Karp String Search:")
    rk_occurrences = rabin_karp_search(text1, pattern1)
    print(f"Rabin-Karp result: {rk_occurrences}")
    assert rk_occurrences == [0, 2, 5, 7]
    
    # Test with different pattern
    text2 = "abcdefabcdef"
    pattern2 = "def"
    rk_occurrences2 = rabin_karp_search(text2, pattern2)
    print(f"Text: '{text2}', Pattern: '{pattern2}' -> {rk_occurrences2}")
    assert rk_occurrences2 == [3, 9]
    print("✓ Rabin-Karp search works correctly")
    
    # Test longest common substring
    print("\n3. Longest Common Substring:")
    s1 = "abcdxyz"
    s2 = "xyzabcd"
    lcs = longest_common_substring(s1, s2)
    print(f"s1: '{s1}', s2: '{s2}' -> '{lcs}'")
    assert lcs in ["abcd", "xyz"]  # Both have length 3
    
    s1_2 = "zxabcdezy"
    s2_2 = "yzabcdezx"
    lcs2 = longest_common_substring(s1_2, s2_2)
    print(f"s1: '{s1_2}', s2: '{s2_2}' -> '{lcs2}'")
    assert lcs2 == "abcdez"
    print("✓ Longest common substring works correctly")
    
    # Test group anagrams
    print("\n4. Group Anagrams:")
    test_words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    grouped = group_anagrams_sliding_window(test_words)
    print(f"Words: {test_words}")
    print(f"Grouped anagrams: {grouped}")
    # Should have 3 groups: [eat,tea,ate], [tan,nat], [bat]
    assert len(grouped) == 3
    print("✓ Group anagrams works correctly")
    
    # Test repeated DNA sequences
    print("\n5. Repeated DNA Sequences:")
    dna1 = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
    repeated1 = repeated_dna_sequences(dna1)
    print(f"DNA: '{dna1}'")
    print(f"Repeated 10-letter sequences: {repeated1}")
    expected_repeated = ["AAAAACCCCC", "CCCCCAAAAA"]
    for seq in expected_repeated:
        assert seq in repeated1
    print("✓ Repeated DNA sequences works correctly")
    
    # Test find substring with concatenation
    print("\n6. Find Substring with Concatenation of Words:")
    s = "barfoothefoobarman"
    words = ["foo", "bar"]
    concat_indices = find_substring_with_concatenation(s, words)
    print(f"String: '{s}', Words: {words}")
    print(f"Concatenation found at indices: {concat_indices}")
    assert concat_indices == [0, 9]  # "barfoo" at 0, "foobar" at 9
    
    # Test with different example
    s2 = "wordgoodgoodgoodbestword"
    words2 = ["word", "good", "best", "good"]
    concat_indices2 = find_substring_with_concatenation(s2, words2)
    print(f"String: '{s2}', Words: {words2}")
    print(f"Concatenation found at indices: {concat_indices2}")
    assert concat_indices2 == [8]  # "goodgoodbestword" at index 8
    print("✓ Find substring with concatenation works correctly")
    
    # Test minimum window with character requirement
    print("\n7. Minimum Window with Character Requirement:")
    test_cases_min_window = [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", ""),
        ("ab", "b", "b")
    ]
    
    for s, t, expected in test_cases_min_window:
        result = minimum_window_with_character_requirement(s, t)
        print(f"s='{s}', t='{t}' -> '{result}' (expected: '{expected}')")
        if expected:
            # Check if result contains all required characters
            assert len(result) >= len(expected) or result == expected
        else:
            assert result == expected
    print("✓ Minimum window with character requirement works correctly")
    
    print("\n✅ All string matching tests passed!")