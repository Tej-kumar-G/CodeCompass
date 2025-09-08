# Linked List Patterns

## Recognition Triggers
- Problems involving sequential data with dynamic insertions/deletions
- Need to detect cycles, find middle element, or reverse sections
- Memory-efficient operations on ordered data
- Two-pointer techniques on linear data structures
- Problems asking for in-place modifications
- Need to merge, partition, or rearrange linked structures

## Core Concept
- Linear data structure with nodes containing data and pointers to next nodes
- Key insight: Use pointer manipulation for efficient operations, often with two-pointer techniques
- Common patterns: slow/fast pointers, dummy nodes, pointer reversal

## Time & Space Complexity
- **Time**: O(n) for traversal, O(1) for insertion/deletion if position known
- **Space**: O(1) for most operations (in-place modifications)

## Implementation Template
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_linked_list(head):
    """Reverse entire linked list"""
    prev = None
    current = head
    
    while current:
        next_temp = current.next  # Store next node
        current.next = prev       # Reverse the link
        prev = current           # Move prev forward
        current = next_temp      # Move current forward
    
    return prev  # New head

def reverse_between(head, left, right):
    """Reverse nodes from position left to right"""
    if not head or left == right:
        return head
    
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    
    # Move to position before left
    for _ in range(left - 1):
        prev = prev.next
    
    # Start reversing from left position
    current = prev.next
    for _ in range(right - left):
        next_temp = current.next
        current.next = next_temp.next
        next_temp.next = prev.next
        prev.next = next_temp
    
    return dummy.next

def has_cycle(head):
    """Detect cycle using Floyd's Algorithm (slow/fast pointers)"""
    if not head or not head.next:
        return False
    
    slow = head
    fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False

def find_cycle_start(head):
    """Find the start of cycle in linked list"""
    if not head or not head.next:
        return None
    
    # Phase 1: Detect cycle
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        return None  # No cycle
    
    # Phase 2: Find start of cycle
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    
    return slow

def find_middle(head):
    """Find middle node using slow/fast pointers"""
    if not head:
        return None
    
    slow = fast = head
    
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow

def remove_nth_from_end(head, n):
    """Remove nth node from end using two pointers"""
    dummy = ListNode(0)
    dummy.next = head
    
    first = second = dummy
    
    # Move first pointer n+1 steps ahead
    for _ in range(n + 1):
        first = first.next
    
    # Move both pointers until first reaches end
    while first:
        first = first.next
        second = second.next
    
    # Remove the node
    second.next = second.next.next
    
    return dummy.next

def merge_two_sorted_lists(list1, list2):
    """Merge two sorted linked lists"""
    dummy = ListNode(0)
    current = dummy
    
    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next
    
    # Attach remaining nodes
    current.next = list1 if list1 else list2
    
    return dummy.next

def merge_k_sorted_lists(lists):
    """Merge k sorted linked lists using divide and conquer"""
    if not lists:
        return None
    
    while len(lists) > 1:
        merged_lists = []
        
        # Merge pairs of lists
        for i in range(0, len(lists), 2):
            list1 = lists[i]
            list2 = lists[i + 1] if i + 1 < len(lists) else None
            merged_lists.append(merge_two_sorted_lists(list1, list2))
        
        lists = merged_lists
    
    return lists[0]

def partition_list(head, x):
    """Partition list around value x"""
    before_head = ListNode(0)
    after_head = ListNode(0)
    
    before = before_head
    after = after_head
    
    while head:
        if head.val < x:
            before.next = head
            before = before.next
        else:
            after.next = head
            after = after.next
        head = head.next
    
    # Connect the two lists
    after.next = None
    before.next = after_head.next
    
    return before_head.next

def remove_duplicates_sorted(head):
    """Remove duplicates from sorted linked list"""
    current = head
    
    while current and current.next:
        if current.val == current.next.val:
            current.next = current.next.next
        else:
            current = current.next
    
    return head

def remove_duplicates_unsorted(head):
    """Remove duplicates from unsorted linked list"""
    if not head:
        return head
    
    seen = set()
    prev = None
    current = head
    
    while current:
        if current.val in seen:
            prev.next = current.next
        else:
            seen.add(current.val)
            prev = current
        current = current.next
    
    return head

def add_two_numbers(l1, l2):
    """Add two numbers represented as linked lists"""
    dummy = ListNode(0)
    current = dummy
    carry = 0
    
    while l1 or l2 or carry:
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0
        
        total = val1 + val2 + carry
        carry = total // 10
        digit = total % 10
        
        current.next = ListNode(digit)
        current = current.next
        
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    
    return dummy.next

def reorder_list(head):
    """Reorder list: L0→L1→...→Ln-1→Ln becomes L0→Ln→L1→Ln-1→..."""
    if not head or not head.next:
        return
    
    # Find middle of list
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    # Split list into two halves
    second_half = slow.next
    slow.next = None
    
    # Reverse second half
    second_half = reverse_linked_list(second_half)
    
    # Merge two halves alternately
    first = head
    second = second_half
    
    while second:
        temp1 = first.next
        temp2 = second.next
        
        first.next = second
        second.next = temp1
        
        first = temp1
        second = temp2

def is_palindrome(head):
    """Check if linked list is palindrome"""
    if not head or not head.next:
        return True
    
    # Find middle
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    # Reverse second half
    second_half = reverse_linked_list(slow)
    
    # Compare two halves
    first_half = head
    while second_half:
        if first_half.val != second_half.val:
            return False
        first_half = first_half.next
        second_half = second_half.next
    
    return True

def copy_random_list(head):
    """Deep copy linked list with random pointers"""
    if not head:
        return None
    
    # Create mapping of original to copy nodes
    old_to_new = {}
    
    # First pass: create all nodes
    current = head
    while current:
        old_to_new[current] = ListNode(current.val)
        current = current.next
    
    # Second pass: set next and random pointers
    current = head
    while current:
        if current.next:
            old_to_new[current].next = old_to_new[current.next]
        if current.random:
            old_to_new[current].random = old_to_new[current.random]
        current = current.next
    
    return old_to_new[head]
```

## Common Variations
1. **Two Pointers**: Slow/fast pointers for cycle detection, finding middle
2. **Reversal**: Reverse entire list or sections of list
3. **Merging**: Merge sorted lists, k-way merge
4. **Cycle Detection**: Floyd's algorithm, finding cycle start
5. **Partitioning**: Split list based on conditions
6. **Duplicate Removal**: From sorted or unsorted lists
7. **Mathematical Operations**: Add numbers, check palindromes

## Example Problems
- **LeetCode 206**: Reverse Linked List
- **LeetCode 141**: Linked List Cycle
- **LeetCode 21**: Merge Two Sorted Lists
- **LeetCode 19**: Remove Nth Node From End of List
- **LeetCode 143**: Reorder List
- **LeetCode 234**: Palindrome Linked List
- **LeetCode 2**: Add Two Numbers
- **LeetCode 138**: Copy List with Random Pointer
- **LeetCode 23**: Merge k Sorted Lists
- **LeetCode 86**: Partition List