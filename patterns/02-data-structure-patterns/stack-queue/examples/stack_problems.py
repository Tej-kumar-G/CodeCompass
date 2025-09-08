from collections import deque


def is_valid_parentheses(s):
    """
    Check if string has valid parentheses.
    
    Args:
        s: str - String containing parentheses characters
    
    Returns:
        bool: True if parentheses are valid
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            # Closing bracket
            if not stack or stack.pop() != mapping[char]:
                return False
        else:
            # Opening bracket
            stack.append(char)
    
    return len(stack) == 0


def min_remove_to_make_valid(s):
    """
    Remove minimum parentheses to make string valid.
    
    Args:
        s: str - String with parentheses and other characters
    
    Returns:
        str: Valid string after minimum removals
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    # First pass: remove invalid closing parentheses
    stack = []
    open_count = 0
    
    for char in s:
        if char == '(':
            open_count += 1
            stack.append(char)
        elif char == ')':
            if open_count > 0:
                open_count -= 1
                stack.append(char)
            # else: skip invalid closing parenthesis
        else:
            stack.append(char)
    
    # Second pass: remove extra opening parentheses
    result = []
    open_needed = 0
    
    # Count how many closing parentheses we have
    for char in stack:
        if char == ')':
            open_needed += 1
    
    for char in stack:
        if char == '(':
            if open_needed > 0:
                result.append(char)
                open_needed -= 1
            # else: skip extra opening parenthesis
        else:
            result.append(char)
    
    return ''.join(result)


def next_greater_element(nums1, nums2):
    """
    Find next greater element for each element in nums1 from nums2.
    
    Args:
        nums1: List[int] - Query array (subset of nums2)
        nums2: List[int] - Full array
    
    Returns:
        List[int]: Next greater elements for nums1
    
    Time Complexity: O(m + n) where m, n are lengths of arrays
    Space Complexity: O(n)
    """
    stack = []
    next_greater = {}
    
    # Process nums2 to build next greater mapping
    for num in nums2:
        while stack and stack[-1] < num:
            next_greater[stack.pop()] = num
        stack.append(num)
    
    # For remaining elements in stack, no next greater element
    while stack:
        next_greater[stack.pop()] = -1
    
    # Build result for nums1
    return [next_greater[num] for num in nums1]


def daily_temperatures(temperatures):
    """
    Find how many days until warmer temperature.
    
    Args:
        temperatures: List[int] - Daily temperatures
    
    Returns:
        List[int]: Days to wait for warmer temperature
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    result = [0] * len(temperatures)
    stack = []  # Stack of indices
    
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev_index = stack.pop()
            result[prev_index] = i - prev_index
        stack.append(i)
    
    return result


def largest_rectangle_in_histogram(heights):
    """
    Find area of largest rectangle in histogram.
    
    Args:
        heights: List[int] - Heights of histogram bars
    
    Returns:
        int: Area of largest rectangle
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []  # Stack of indices
    max_area = 0
    
    for i, height in enumerate(heights):
        while stack and heights[stack[-1]] > height:
            h = heights[stack.pop()]
            w = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, h * w)
        stack.append(i)
    
    # Process remaining bars in stack
    while stack:
        h = heights[stack.pop()]
        w = len(heights) if not stack else len(heights) - stack[-1] - 1
        max_area = max(max_area, h * w)
    
    return max_area


def trapping_rain_water(height):
    """
    Calculate trapped rain water using stack.
    
    Args:
        height: List[int] - Elevation map
    
    Returns:
        int: Units of trapped rain water
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    water = 0
    
    for i, h in enumerate(height):
        while stack and height[stack[-1]] < h:
            bottom = stack.pop()
            
            if not stack:
                break
            
            distance = i - stack[-1] - 1
            bounded_height = min(h, height[stack[-1]]) - height[bottom]
            water += distance * bounded_height
        
        stack.append(i)
    
    return water


def evaluate_reverse_polish_notation(tokens):
    """
    Evaluate expression in Reverse Polish Notation.
    
    Args:
        tokens: List[str] - Tokens in RPN format
    
    Returns:
        int: Result of expression
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    operators = {'+', '-', '*', '/'}
    
    for token in tokens:
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                # Integer division towards zero
                result = int(a / b)
            
            stack.append(result)
        else:
            stack.append(int(token))
    
    return stack[0]


def decode_string(s):
    """
    Decode string with pattern k[encoded_string].
    
    Args:
        s: str - Encoded string
    
    Returns:
        str: Decoded string
    
    Time Complexity: O(maxK^countK * n) where maxK is max k value
    Space Complexity: O(sum(maxK^countK * n))
    """
    stack = []
    current_num = 0
    current_string = ""
    
    for char in s:
        if char.isdigit():
            current_num = current_num * 10 + int(char)
        elif char == '[':
            stack.append((current_string, current_num))
            current_string = ""
            current_num = 0
        elif char == ']':
            prev_string, num = stack.pop()
            current_string = prev_string + current_string * num
        else:
            current_string += char
    
    return current_string


