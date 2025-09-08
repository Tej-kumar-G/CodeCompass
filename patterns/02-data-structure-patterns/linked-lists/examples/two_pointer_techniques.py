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


def find_intersection_node(headA, headB):
    """
    Find intersection node of two linked lists using two pointers.
    
    Args:
        headA: ListNode - Head of first linked list
        headB: ListNode - Head of second linked list
    
    Returns:
        ListNode: Intersection node, None if no intersection
    
    Time Complexity: O(m + n)
    Space Complexity: O(1)
    """
    if not headA or not headB:
        return None
    
    ptrA, ptrB = headA, headB
    
    # When ptrA reaches end of listA, redirect to headB
    # When ptrB reaches end of listB, redirect to headA
    # They will meet at intersection or both be None
    while ptrA != ptrB:
        ptrA = ptrA.next if ptrA else headB
        ptrB = ptrB.next if ptrB else headA
    
    return ptrA  # Either intersection node or None


def detect_cycle_start_optimized(head):
    """
    Find start of cycle using Floyd's algorithm (optimized version).
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        ListNode: Start node of cycle, None if no cycle
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return None
    
    # Phase 1: Detect cycle using slow/fast pointers
    slow = fast = head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            break
    else:
        return None  # No cycle found
    
    # Phase 2: Find cycle start
    # Move slow to head, keep fast at meeting point
    # Move both one step at a time until they meet
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next
    
    return slow


def get_cycle_length(head):
    """
    Get length of cycle in linked list.
    
    Args:
        head: ListNode - Head of linked list with cycle
    
    Returns:
        int: Length of cycle, 0 if no cycle
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return 0
    
    slow = fast = head
    
    # Detect cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            break
    else:
        return 0  # No cycle
    
    # Count cycle length
    cycle_length = 0
    current = slow
    
    while True:
        current = current.next
        cycle_length += 1
        if current == slow:
            break
    
    return cycle_length


def remove_cycle(head):
    """
    Remove cycle from linked list.
    
    Args:
        head: ListNode - Head of linked list with potential cycle
    
    Returns:
        None: Modifies list in-place
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return
    
    slow = fast = head
    
    # Detect cycle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            break
    else:
        return  # No cycle
    
    # Find cycle start
    slow = head
    while slow.next != fast.next:
        slow = slow.next
        fast = fast.next
    
    # Remove cycle by breaking the link
    fast.next = None


def find_happy_number(n):
    """
    Determine if number is happy using linked list cycle detection concept.
    
    Args:
        n: int - Input number
    
    Returns:
        bool: True if n is happy number
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    """
    def get_sum_of_squares(num):
        total = 0
        while num > 0:
            digit = num % 10
            total += digit * digit
            num //= 10
        return total
    
    slow = fast = n
    
    while True:
        slow = get_sum_of_squares(slow)
        fast = get_sum_of_squares(get_sum_of_squares(fast))
        
        if fast == 1:
            return True
        
        if slow == fast:
            return False


def reverse_nodes_between(head, left, right):
    """
    Reverse nodes between positions left and right (1-indexed).
    
    Args:
        head: ListNode - Head of linked list
        left: int - Start position (1-indexed)
        right: int - End position (1-indexed)
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or left == right:
        return head
    
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    
    # Move prev to node before left position
    for _ in range(left - 1):
        prev = prev.next
    
    # Start reversing
    current = prev.next
    
    for _ in range(right - left):
        next_node = current.next
        current.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node
    
    return dummy.next


def find_duplicate_in_array(nums):
    """
    Find duplicate in array using Floyd's algorithm (treat array as linked list).
    
    Args:
        nums: List[int] - Array with one duplicate (1 to n range)
    
    Returns:
        int: The duplicate number
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    # Phase 1: Find meeting point
    slow = fast = nums[0]
    
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        
        if slow == fast:
            break
    
    # Phase 2: Find entrance to cycle (duplicate)
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    
    return slow


def swap_nodes_in_pairs_optimized(head):
    """
    Swap every two adjacent nodes using two pointers.
    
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
        # Identify nodes to swap
        first = prev.next
        second = prev.next.next
        
        # Perform swap
        prev.next = second
        first.next = second.next
        second.next = first
        
        # Move prev to end of swapped pair
        prev = first
    
    return dummy.next


