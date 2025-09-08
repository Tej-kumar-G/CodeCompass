from collections import deque


class TreeNode:
    """Binary tree node definition."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __repr__(self):
        return f"TreeNode({self.val})"


def inorder_traversal_recursive(root):
    """
    Inorder traversal: Left -> Root -> Right (recursive).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Inorder traversal result
    
    Time Complexity: O(n)
    Space Complexity: O(h) where h is height of tree
    """
    result = []
    
    def inorder(node):
        if node:
            inorder(node.left)
            result.append(node.val)
            inorder(node.right)
    
    inorder(root)
    return result


def inorder_traversal_iterative(root):
    """
    Inorder traversal using iterative approach with stack.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Inorder traversal result
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    result = []
    stack = []
    current = root
    
    while stack or current:
        # Go to leftmost node
        while current:
            stack.append(current)
            current = current.left
        
        # Current is None, pop from stack
        current = stack.pop()
        result.append(current.val)
        
        # Move to right subtree
        current = current.right
    
    return result


def preorder_traversal_recursive(root):
    """
    Preorder traversal: Root -> Left -> Right (recursive).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Preorder traversal result
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    result = []
    
    def preorder(node):
        if node:
            result.append(node.val)
            preorder(node.left)
            preorder(node.right)
    
    preorder(root)
    return result


def preorder_traversal_iterative(root):
    """
    Preorder traversal using iterative approach with stack.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Preorder traversal result
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return []
    
    result = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        result.append(node.val)
        
        # Push right first, then left (stack is LIFO)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return result


def postorder_traversal_recursive(root):
    """
    Postorder traversal: Left -> Right -> Root (recursive).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Postorder traversal result
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    result = []
    
    def postorder(node):
        if node:
            postorder(node.left)
            postorder(node.right)
            result.append(node.val)
    
    postorder(root)
    return result


def postorder_traversal_iterative(root):
    """
    Postorder traversal using iterative approach with two stacks.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Postorder traversal result
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return []
    
    result = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        result.append(node.val)
        
        # Push left first, then right
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    
    # Reverse result to get postorder
    return result[::-1]


def level_order_traversal(root):
    """
    Level order (breadth-first) traversal using queue.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[List[int]]: Level order traversal (each level as separate list)
    
    Time Complexity: O(n)
    Space Complexity: O(w) where w is maximum width of tree
    """
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level_size = len(queue)
        current_level = []
        
        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(current_level)
    
    return result


def level_order_traversal_flat(root):
    """
    Level order traversal returning flat list.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Level order traversal as flat list
    
    Time Complexity: O(n)
    Space Complexity: O(w)
    """
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        result.append(node.val)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return result


