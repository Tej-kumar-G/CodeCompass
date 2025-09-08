class TreeNode:
    """Binary search tree node definition."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def search_bst(root, val):
    """
    Search for a value in BST.
    
    Args:
        root: TreeNode - Root of BST
        val: int - Value to search for
    
    Returns:
        TreeNode: Node with the value, None if not found
    
    Time Complexity: O(h) where h is height of tree
    Space Complexity: O(1) iterative, O(h) recursive
    """
    if not root or root.val == val:
        return root
    
    if val < root.val:
        return search_bst(root.left, val)
    else:
        return search_bst(root.right, val)


def search_bst_iterative(root, val):
    """
    Search for a value in BST iteratively.
    
    Args:
        root: TreeNode - Root of BST
        val: int - Value to search for
    
    Returns:
        TreeNode: Node with the value, None if not found
    
    Time Complexity: O(h)
    Space Complexity: O(1)
    """
    current = root
    
    while current:
        if current.val == val:
            return current
        elif val < current.val:
            current = current.left
        else:
            current = current.right
    
    return None


def insert_into_bst(root, val):
    """
    Insert a value into BST.
    
    Args:
        root: TreeNode - Root of BST
        val: int - Value to insert
    
    Returns:
        TreeNode: Root of modified BST
    
    Time Complexity: O(h)
    Space Complexity: O(h) recursive, O(1) iterative
    """
    if not root:
        return TreeNode(val)
    
    if val < root.val:
        root.left = insert_into_bst(root.left, val)
    else:
        root.right = insert_into_bst(root.right, val)
    
    return root


def insert_into_bst_iterative(root, val):
    """
    Insert a value into BST iteratively.
    
    Args:
        root: TreeNode - Root of BST
        val: int - Value to insert
    
    Returns:
        TreeNode: Root of modified BST
    
    Time Complexity: O(h)
    Space Complexity: O(1)
    """
    new_node = TreeNode(val)
    
    if not root:
        return new_node
    
    current = root
    
    while True:
        if val < current.val:
            if not current.left:
                current.left = new_node
                break
            current = current.left
        else:
            if not current.right:
                current.right = new_node
                break
            current = current.right
    
    return root


def delete_from_bst(root, key):
    """
    Delete a node with given key from BST.
    
    Args:
        root: TreeNode - Root of BST
        key: int - Key to delete
    
    Returns:
        TreeNode: Root of modified BST
    
    Time Complexity: O(h)
    Space Complexity: O(h)
    """
    if not root:
        return None
    
    if key < root.val:
        root.left = delete_from_bst(root.left, key)
    elif key > root.val:
        root.right = delete_from_bst(root.right, key)
    else:
        # Node to delete found
        if not root.left:
            return root.right
        elif not root.right:
            return root.left
        else:
            # Node has both children
            # Find inorder successor (smallest in right subtree)
            successor = find_min(root.right)
            root.val = successor.val
            root.right = delete_from_bst(root.right, successor.val)
    
    return root


def find_min(root):
    """
    Find minimum value node in BST.
    
    Args:
        root: TreeNode - Root of BST
    
    Returns:
        TreeNode: Node with minimum value
    
    Time Complexity: O(h)
    Space Complexity: O(1)
    """
    while root and root.left:
        root = root.left
    return root


def find_max(root):
    """
    Find maximum value node in BST.
    
    Args:
        root: TreeNode - Root of BST
    
    Returns:
        TreeNode: Node with maximum value
    
    Time Complexity: O(h)
    Space Complexity: O(1)
    """
    while root and root.right:
        root = root.right
    return root


def is_valid_bst(root):
    """
    Check if binary tree is a valid BST.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        bool: True if tree is valid BST
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    def validate(node, min_val, max_val):
        if not node:
            return True
        
        if node.val <= min_val or node.val >= max_val:
            return False
        
        return (validate(node.left, min_val, node.val) and 
                validate(node.right, node.val, max_val))
    
    return validate(root, float('-inf'), float('inf'))


