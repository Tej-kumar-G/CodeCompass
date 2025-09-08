class ListNode:
    """Definition for singly-linked list node."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def create_linked_list(values):
    """Helper function to create linked list from values."""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_array(head):
    """Helper function to convert linked list to array."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def merge_two_sorted_lists(l1, l2):
    """
    Merge two sorted linked lists.
    
    Args:
        l1: ListNode - Head of first sorted linked list
        l2: ListNode - Head of second sorted linked list
    
    Returns:
        ListNode: Head of merged sorted linked list
    
    Time Complexity: O(m + n)
    Space Complexity: O(1)
    """
    dummy = ListNode(0)
    current = dummy
    
    while l1 and l2:
        if l1.val <= l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next
    
    # Attach remaining nodes
    current.next = l1 or l2
    
    return dummy.next


def merge_k_sorted_lists(lists):
    """
    Merge k sorted linked lists using divide and conquer.
    
    Args:
        lists: List[ListNode] - Array of sorted linked list heads
    
    Returns:
        ListNode: Head of merged sorted linked list
    
    Time Complexity: O(n * log k) where n is total nodes, k is number of lists
    Space Complexity: O(log k) for recursion stack
    """
    if not lists:
        return None
    
    def merge_lists(lists, start, end):
        if start == end:
            return lists[start]
        
        mid = (start + end) // 2
        left = merge_lists(lists, start, mid)
        right = merge_lists(lists, mid + 1, end)
        
        return merge_two_sorted_lists(left, right)
    
    return merge_lists(lists, 0, len(lists) - 1)


def add_two_numbers(l1, l2):
    """
    Add two numbers represented as linked lists (digits in reverse order).
    
    Args:
        l1: ListNode - First number (reverse order)
        l2: ListNode - Second number (reverse order)
    
    Returns:
        ListNode: Sum as linked list (reverse order)
    
    Time Complexity: O(max(m, n))
    Space Complexity: O(max(m, n))
    """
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
    """
    Reorder list: L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → ...
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        None: Modifies list in-place
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return
    
    # Find middle
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    # Reverse second half
    second_half = slow.next
    slow.next = None
    
    prev = None
    while second_half:
        next_temp = second_half.next
        second_half.next = prev
        prev = second_half
        second_half = next_temp
    
    # Merge two halves
    first = head
    second = prev
    
    while second:
        next_first = first.next
        next_second = second.next
        
        first.next = second
        second.next = next_first
        
        first = next_first
        second = next_second


def rotate_list_right(head, k):
    """
    Rotate linked list to the right by k positions.
    
    Args:
        head: ListNode - Head of linked list
        k: int - Number of positions to rotate
    
    Returns:
        ListNode: Head of rotated linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next or k == 0:
        return head
    
    # Find length and connect tail to head (make circular)
    length = 1
    tail = head
    while tail.next:
        tail = tail.next
        length += 1
    
    tail.next = head
    
    # Find new tail (length - k % length - 1 steps from head)
    k = k % length
    steps = length - k
    new_tail = head
    
    for _ in range(steps - 1):
        new_tail = new_tail.next
    
    new_head = new_tail.next
    new_tail.next = None
    
    return new_head


def remove_nth_from_end_advanced(head, n):
    """
    Remove nth node from end using single pass.
    
    Args:
        head: ListNode - Head of linked list
        n: int - Position from end to remove (1-indexed)
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    dummy = ListNode(0)
    dummy.next = head
    first = second = dummy
    
    # Move first n+1 steps ahead
    for _ in range(n + 1):
        first = first.next
    
    # Move both until first reaches end
    while first:
        first = first.next
        second = second.next
    
    # Remove nth node from end
    second.next = second.next.next
    
    return dummy.next


def swap_pairs(head):
    """
    Swap every two adjacent nodes in linked list.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    
    while prev.next and prev.next.next:
        # Nodes to be swapped
        first = prev.next
        second = prev.next.next
        
        # Swapping
        prev.next = second
        first.next = second.next
        second.next = first
        
        # Move prev to end of swapped pair
        prev = first
    
    return dummy.next