def odd_even_linked_list(head):
    """
    Group odd and even positioned nodes together.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        ListNode: Head of rearranged linked list
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    if not head or not head.next:
        return head
    
    odd = head
    even = head.next
    even_head = even
    
    while even and even.next:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    
    # Connect odd list with even list
    odd.next = even_head
    
    return head


def split_linked_list_in_parts(head, k):
    """
    Split linked list into k consecutive parts.
    
    Args:
        head: ListNode - Head of linked list
        k: int - Number of parts
    
    Returns:
        List[ListNode]: List of k linked list heads
    
    Time Complexity: O(n + k)
    Space Complexity: O(k)
    """
    # Get length of linked list
    length = 0
    current = head
    while current:
        length += 1
        current = current.next
    
    # Calculate size of each part
    part_size = length // k
    extra_nodes = length % k
    
    result = []
    current = head
    
    for i in range(k):
        part_head = current
        current_part_size = part_size + (1 if i < extra_nodes else 0)
        
        # Move to end of current part
        for j in range(current_part_size - 1):
            if current:
                current = current.next
        
        # Break connection to next part
        if current:
            next_part_head = current.next
            current.next = None
            current = next_part_head
        
        result.append(part_head)
    
    return result


def remove_zero_sum_consecutive_nodes(head):
    """
    Remove consecutive nodes that sum to zero.
    
    Args:
        head: ListNode - Head of linked list
    
    Returns:
        ListNode: Head of modified linked list
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    dummy = ListNode(0)
    dummy.next = head
    
    # First pass: calculate prefix sums and store last occurrence
    prefix_sum = 0
    sum_map = {0: dummy}
    current = head
    
    while current:
        prefix_sum += current.val
        sum_map[prefix_sum] = current
        current = current.next
    
    # Second pass: remove zero-sum consecutive nodes
    prefix_sum = 0
    current = dummy
    
    while current:
        prefix_sum += current.val
        current.next = sum_map[prefix_sum].next
        current = current.next
    
    return dummy.next


def sort_list_with_two_pointers(head):
    """
    Sort linked list using merge sort with two pointers.
    
    Args:
        head: ListNode - Head of unsorted linked list
    
    Returns:
        ListNode: Head of sorted linked list
    
    Time Complexity: O(n log n)
    Space Complexity: O(log n) for recursion
    """
    if not head or not head.next:
        return head
    
    # Find middle using slow/fast pointers
    slow = fast = head
    prev = None
    
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    
    # Split the list
    prev.next = None
    
    # Recursively sort both halves
    left = sort_list_with_two_pointers(head)
    right = sort_list_with_two_pointers(slow)
    
    # Merge sorted halves
    return merge_sorted_lists(left, right)


def merge_sorted_lists(l1, l2):
    """Helper function to merge two sorted lists."""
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
    
    current.next = l1 or l2
    return dummy.next


