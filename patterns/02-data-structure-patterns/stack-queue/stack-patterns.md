# Stack Patterns

## Recognition Triggers
- Matching/balancing problems (parentheses, brackets, tags)
- Parsing expressions (infix, postfix, prefix)
- Undo/redo operations or maintaining history
- Nearest greater/smaller element problems
- Function call management or recursive problems
- Problems involving "most recent" or LIFO (Last In, First Out) behavior
- Need to reverse or process elements in reverse order

## Core Concept
- LIFO data structure - last element added is first to be removed
- Key insight: Stack maintains the order of elements and allows access to the most recent element
- Perfect for problems requiring temporary storage with specific ordering

## Time & Space Complexity
- **Time**: O(1) for push, pop, top operations
- **Space**: O(n) for storing elements

## Implementation Template
```python
def is_valid_parentheses(s):
    """Check if parentheses are balanced"""
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:  # Closing bracket
            if not stack or stack.pop() != mapping[char]:
                return False
        else:  # Opening bracket
            stack.append(char)
    
    return len(stack) == 0

def evaluate_postfix(tokens):
    """Evaluate postfix expression"""
    stack = []
    operators = {'+', '-', '*', '/'}
    
    for token in tokens:
        if token in operators:
            # Pop two operands (order matters for - and /)
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                result = int(a / b)  # Truncate towards zero
            
            stack.append(result)
        else:
            stack.append(int(token))
    
    return stack[0]

def next_greater_element(nums):
    """Find next greater element for each element"""
    stack = []  # Store indices
    result = [-1] * len(nums)
    
    for i in range(len(nums)):
        # Pop elements that have found their next greater element
        while stack and nums[i] > nums[stack[-1]]:
            index = stack.pop()
            result[index] = nums[i]
        
        stack.append(i)
    
    return result

def largest_rectangle_in_histogram(heights):
    """Find largest rectangle area in histogram"""
    stack = []  # Store indices
    max_area = 0
    
    for i in range(len(heights)):
        # Pop bars that are taller than current bar
        while stack and heights[i] < heights[stack[-1]]:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        
        stack.append(i)
    
    # Process remaining bars
    while stack:
        height = heights[stack.pop()]
        width = len(heights) if not stack else len(heights) - stack[-1] - 1
        max_area = max(max_area, height * width)
    
    return max_area

def daily_temperatures(temperatures):
    """Find how many days until warmer temperature"""
    stack = []  # Store indices
    result = [0] * len(temperatures)
    
    for i in range(len(temperatures)):
        # Pop days that have found a warmer day
        while stack and temperatures[i] > temperatures[stack[-1]]:
            index = stack.pop()
            result[index] = i - index
        
        stack.append(i)
    
    return result

def decode_string(s):
    """Decode string with pattern k[encoded_string]"""
    stack = []
    current_num = 0
    current_string = ""
    
    for char in s:
        if char.isdigit():
            current_num = current_num * 10 + int(char)
        elif char == '[':
            # Push current state to stack
            stack.append((current_string, current_num))
            current_string = ""
            current_num = 0
        elif char == ']':
            # Pop and decode
            prev_string, num = stack.pop()
            current_string = prev_string + current_string * num
        else:
            current_string += char
    
    return current_string
```

## Common Variations
1. **Matching/Balancing**: Parentheses, brackets, HTML tags
2. **Expression Evaluation**: Postfix, infix to postfix conversion
3. **Monotonic Stack**: Next greater/smaller element problems
4. **Histogram Problems**: Largest rectangle, trapping rain water
5. **String Processing**: Decode strings, remove duplicates
6. **Undo Operations**: Browser history, text editor operations

## Example Problems
- **LeetCode 20**: Valid Parentheses
- **LeetCode 150**: Evaluate Reverse Polish Notation
- **LeetCode 496**: Next Greater Element I
- **LeetCode 84**: Largest Rectangle in Histogram
- **LeetCode 739**: Daily Temperatures
- **LeetCode 394**: Decode String
- **LeetCode 42**: Trapping Rain Water
- **LeetCode 155**: Min Stack
- **LeetCode 232**: Implement Queue using Stacks
- **LeetCode 71**: Simplify Path