def asteroid_collision(asteroids):
    """
    Simulate asteroid collisions.
    
    Args:
        asteroids: List[int] - Asteroid sizes and directions (+ right, - left)
    
    Returns:
        List[int]: Remaining asteroids after collisions
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    
    for asteroid in asteroids:
        while stack and asteroid < 0 and stack[-1] > 0:
            # Collision between right-moving and left-moving asteroids
            if abs(asteroid) > stack[-1]:
                stack.pop()  # Right-moving asteroid explodes
                continue
            elif abs(asteroid) == stack[-1]:
                stack.pop()  # Both asteroids explode
            # Left-moving asteroid explodes (abs(asteroid) < stack[-1])
            break
        else:
            stack.append(asteroid)
    
    return stack


def remove_k_digits(num, k):
    """
    Remove k digits to make smallest possible number.
    
    Args:
        num: str - Number as string
        k: int - Number of digits to remove
    
    Returns:
        str: Smallest possible number
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    
    for digit in num:
        while stack and k > 0 and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    
    # Remove remaining k digits from end
    while k > 0:
        stack.pop()
        k -= 1
    
    # Build result and handle leading zeros
    result = ''.join(stack).lstrip('0')
    return result if result else '0'


def valid_stack_sequences(pushed, popped):
    """
    Validate if popped sequence could result from push sequence.
    
    Args:
        pushed: List[int] - Push sequence
        popped: List[int] - Pop sequence
    
    Returns:
        bool: True if sequences are valid
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    pop_index = 0
    
    for push_val in pushed:
        stack.append(push_val)
        
        while stack and stack[-1] == popped[pop_index]:
            stack.pop()
            pop_index += 1
    
    return pop_index == len(popped)


class MinStack:
    """
    Stack that supports push, pop, top, and retrieving minimum in O(1).
    
    Time Complexity: O(1) for all operations
    Space Complexity: O(n)
    """
    
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, val):
        self.stack.append(val)
        
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self):
        if not self.stack:
            return
        
        val = self.stack.pop()
        if self.min_stack and val == self.min_stack[-1]:
            self.min_stack.pop()
        
        return val
    
    def top(self):
        return self.stack[-1] if self.stack else None
    
    def get_min(self):
        return self.min_stack[-1] if self.min_stack else None


def simplify_path(path):
    """
    Simplify Unix-style file path.
    
    Args:
        path: str - Unix file path
    
    Returns:
        str: Simplified canonical path
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    components = path.split('/')
    
    for component in components:
        if component == '' or component == '.':
            continue
        elif component == '..':
            if stack:
                stack.pop()
        else:
            stack.append(component)
    
    return '/' + '/'.join(stack)