def reverse_nodes_in_k_group(head, k):
    """
    Reverse nodes in k-group. If remaining nodes < k, leave as is.
    
    Args:
        head: ListNode - Head of linked list
        k: int - Group size
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    def reverse_group(start, end):
        """Reverse nodes from start to end (exclusive)."""
        prev = None
        current = start
        
        while current != end:
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp
        
        return prev
    
    def get_kth_node(head, k):
        """Get kth node from head."""
        current = head
        for _ in range(k - 1):
            if not current:
                return None
            current = current.next
        return current
    
    dummy = ListNode(0)
    dummy.next = head
    group_prev = dummy
    
    while True:
        kth_node = get_kth_node(group_prev, k)
        if not kth_node:
            break
        
        group_next = kth_node.next
        
        # Reverse group
        prev, current = kth_node.next, group_prev.next
        while current != group_next:
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp
        
        # Connect with previous and next groups
        temp = group_prev.next
        group_prev.next = kth_node
        group_prev = temp
    
    return dummy.next


def partition_list(head, x):
    """
    Partition linked list such that all nodes < x come before nodes >= x.
    
    Args:
        head: ListNode - Head of linked list
        x: int - Partition value
    
    Returns:
        ListNode: Head of partitioned linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    before_head = ListNode(0)
    after_head = ListNode(0)
    
    before = before_head
    after = after_head
    
    current = head
    while current:
        if current.val < x:
            before.next = current
            before = before.next
        else:
            after.next = current
            after = after.next
        current = current.next
    
    after.next = None
    before.next = after_head.next
    
    return before_head.next