def is_valid_bst_inorder(root):
    """
    Check if binary tree is valid BST using inorder traversal.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        bool: True if tree is valid BST
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    prev = [float('-inf')]
    
    def inorder(node):
        if not node:
            return True
        
        if not inorder(node.left):
            return False
        
        if node.val <= prev[0]:
            return False
        prev[0] = node.val
        
        return inorder(node.right)
    
    return inorder(root)


def kth_smallest_in_bst(root, k):
    """
    Find kth smallest element in BST.
    
    Args:
        root: TreeNode - Root of BST
        k: int - k value (1-indexed)
    
    Returns:
        int: kth smallest value
    
    Time Complexity: O(h + k)
    Space Complexity: O(h)
    """
    count = [0]
    result = [None]
    
    def inorder(node):
        if not node or result[0] is not None:
            return
        
        inorder(node.left)
        
        count[0] += 1
        if count[0] == k:
            result[0] = node.val
            return
        
        inorder(node.right)
    
    inorder(root)
    return result[0]


def kth_largest_in_bst(root, k):
    """
    Find kth largest element in BST.
    
    Args:
        root: TreeNode - Root of BST
        k: int - k value (1-indexed)
    
    Returns:
        int: kth largest value
    
    Time Complexity: O(h + k)
    Space Complexity: O(h)
    """
    count = [0]
    result = [None]
    
    def reverse_inorder(node):
        if not node or result[0] is not None:
            return
        
        reverse_inorder(node.right)
        
        count[0] += 1
        if count[0] == k:
            result[0] = node.val
            return
        
        reverse_inorder(node.left)
    
    reverse_inorder(root)
    return result[0]


def lowest_common_ancestor_bst(root, p, q):
    """
    Find lowest common ancestor in BST.
    
    Args:
        root: TreeNode - Root of BST
        p: TreeNode - First node
        q: TreeNode - Second node
    
    Returns:
        TreeNode: Lowest common ancestor
    
    Time Complexity: O(h)
    Space Complexity: O(1) iterative, O(h) recursive
    """
    if not root:
        return None
    
    # Both nodes are in left subtree
    if p.val < root.val and q.val < root.val:
        return lowest_common_ancestor_bst(root.left, p, q)
    
    # Both nodes are in right subtree
    if p.val > root.val and q.val > root.val:
        return lowest_common_ancestor_bst(root.right, p, q)
    
    # Split point - one on left, one on right (or one equals root)
    return root


def convert_sorted_array_to_bst(nums):
    """
    Convert sorted array to height-balanced BST.
    
    Args:
        nums: List[int] - Sorted array
    
    Returns:
        TreeNode: Root of balanced BST
    
    Time Complexity: O(n)
    Space Complexity: O(log n) for recursion stack
    """
    if not nums:
        return None
    
    def build_tree(left, right):
        if left > right:
            return None
        
        mid = (left + right) // 2
        root = TreeNode(nums[mid])
        
        root.left = build_tree(left, mid - 1)
        root.right = build_tree(mid + 1, right)
        
        return root
    
    return build_tree(0, len(nums) - 1)


def trim_bst(root, low, high):
    """
    Trim BST to contain only nodes within [low, high] range.
    
    Args:
        root: TreeNode - Root of BST
        low: int - Lower bound (inclusive)
        high: int - Upper bound (inclusive)
    
    Returns:
        TreeNode: Root of trimmed BST
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return None
    
    if root.val < low:
        return trim_bst(root.right, low, high)
    
    if root.val > high:
        return trim_bst(root.left, low, high)
    
    root.left = trim_bst(root.left, low, high)
    root.right = trim_bst(root.right, low, high)
    
    return root


def range_sum_bst(root, low, high):
    """
    Calculate sum of all values in BST within [low, high] range.
    
    Args:
        root: TreeNode - Root of BST
        low: int - Lower bound (inclusive)
        high: int - Upper bound (inclusive)
    
    Returns:
        int: Sum of values in range
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return 0
    
    if root.val < low:
        return range_sum_bst(root.right, low, high)
    
    if root.val > high:
        return range_sum_bst(root.left, low, high)
    
    # root.val is in range [low, high]
    return (root.val + 
            range_sum_bst(root.left, low, high) + 
            range_sum_bst(root.right, low, high))


def recover_bst(root):
    """
    Recover BST where exactly two nodes have been swapped.
    
    Args:
        root: TreeNode - Root of BST with two swapped nodes
    
    Returns:
        None: Modifies tree in-place
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    first = second = prev = None
    
    def inorder(node):
        nonlocal first, second, prev
        
        if not node:
            return
        
        inorder(node.left)
        
        if prev and prev.val > node.val:
            if not first:
                first = prev
            second = node
        
        prev = node
        inorder(node.right)
    
    inorder(root)
    
    # Swap the values
    if first and second:
        first.val, second.val = second.val, first.val


def inorder_traversal(root):
    """Helper function to get inorder traversal."""
    result = []
    
    def inorder(node):
        if node:
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)
    
    inorder(root)
    return result


def create_sample_bst():
    """
    Create sample BST:
         4
       /   \
      2     6
     / \   / \
    1   3 5   7
    """
    root = TreeNode(4)
    root.left = TreeNode(2)
    root.right = TreeNode(6)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(3)
    root.right.left = TreeNode(5)
    root.right.right = TreeNode(7)
    return root


