class ListNode:
    """Definition for singly-linked list node."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __repr__(self):
        return f"ListNode({self.val})"


def create_linked_list(values):
    """
    Create a linked list from a list of values.
    
    Args:
        values: List[int] - List of values to create nodes from
    
    Returns:
        ListNode: Head of the created linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1) - not counting the nodes created
    """
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def linked_list_to_array(head):
    """
    Convert linked list to array for easier testing.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        List[int]: Array representation of linked list
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    result = []
    current = head
    
    while current:
        result.append(current.val)
        current = current.next
    
    return result


def reverse_linked_list(head):
    """
    Reverse a singly linked list.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        ListNode: Head of reversed linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    prev = None
    current = head
    
    while current:
        next_temp = current.next
        current.next = prev
        prev = current
        current = next_temp
    
    return prev


def reverse_linked_list_recursive(head):
    """
    Reverse a singly linked list recursively.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        ListNode: Head of reversed linked list
    
    Time Complexity: O(n)
    Space Complexity: O(n) for recursion stack
    """
    if not head or not head.next:
        return head
    
    # Recursively reverse the rest of the list
    new_head = reverse_linked_list_recursive(head.next)
    
    # Reverse current connection
    head.next.next = head
    head.next = None
    
    return new_head


def find_middle_node(head):
    """
    Find the middle node of linked list using slow/fast pointers.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        ListNode: Middle node (for even length, returns second middle)
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head:
        return None
    
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    return slow


def has_cycle(head):
    """
    Detect if linked list has a cycle using Floyd's algorithm.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        bool: True if cycle exists
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return False
    
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False


def find_cycle_start(head):
    """
    Find the start node of cycle in linked list.
    
    Args:
        head: ListNode - Head of linked list with cycle
    
    Returns:
        ListNode: Start node of cycle, None if no cycle
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return None
    
    slow = fast = head
    
    # Find meeting point
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            break
    else:
        return None  # No cycle
    
    # Find cycle start
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    
    return slow


def get_linked_list_length(head):
    """
    Get length of linked list.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        int: Length of linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    length = 0
    current = head
    
    while current:
        length += 1
        current = current.next
    
    return length


def find_nth_from_end(head, n):
    """
    Find nth node from end of linked list.
    
    Args:
        head: ListNode - Head of linked list
        n: int - Position from end (1-indexed)
    
    Returns:
        ListNode: nth node from end, None if n > length
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head:
        return None
    
    first = second = head
    
    # Move first pointer n steps ahead
    for _ in range(n):
        if not first:
            return None
        first = first.next
    
    # Move both pointers until first reaches end
    while first:
        first = first.next
        second = second.next
    
    return second


def delete_nth_from_end(head, n):
    """
    Delete nth node from end of linked list.
    
    Args:
        head: ListNode - Head of linked list
        n: int - Position from end to delete (1-indexed)
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    # Create dummy node to handle edge cases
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
    
    # Delete the nth node from end
    second.next = second.next.next
    
    return dummy.next


def remove_duplicates_sorted(head):
    """
    Remove duplicates from sorted linked list.
    
    Args:
        head: ListNode - Head of sorted linked list
    
    Returns:
        ListNode: Head of list with duplicates removed
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head:
        return head
    
    current = head
    
    while current and current.next:
        if current.val == current.next.val:
            current.next = current.next.next
        else:
            current = current.next
    
    return head


def remove_duplicates_unsorted(head):
    """
    Remove duplicates from unsorted linked list.
    
    Args:
        head: ListNode - Head of unsorted linked list
    
    Returns:
        ListNode: Head of list with duplicates removed
    
    Time Complexity: O(n)
    Space Complexity: O(n) for hash set
    """
    if not head:
        return head
    
    seen = set()
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    current = head
    
    while current:
        if current.val in seen:
            prev.next = current.next
        else:
            seen.add(current.val)
            prev = current
        current = current.next
    
    return dummy.next


def insert_at_position(head, val, pos):
    """
    Insert a new node with given value at specified position.
    
    Args:
        head: ListNode - Head of linked list
        val: int - Value to insert
        pos: int - Position to insert at (0-indexed)
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    new_node = ListNode(val)
    
    # Insert at beginning
    if pos == 0:
        new_node.next = head
        return new_node
    
    # Find position to insert
    current = head
    for i in range(pos - 1):
        if not current:
            return head  # Position out of bounds
        current = current.next
    
    if not current:
        return head  # Position out of bounds
    
    new_node.next = current.next
    current.next = new_node
    
    return head


def delete_node_with_value(head, val):
    """
    Delete first node with given value.
    
    Args:
        head: ListNode - Head of linked list
        val: int - Value to delete
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head:
        return head
    
    # Delete head node
    if head.val == val:
        return head.next
    
    current = head
    while current.next:
        if current.next.val == val:
            current.next = current.next.next
            return head
        current = current.next
    
    return head