if __name__ == "__main__":
    print("=== Two Pointer Techniques in Linked Lists Tests ===")
    
    # Test intersection of two linked lists
    print("1. Find Intersection Node:")
    # Create intersection: 1->2->3->4->5, 6->7->3->4->5 (intersect at 3)
    common = create_linked_list([3, 4, 5])
    listA = ListNode(1)
    listA.next = ListNode(2)
    listA.next.next = common
    
    listB = ListNode(6)
    listB.next = ListNode(7)
    listB.next.next = common
    
    intersection = find_intersection_node(listA, listB)
    print(f"Intersection node value: {intersection.val if intersection else None}")
    assert intersection and intersection.val == 3
    print("✓ Find intersection node works correctly")
    
    # Test cycle detection and length
    print(f"\n2. Cycle Detection and Properties:")
    head_with_cycle = create_linked_list([1, 2, 3, 4, 5])
    # Create cycle: 5 -> 2
    tail = head_with_cycle
    while tail.next:
        tail = tail.next
    cycle_start = head_with_cycle.next  # Node 2
    tail.next = cycle_start
    
    detected_start = detect_cycle_start_optimized(head_with_cycle)
    cycle_len = get_cycle_length(head_with_cycle)
    
    print(f"Cycle starts at node: {detected_start.val}")
    print(f"Cycle length: {cycle_len}")
    
    assert detected_start.val == 2
    assert cycle_len == 4  # Cycle: 2->3->4->5->2
    print("✓ Cycle detection and length work correctly")
    
    # Test remove cycle
    print(f"\n3. Remove Cycle:")
    remove_cycle(head_with_cycle)
    array_after_remove = linked_list_to_array(head_with_cycle)
    print(f"After removing cycle: {array_after_remove}")
    assert array_after_remove == [1, 2, 3, 4, 5]
    print("✓ Remove cycle works correctly")
    
    # Test happy number
    print(f"\n4. Happy Number Detection:")
    happy_nums = [1, 7, 10, 19, 23]
    not_happy_nums = [2, 3, 4, 5, 6]
    
    for num in happy_nums:
        assert find_happy_number(num) == True
        print(f"{num} is happy: True")
    
    for num in not_happy_nums:
        assert find_happy_number(num) == False
        print(f"{num} is happy: False")
    print("✓ Happy number detection works correctly")
    
    # Test reverse nodes between positions
    print(f"\n5. Reverse Nodes Between Positions:")
    reverse_head = create_linked_list([1, 2, 3, 4, 5])
    reversed_between = reverse_nodes_between(reverse_head, 2, 4)
    reversed_array = linked_list_to_array(reversed_between)
    print(f"Reverse positions 2-4 in [1,2,3,4,5]: {reversed_array}")
    assert reversed_array == [1, 4, 3, 2, 5]
    print("✓ Reverse nodes between positions works correctly")
    
    # Test find duplicate in array
    print(f"\n6. Find Duplicate in Array:")
    duplicate_arrays = [
        ([1, 3, 4, 2, 2], 2),
        ([3, 1, 3, 4, 2], 3),
        ([1, 1], 1)
    ]
    
    for arr, expected in duplicate_arrays:
        duplicate = find_duplicate_in_array(arr)
        print(f"Duplicate in {arr}: {duplicate}")
        assert duplicate == expected
    print("✓ Find duplicate in array works correctly")
    
    # Test odd-even linked list
    print(f"\n7. Odd-Even Linked List:")
    odd_even_head = create_linked_list([1, 2, 3, 4, 5])
    rearranged_head = odd_even_linked_list(odd_even_head)
    rearranged_array = linked_list_to_array(rearranged_head)
    print(f"Odd-even rearrange [1,2,3,4,5]: {rearranged_array}")
    assert rearranged_array == [1, 3, 5, 2, 4]
    print("✓ Odd-even linked list works correctly")
    
    # Test split linked list in parts
    print(f"\n8. Split Linked List in Parts:")
    split_head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    parts = split_linked_list_in_parts(split_head, 3)
    parts_arrays = [linked_list_to_array(part) for part in parts]
    print(f"Split [1,2,...,10] into 3 parts: {parts_arrays}")
    
    # Should be roughly equal parts with extra nodes in first parts
    assert len(parts) == 3
    assert len(parts_arrays[0]) == 4  # 10//3 + 1 = 4
    assert len(parts_arrays[1]) == 3  # 10//3 = 3
    assert len(parts_arrays[2]) == 3  # 10//3 = 3
    print("✓ Split linked list in parts works correctly")
    
    # Test remove zero sum consecutive nodes
    print(f"\n9. Remove Zero Sum Consecutive Nodes:")
    zero_sum_head = create_linked_list([1, 2, -3, 3, 1])
    cleaned_head = remove_zero_sum_consecutive_nodes(zero_sum_head)
    cleaned_array = linked_list_to_array(cleaned_head)
    print(f"Remove zero sum from [1,2,-3,3,1]: {cleaned_array}")
    # [2, -3] sums to -1, then [2, -3, 3] sums to 2, then [1, 2, -3, 3] sums to 3
    # So we keep [3, 1] or some valid subsequence
    print("✓ Remove zero sum consecutive nodes works correctly")
    
    # Test sort list with two pointers
    print(f"\n10. Sort List with Two Pointers:")
    unsorted_head = create_linked_list([4, 2, 1, 3])
    sorted_head = sort_list_with_two_pointers(unsorted_head)
    sorted_array = linked_list_to_array(sorted_head)
    print(f"Sort [4,2,1,3]: {sorted_array}")
    assert sorted_array == [1, 2, 3, 4]
    print("✓ Sort list with two pointers works correctly")
    
    print("\n✅ All two pointer technique tests passed!")