if __name__ == "__main__":
    print("=== Binary Search Tree Tests ===")
    
    # Create sample BST
    print("1. Creating Sample BST:")
    root = create_sample_bst()
    print("BST structure:")
    print("       4")
    print("      / \\")
    print("     2   6")
    print("    / \\ / \\")
    print("   1  3 5  7")
    print(f"Inorder traversal: {inorder_traversal(root)}")
    
    # Test search
    print(f"\n2. Search in BST:")
    search_result = search_bst(root, 3)
    search_iterative_result = search_bst_iterative(root, 3)
    print(f"Search for 3 (recursive): {search_result.val if search_result else None}")
    print(f"Search for 3 (iterative): {search_iterative_result.val if search_iterative_result else None}")
    
    search_not_found = search_bst(root, 8)
    print(f"Search for 8: {search_not_found}")
    
    assert search_result and search_result.val == 3
    assert search_iterative_result and search_iterative_result.val == 3
    assert search_not_found is None
    print("✓ Search works correctly")
    
    # Test insert
    print(f"\n3. Insert into BST:")
    root_with_insert = insert_into_bst(root, 8)
    print(f"After inserting 8: {inorder_traversal(root_with_insert)}")
    
    root_with_insert2 = insert_into_bst_iterative(root, 0)
    print(f"After inserting 0: {inorder_traversal(root_with_insert2)}")
    
    expected_with_inserts = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    assert inorder_traversal(root) == expected_with_inserts
    print("✓ Insert works correctly")
    
    # Test delete
    print(f"\n4. Delete from BST:")
    # Create fresh BST for delete test
    delete_root = create_sample_bst()
    print(f"Before deleting 2: {inorder_traversal(delete_root)}")
    
    delete_root = delete_from_bst(delete_root, 2)
    print(f"After deleting 2: {inorder_traversal(delete_root)}")
    
    # Should still be valid BST
    assert is_valid_bst(delete_root)
    print("✓ Delete works correctly")
    
    # Test find min/max
    print(f"\n5. Find Min/Max:")
    min_node = find_min(root)
    max_node = find_max(root)
    print(f"Minimum value: {min_node.val if min_node else None}")
    print(f"Maximum value: {max_node.val if max_node else None}")
    
    assert min_node.val == 0
    assert max_node.val == 8
    print("✓ Find min/max works correctly")
    
    # Test BST validation
    print(f"\n6. BST Validation:")
    is_valid = is_valid_bst(root)
    is_valid_inorder = is_valid_bst_inorder(root)
    print(f"Is valid BST (range method): {is_valid}")
    print(f"Is valid BST (inorder method): {is_valid_inorder}")
    
    assert is_valid == True
    assert is_valid_inorder == True
    print("✓ BST validation works correctly")
    
    # Test kth smallest/largest
    print(f"\n7. Kth Smallest/Largest:")
    kth_small = kth_smallest_in_bst(root, 3)
    kth_large = kth_largest_in_bst(root, 3)
    print(f"3rd smallest: {kth_small}")
    print(f"3rd largest: {kth_large}")
    
    assert kth_small == 2
    assert kth_large == 6
    print("✓ Kth smallest/largest works correctly")
    
    # Test LCA in BST
    print(f"\n8. Lowest Common Ancestor:")
    node1 = search_bst(root, 1)
    node3 = search_bst(root, 3)
    lca = lowest_common_ancestor_bst(root, node1, node3)
    print(f"LCA of 1 and 3: {lca.val if lca else None}")
    
    assert lca.val == 2
    print("✓ LCA in BST works correctly")
    
    # Test convert sorted array to BST
    print(f"\n9. Convert Sorted Array to BST:")
    sorted_arr = [1, 2, 3, 4, 5, 6, 7]
    balanced_bst = convert_sorted_array_to_bst(sorted_arr)
    print(f"Balanced BST from {sorted_arr}:")
    print(f"Inorder: {inorder_traversal(balanced_bst)}")
    
    assert is_valid_bst(balanced_bst)
    assert inorder_traversal(balanced_bst) == sorted_arr
    print("✓ Convert sorted array to BST works correctly")
    
    # Test trim BST
    print(f"\n10. Trim BST:")
    trim_root = create_sample_bst()
    print(f"Original: {inorder_traversal(trim_root)}")
    
    trimmed = trim_bst(trim_root, 2, 5)
    print(f"Trimmed [2, 5]: {inorder_traversal(trimmed)}")
    
    assert inorder_traversal(trimmed) == [2, 3, 4, 5]
    print("✓ Trim BST works correctly")
    
    # Test range sum
    print(f"\n11. Range Sum BST:")
    range_sum = range_sum_bst(root, 2, 6)
    print(f"Sum of values in range [2, 6]: {range_sum}")
    
    # Values in range [2, 6]: 2, 3, 4, 5, 6
    expected_sum = 2 + 3 + 4 + 5 + 6
    assert range_sum == expected_sum
    print("✓ Range sum BST works correctly")
    
    # Test recover BST
    print(f"\n12. Recover BST:")
    # Create BST with swapped nodes
    recover_root = create_sample_bst()
    # Swap 2 and 6
    node_2 = search_bst(recover_root, 2)
    node_6 = search_bst(recover_root, 6)
    node_2.val, node_6.val = node_6.val, node_2.val
    
    print(f"Before recovery: {inorder_traversal(recover_root)}")
    recover_bst(recover_root)
    print(f"After recovery: {inorder_traversal(recover_root)}")
    
    assert is_valid_bst(recover_root)
    print("✓ Recover BST works correctly")
    
    print("\n✅ All BST tests passed!")