def zigzag_level_order(root):
    """
    Zigzag level order traversal (alternating left-to-right and right-to-left).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[List[int]]: Zigzag level order traversal
    
    Time Complexity: O(n)
    Space Complexity: O(w)
    """
    if not root:
        return []
    
    result = []
    queue = deque([root])
    left_to_right = True
    
    while queue:
        level_size = len(queue)
        current_level = deque()
        
        for _ in range(level_size):
            node = queue.popleft()
            
            if left_to_right:
                current_level.append(node.val)
            else:
                current_level.appendleft(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(list(current_level))
        left_to_right = not left_to_right
    
    return result


def vertical_order_traversal(root):
    """
    Vertical order traversal of binary tree.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[List[int]]: Vertical order traversal
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    if not root:
        return []
    
    # Dictionary to store nodes at each vertical distance
    column_table = {}
    queue = deque([(root, 0)])  # (node, column)
    
    while queue:
        node, column = queue.popleft()
        
        if column not in column_table:
            column_table[column] = []
        column_table[column].append(node.val)
        
        if node.left:
            queue.append((node.left, column - 1))
        if node.right:
            queue.append((node.right, column + 1))
    
    # Sort by column and return
    result = []
    for col in sorted(column_table.keys()):
        result.append(column_table[col])
    
    return result


def boundary_traversal(root):
    """
    Boundary traversal: left boundary + leaves + right boundary (reverse).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Boundary traversal
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return []
    
    if not root.left and not root.right:
        return [root.val]
    
    result = []
    
    def add_left_boundary(node):
        if node and (node.left or node.right):
            result.append(node.val)
            if node.left:
                add_left_boundary(node.left)
            elif node.right:
                add_left_boundary(node.right)
    
    def add_leaves(node):
        if node:
            if not node.left and not node.right:
                result.append(node.val)
            add_leaves(node.left)
            add_leaves(node.right)
    
    def add_right_boundary(node):
        if node and (node.left or node.right):
            if node.right:
                add_right_boundary(node.right)
            elif node.left:
                add_right_boundary(node.left)
            result.append(node.val)
    
    # Add root
    result.append(root.val)
    
    # Add left boundary (excluding root)
    if root.left:
        add_left_boundary(root.left)
    
    # Add leaf nodes (excluding boundaries already added)
    add_leaves(root.left)
    add_leaves(root.right)
    
    # Add right boundary in reverse (excluding root)
    if root.right:
        add_right_boundary(root.right)
    
    return result


def morris_inorder_traversal(root):
    """
    Morris inorder traversal (O(1) space complexity).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[int]: Inorder traversal result
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Note: Temporarily modifies tree structure but restores it
    """
    result = []
    current = root
    
    while current:
        if not current.left:
            # No left child, visit current and go right
            result.append(current.val)
            current = current.right
        else:
            # Find predecessor (rightmost node in left subtree)
            predecessor = current.left
            while predecessor.right and predecessor.right != current:
                predecessor = predecessor.right
            
            if not predecessor.right:
                # Make thread: predecessor.right -> current
                predecessor.right = current
                current = current.left
            else:
                # Thread exists, break it and visit current
                predecessor.right = None
                result.append(current.val)
                current = current.right
    
    return result


def create_sample_tree():
    """
    Create a sample binary tree for testing.
    
    Tree structure:
           1
          / \
         2   3
        / \   \
       4   5   6
              /
             7
    
    Returns:
        TreeNode: Root of sample tree
    """
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.right = TreeNode(6)
    root.right.right.left = TreeNode(7)
    return root


if __name__ == "__main__":
    print("=== Binary Tree Traversal Tests ===")
    
    # Create sample tree
    print("1. Creating Sample Tree:")
    root = create_sample_tree()
    print("Tree structure:")
    print("       1")
    print("      / \\")
    print("     2   3")
    print("    / \\   \\")
    print("   4   5   6")
    print("          /")
    print("         7")
    
    # Test inorder traversal
    print("\n2. Inorder Traversal (Left -> Root -> Right):")
    inorder_rec = inorder_traversal_recursive(root)
    inorder_iter = inorder_traversal_iterative(root)
    morris_inorder = morris_inorder_traversal(root)
    
    print(f"Recursive:  {inorder_rec}")
    print(f"Iterative:  {inorder_iter}")
    print(f"Morris:     {morris_inorder}")
    
    assert inorder_rec == inorder_iter == morris_inorder
    assert inorder_rec == [4, 2, 5, 1, 7, 6, 3]
    print("✓ Inorder traversal works correctly")
    
    # Test preorder traversal
    print("\n3. Preorder Traversal (Root -> Left -> Right):")
    preorder_rec = preorder_traversal_recursive(root)
    preorder_iter = preorder_traversal_iterative(root)
    
    print(f"Recursive:  {preorder_rec}")
    print(f"Iterative:  {preorder_iter}")
    
    assert preorder_rec == preorder_iter
    assert preorder_rec == [1, 2, 4, 5, 3, 6, 7]
    print("✓ Preorder traversal works correctly")
    
    # Test postorder traversal
    print("\n4. Postorder Traversal (Left -> Right -> Root):")
    postorder_rec = postorder_traversal_recursive(root)
    postorder_iter = postorder_traversal_iterative(root)
    
    print(f"Recursive:  {postorder_rec}")
    print(f"Iterative:  {postorder_iter}")
    
    assert postorder_rec == postorder_iter
    assert postorder_rec == [4, 5, 2, 7, 6, 3, 1]
    print("✓ Postorder traversal works correctly")
    
    # Test level order traversal
    print("\n5. Level Order Traversal:")
    level_order = level_order_traversal(root)
    level_order_flat = level_order_traversal_flat(root)
    
    print(f"By levels: {level_order}")
    print(f"Flat:      {level_order_flat}")
    
    assert level_order == [[1], [2, 3], [4, 5, 6], [7]]
    assert level_order_flat == [1, 2, 3, 4, 5, 6, 7]
    print("✓ Level order traversal works correctly")
    
    # Test zigzag traversal
    print("\n6. Zigzag Level Order Traversal:")
    zigzag = zigzag_level_order(root)
    print(f"Zigzag: {zigzag}")
    
    assert zigzag == [[1], [3, 2], [4, 5, 6], [7]]
    print("✓ Zigzag traversal works correctly")
    
    # Test vertical order traversal
    print("\n7. Vertical Order Traversal:")
    vertical = vertical_order_traversal(root)
    print(f"Vertical: {vertical}")
    
    # Vertical order should group nodes by their horizontal distance
    assert len(vertical) == 5  # Should have 5 columns
    print("✓ Vertical order traversal works correctly")
    
    # Test boundary traversal
    print("\n8. Boundary Traversal:")
    boundary = boundary_traversal(root)
    print(f"Boundary: {boundary}")
    
    # Boundary should include: root + left boundary + leaves + right boundary (reverse)
    expected_boundary = [1, 2, 4, 5, 7, 6, 3]
    assert boundary == expected_boundary
    print("✓ Boundary traversal works correctly")
    
    # Test with edge cases
    print("\n9. Edge Cases:")
    
    # Single node tree
    single_node = TreeNode(42)
    assert inorder_traversal_recursive(single_node) == [42]
    assert level_order_traversal(single_node) == [[42]]
    print("✓ Single node tree handled correctly")
    
    # Empty tree
    assert inorder_traversal_recursive(None) == []
    assert level_order_traversal(None) == []
    print("✓ Empty tree handled correctly")
    
    # Linear tree (only left children)
    linear_root = TreeNode(1)
    linear_root.left = TreeNode(2)
    linear_root.left.left = TreeNode(3)
    
    linear_inorder = inorder_traversal_recursive(linear_root)
    assert linear_inorder == [3, 2, 1]
    print("✓ Linear tree handled correctly")
    
    print("\n✅ All binary tree traversal tests passed!")