def is_palindrome_linked_list(head):
    """
    Check if linked list is palindrome.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        bool: True if linked list is palindrome
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return True
    
    # Find middle node
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    # Reverse second half
    second_half = reverse_linked_list(slow.next)
    slow.next = None
    
    # Compare first half with reversed second half
    first_half = head
    while second_half:
        if first_half.val != second_half.val:
            return False
        first_half = first_half.next
        second_half = second_half.next
    
    return True


if __name__ == "__main__":
    print("=== Basic Linked List Operations Tests ===")
    
    # Test linked list creation and conversion
    print("1. Create Linked List:")
    values = [1, 2, 3, 4, 5]
    head = create_linked_list(values)
    array_result = linked_list_to_array(head)
    print(f"Created list from {values}: {array_result}")
    assert array_result == values
    print("✓ Linked list creation works correctly")
    
    # Test reverse
    print(f"\n2. Reverse Linked List:")
    head = create_linked_list([1, 2, 3, 4, 5])
    reversed_head = reverse_linked_list(head)
    reversed_array = linked_list_to_array(reversed_head)
    print(f"Reversed [1,2,3,4,5]: {reversed_array}")
    assert reversed_array == [5, 4, 3, 2, 1]
    
    # Test recursive reverse
    head2 = create_linked_list([1, 2, 3])
    recursive_reversed = reverse_linked_list_recursive(head2)
    recursive_array = linked_list_to_array(recursive_reversed)
    print(f"Recursive reverse [1,2,3]: {recursive_array}")
    assert recursive_array == [3, 2, 1]
    print("✓ Reverse operations work correctly")
    
    # Test find middle
    print(f"\n3. Find Middle Node:")
    head = create_linked_list([1, 2, 3, 4, 5])
    middle = find_middle_node(head)
    print(f"Middle of [1,2,3,4,5]: {middle.val}")
    assert middle.val == 3
    
    head_even = create_linked_list([1, 2, 3, 4])
    middle_even = find_middle_node(head_even)
    print(f"Middle of [1,2,3,4]: {middle_even.val}")
    assert middle_even.val == 3  # Second middle for even length
    print("✓ Find middle works correctly")
    
    # Test cycle detection (create cycle manually)
    print(f"\n4. Cycle Detection:")
    head = create_linked_list([1, 2, 3, 4])
    # Create cycle: 4 -> 2
    tail = head
    while tail.next:
        tail = tail.next
    cycle_start = head.next  # Node 2
    tail.next = cycle_start
    
    has_cycle_result = has_cycle(head)
    cycle_start_result = find_cycle_start(head)
    print(f"Has cycle: {has_cycle_result}")
    print(f"Cycle starts at node with value: {cycle_start_result.val}")
    
    assert has_cycle_result == True
    assert cycle_start_result.val == 2
    print("✓ Cycle detection works correctly")
    
    # Test length
    print(f"\n5. Get Length:")
    head = create_linked_list([1, 2, 3, 4, 5])
    length = get_linked_list_length(head)
    print(f"Length of [1,2,3,4,5]: {length}")
    assert length == 5
    print("✓ Length calculation works correctly")
    
    # Test nth from end
    print(f"\n6. Find Nth From End:")
    head = create_linked_list([1, 2, 3, 4, 5])
    nth_node = find_nth_from_end(head, 2)
    print(f"2nd from end in [1,2,3,4,5]: {nth_node.val}")
    assert nth_node.val == 4
    
    # Test delete nth from end
    head_delete = create_linked_list([1, 2, 3, 4, 5])
    modified_head = delete_nth_from_end(head_delete, 2)
    modified_array = linked_list_to_array(modified_head)
    print(f"After deleting 2nd from end: {modified_array}")
    assert modified_array == [1, 2, 3, 5]
    print("✓ Nth from end operations work correctly")
    
    # Test remove duplicates
    print(f"\n7. Remove Duplicates:")
    # Sorted duplicates
    sorted_dup = create_linked_list([1, 1, 2, 3, 3])
    no_dup_sorted = remove_duplicates_sorted(sorted_dup)
    no_dup_sorted_array = linked_list_to_array(no_dup_sorted)
    print(f"Remove from sorted [1,1,2,3,3]: {no_dup_sorted_array}")
    assert no_dup_sorted_array == [1, 2, 3]
    
    # Unsorted duplicates
    unsorted_dup = create_linked_list([1, 3, 2, 3, 1])
    no_dup_unsorted = remove_duplicates_unsorted(unsorted_dup)
    no_dup_unsorted_array = linked_list_to_array(no_dup_unsorted)
    print(f"Remove from unsorted [1,3,2,3,1]: {no_dup_unsorted_array}")
    assert no_dup_unsorted_array == [1, 3, 2]
    print("✓ Remove duplicates works correctly")
    
    # Test insert at position
    print(f"\n8. Insert at Position:")
    head = create_linked_list([1, 2, 4, 5])
    inserted_head = insert_at_position(head, 3, 2)
    inserted_array = linked_list_to_array(inserted_head)
    print(f"Insert 3 at position 2 in [1,2,4,5]: {inserted_array}")
    assert inserted_array == [1, 2, 3, 4, 5]
    print("✓ Insert at position works correctly")
    
    # Test delete node with value
    print(f"\n9. Delete Node with Value:")
    head = create_linked_list([1, 2, 3, 4, 5])
    deleted_head = delete_node_with_value(head, 3)
    deleted_array = linked_list_to_array(deleted_head)
    print(f"Delete value 3 from [1,2,3,4,5]: {deleted_array}")
    assert deleted_array == [1, 2, 4, 5]
    print("✓ Delete node with value works correctly")
    
    # Test palindrome check
    print(f"\n10. Check Palindrome:")
    palindrome_head = create_linked_list([1, 2, 3, 2, 1])
    is_pal = is_palindrome_linked_list(palindrome_head)
    print(f"Is [1,2,3,2,1] palindrome: {is_pal}")
    assert is_pal == True
    
    not_palindrome_head = create_linked_list([1, 2, 3, 4, 5])
    is_not_pal = is_palindrome_linked_list(not_palindrome_head)
    print(f"Is [1,2,3,4,5] palindrome: {is_not_pal}")
    assert is_not_pal == False
    print("✓ Palindrome check works correctly")
    
    print("\n✅ All basic linked list operation tests passed!")