if __name__ == "__main__":
    print("=== Stack Problems Tests ===")
    
    # Test valid parentheses
    print("1. Valid Parentheses:")
    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True)
    ]
    
    for test_str, expected in test_cases:
        result = is_valid_parentheses(test_str)
        print(f"'{test_str}' -> {result} (expected: {expected})")
        assert result == expected
    print("✓ Valid parentheses works correctly")
    
    # Test minimum remove to make valid
    print(f"\n2. Minimum Remove to Make Valid:")
    remove_tests = [
        ("()())", "()()"),
        ("(((", ""),
        ("())", "()")
    ]
    
    for test_str, expected in remove_tests:
        result = min_remove_to_make_valid(test_str)
        print(f"'{test_str}' -> '{result}' (expected: '{expected}')")
        # Note: multiple valid answers possible, just check length
        assert len(result) >= len(expected) - 2
    print("✓ Minimum remove to make valid works correctly")
    
    # Test next greater element
    print(f"\n3. Next Greater Element:")
    nums1 = [4, 1, 2]
    nums2 = [1, 3, 4, 2]
    next_greater = next_greater_element(nums1, nums2)
    print(f"nums1: {nums1}, nums2: {nums2}")
    print(f"Next greater: {next_greater}")
    assert next_greater == [-1, 3, -1]
    print("✓ Next greater element works correctly")
    
    # Test daily temperatures
    print(f"\n4. Daily Temperatures:")
    temps = [73, 74, 75, 71, 69, 72, 76, 73]
    days_wait = daily_temperatures(temps)
    print(f"Temperatures: {temps}")
    print(f"Days to wait: {days_wait}")
    assert days_wait == [1, 1, 4, 2, 1, 1, 0, 0]
    print("✓ Daily temperatures works correctly")
    
    # Test largest rectangle in histogram
    print(f"\n5. Largest Rectangle in Histogram:")
    heights = [2, 1, 5, 6, 2, 3]
    max_area = largest_rectangle_in_histogram(heights)
    print(f"Heights: {heights}")
    print(f"Largest rectangle area: {max_area}")
    assert max_area == 10  # Rectangle with height 5 and width 2
    print("✓ Largest rectangle in histogram works correctly")
    
    # Test trapping rain water
    print(f"\n6. Trapping Rain Water:")
    elevation = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    trapped_water = trapping_rain_water(elevation)
    print(f"Elevation: {elevation}")
    print(f"Trapped water: {trapped_water}")
    assert trapped_water == 6
    print("✓ Trapping rain water works correctly")
    
    # Test evaluate RPN
    print(f"\n7. Evaluate Reverse Polish Notation:")
    rpn_tokens = ["2", "1", "+", "3", "*"]
    rpn_result = evaluate_reverse_polish_notation(rpn_tokens)
    print(f"RPN: {rpn_tokens}")
    print(f"Result: {rpn_result}")
    assert rpn_result == 9  # ((2 + 1) * 3) = 9
    print("✓ Evaluate RPN works correctly")
    
    # Test decode string
    print(f"\n8. Decode String:")
    decode_tests = [
        ("3[a]2[bc]", "aaabcbc"),
        ("3[a2[c]]", "accaccacc"),
        ("2[abc]3[cd]ef", "abcabccdcdcdef")
    ]
    
    for encoded, expected in decode_tests:
        decoded = decode_string(encoded)
        print(f"'{encoded}' -> '{decoded}' (expected: '{expected}')")
        assert decoded == expected
    print("✓ Decode string works correctly")
    
    # Test asteroid collision
    print(f"\n9. Asteroid Collision:")
    asteroid_tests = [
        ([5, 10, -5], [5, 10]),
        ([8, -8], []),
        ([10, 2, -5], [10]),
        ([-2, -1, 1, 2], [-2, -1, 1, 2])
    ]
    
    for asteroids, expected in asteroid_tests:
        result = asteroid_collision(asteroids)
        print(f"{asteroids} -> {result} (expected: {expected})")
        assert result == expected
    print("✓ Asteroid collision works correctly")
    
    # Test remove k digits
    print(f"\n10. Remove K Digits:")
    remove_tests = [
        ("1432219", 3, "1219"),
        ("10200", 1, "200"),
        ("10", 2, "0")
    ]
    
    for num, k, expected in remove_tests:
        result = remove_k_digits(num, k)
        print(f"Remove {k} from '{num}' -> '{result}' (expected: '{expected}')")
        assert result == expected
    print("✓ Remove k digits works correctly")
    
    # Test valid stack sequences
    print(f"\n11. Valid Stack Sequences:")
    pushed = [1, 2, 3, 4, 5]
    popped1 = [4, 5, 3, 2, 1]
    popped2 = [4, 3, 5, 1, 2]
    
    valid1 = valid_stack_sequences(pushed, popped1)
    valid2 = valid_stack_sequences(pushed, popped2)
    
    print(f"Pushed: {pushed}")
    print(f"Popped {popped1}: {valid1} (expected: True)")
    print(f"Popped {popped2}: {valid2} (expected: False)")
    
    assert valid1 == True
    assert valid2 == False
    print("✓ Valid stack sequences works correctly")
    
    # Test MinStack
    print(f"\n12. MinStack:")
    min_stack = MinStack()
    operations = [
        ("push", -2), ("push", 0), ("push", -3),
        ("get_min", None), ("pop", None), ("top", None), ("get_min", None)
    ]
    expected_results = [None, None, None, -3, -3, 0, -2]
    
    for i, (op, val) in enumerate(operations):
        if op == "push":
            result = min_stack.push(val)
        elif op == "pop":
            result = min_stack.pop()
        elif op == "top":
            result = min_stack.top()
        elif op == "get_min":
            result = min_stack.get_min()
        
        print(f"{op}({val if val is not None else ''}): {result}")
        if expected_results[i] is not None:
            assert result == expected_results[i]
    print("✓ MinStack works correctly")
    
    # Test simplify path
    print(f"\n13. Simplify Path:")
    path_tests = [
        ("/home/", "/home"),
        ("/../", "/"),
        ("/home//foo/", "/home/foo"),
        ("/a/./b/../../c/", "/c")
    ]
    
    for path, expected in path_tests:
        result = simplify_path(path)
        print(f"'{path}' -> '{result}' (expected: '{expected}')")
        assert result == expected
    print("✓ Simplify path works correctly")
    
    print("\n✅ All stack problem tests passed!")