def copy_random_list(head):
    """
    Copy linked list with random pointers.
    Note: This is a simplified version assuming nodes have random pointers.
    
    Args:
        head: ListNode - Head of linked list with random pointers
    
    Returns:
        ListNode: Head of copied linked list
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if not head:
        return None
    
    # First pass: create nodes and store mapping
    mapping = {}
    current = head
    
    while current:
        mapping[current] = ListNode(current.val)
        current = current.next
    
    # Second pass: connect next and random pointers
    current = head
    while current:
        if current.next:
            mapping[current].next = mapping[current.next]
        # Note: assuming random pointer exists in original node structure
        # if hasattr(current, 'random') and current.random:
        #     mapping[current].random = mapping[current.random]
        current = current.next
    
    return mapping[head]


def flatten_multilevel_list(head):
    """
    Flatten a multilevel doubly linked list.
    Note: Simplified implementation for singly linked list with child pointers.
    
    Args:
        head: ListNode - Head of multilevel linked list
    
    Returns:
        ListNode: Head of flattened linked list
    
    Time Complexity: O(n)
    Space Complexity: O(d) where d is maximum depth
    """
    if not head:
        return head
    
    stack = []
    current = head
    
    while current:
        if hasattr(current, 'child') and current.child:
            if current.next:
                stack.append(current.next)
            
            current.next = current.child
            current.child = None
        
        if not current.next and stack:
            current.next = stack.pop()
        
        current = current.next
    
    return head


def sort_linked_list(head):
    """
    Sort linked list using merge sort.
    
    Args:
        head: ListNode - Head of unsorted linked list
    
    Returns:
        ListNode: Head of sorted linked list
    
    Time Complexity: O(n log n)
    Space Complexity: O(log n) for recursion stack
    """
    if not head or not head.next:
        return head
    
    # Find middle and split
    slow = head
    fast = head
    prev = None
    
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    
    prev.next = None  # Split the list
    
    # Recursively sort both halves
    left = sort_linked_list(head)
    right = sort_linked_list(slow)
    
    # Merge sorted halves
    return merge_two_sorted_lists(left, right)


if __name__ == "__main__":
    print("=== Advanced Linked List Operations Tests ===")
    
    # Test merge two sorted lists
    print("1. Merge Two Sorted Lists:")
    l1 = create_linked_list([1, 2, 4])
    l2 = create_linked_list([1, 3, 4])
    merged = merge_two_sorted_lists(l1, l2)
    merged_array = linked_list_to_array(merged)
    print(f"Merge [1,2,4] and [1,3,4]: {merged_array}")
    assert merged_array == [1, 1, 2, 3, 4, 4]
    print("✓ Merge two sorted lists works correctly")
    
    # Test merge k sorted lists
    print(f"\n2. Merge K Sorted Lists:")
    lists = [
        create_linked_list([1, 4, 5]),
        create_linked_list([1, 3, 4]),
        create_linked_list([2, 6])
    ]
    merged_k = merge_k_sorted_lists(lists)
    merged_k_array = linked_list_to_array(merged_k)
    print(f"Merge [[1,4,5], [1,3,4], [2,6]]: {merged_k_array}")
    assert merged_k_array == [1, 1, 2, 3, 4, 4, 5, 6]
    print("✓ Merge k sorted lists works correctly")
    
    # Test add two numbers
    print(f"\n3. Add Two Numbers:")
    # 342 + 465 = 807 (represented as [2,4,3] + [5,6,4] = [7,0,8])
    num1 = create_linked_list([2, 4, 3])
    num2 = create_linked_list([5, 6, 4])
    sum_result = add_two_numbers(num1, num2)
    sum_array = linked_list_to_array(sum_result)
    print(f"Add [2,4,3] + [5,6,4]: {sum_array}")
    assert sum_array == [7, 0, 8]
    print("✓ Add two numbers works correctly")
    
    # Test reorder list
    print(f"\n4. Reorder List:")
    reorder_head = create_linked_list([1, 2, 3, 4, 5])
    reorder_list(reorder_head)
    reordered_array = linked_list_to_array(reorder_head)
    print(f"Reorder [1,2,3,4,5]: {reordered_array}")
    assert reordered_array == [1, 5, 2, 4, 3]
    print("✓ Reorder list works correctly")
    
    # Test rotate list
    print(f"\n5. Rotate List:")
    rotate_head = create_linked_list([1, 2, 3, 4, 5])
    rotated_head = rotate_list_right(rotate_head, 2)
    rotated_array = linked_list_to_array(rotated_head)
    print(f"Rotate [1,2,3,4,5] right by 2: {rotated_array}")
    assert rotated_array == [4, 5, 1, 2, 3]
    print("✓ Rotate list works correctly")
    
    # Test swap pairs
    print(f"\n6. Swap Adjacent Pairs:")
    swap_head = create_linked_list([1, 2, 3, 4])
    swapped_head = swap_pairs(swap_head)
    swapped_array = linked_list_to_array(swapped_head)
    print(f"Swap pairs [1,2,3,4]: {swapped_array}")
    assert swapped_array == [2, 1, 4, 3]
    print("✓ Swap pairs works correctly")
    
    # Test reverse nodes in k-group
    print(f"\n7. Reverse Nodes in K-Group:")
    reverse_k_head = create_linked_list([1, 2, 3, 4, 5])
    reversed_k_head = reverse_nodes_in_k_group(reverse_k_head, 2)
    reversed_k_array = linked_list_to_array(reversed_k_head)
    print(f"Reverse [1,2,3,4,5] in groups of 2: {reversed_k_array}")
    assert reversed_k_array == [2, 1, 4, 3, 5]
    
    # Test with k=3
    reverse_k3_head = create_linked_list([1, 2, 3, 4, 5, 6])
    reversed_k3_head = reverse_nodes_in_k_group(reverse_k3_head, 3)
    reversed_k3_array = linked_list_to_array(reversed_k3_head)
    print(f"Reverse [1,2,3,4,5,6] in groups of 3: {reversed_k3_array}")
    assert reversed_k3_array == [3, 2, 1, 6, 5, 4]
    print("✓ Reverse nodes in k-group works correctly")
    
    # Test partition list
    print(f"\n8. Partition List:")
    partition_head = create_linked_list([1, 4, 3, 2, 5, 2])
    partitioned_head = partition_list(partition_head, 3)
    partitioned_array = linked_list_to_array(partitioned_head)
    print(f"Partition [1,4,3,2,5,2] around 3: {partitioned_array}")
    # Should have all values < 3 before all values >= 3
    less_than_3 = [x for x in partitioned_array if x < 3]
    greater_equal_3 = [x for x in partitioned_array if x >= 3]
    assert partitioned_array == less_than_3 + greater_equal_3
    print("✓ Partition list works correctly")
    
    # Test sort linked list
    print(f"\n9. Sort Linked List:")
    unsorted_head = create_linked_list([4, 2, 1, 3])
    sorted_head = sort_linked_list(unsorted_head)
    sorted_array = linked_list_to_array(sorted_head)
    print(f"Sort [4,2,1,3]: {sorted_array}")
    assert sorted_array == [1, 2, 3, 4]
    
    # Test with larger array
    large_unsorted = create_linked_list([3, 1, 4, 1, 5, 9, 2, 6])
    large_sorted = sort_linked_list(large_unsorted)
    large_sorted_array = linked_list_to_array(large_sorted)
    print(f"Sort [3,1,4,1,5,9,2,6]: {large_sorted_array}")
    assert large_sorted_array == [1, 1, 2, 3, 4, 5, 6, 9]
    print("✓ Sort linked list works correctly")
    
    print("\n✅ All advanced linked list operation tests passed!")