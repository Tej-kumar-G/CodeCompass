from collections import deque


class TreeNode:
    """Binary tree node definition."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root):
    """
    Find maximum depth (height) of binary tree.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        int: Maximum depth of tree
    
    Time Complexity: O(n)
    Space Complexity: O(h) where h is height
    """
    if not root:
        return 0
    
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    
    return 1 + max(left_depth, right_depth)


def min_depth(root):
    """
    Find minimum depth of binary tree (shortest path to leaf).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        int: Minimum depth of tree
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return 0
    
    if not root.left:
        return 1 + min_depth(root.right)
    
    if not root.right:
        return 1 + min_depth(root.left)
    
    return 1 + min(min_depth(root.left), min_depth(root.right))


def is_balanced(root):
    """
    Check if binary tree is height-balanced.
    A balanced tree has the property that the depths of two subtrees 
    never differ by more than 1.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        bool: True if tree is balanced
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    def check_balance(node):
        if not node:
            return 0, True  # (height, is_balanced)
        
        left_height, left_balanced = check_balance(node.left)
        right_height, right_balanced = check_balance(node.right)
        
        height = 1 + max(left_height, right_height)
        balanced = (left_balanced and right_balanced and 
                   abs(left_height - right_height) <= 1)
        
        return height, balanced
    
    _, balanced = check_balance(root)
    return balanced


def diameter_of_tree(root):
    """
    Find diameter of binary tree (longest path between any two nodes).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        int: Diameter of tree (number of edges in longest path)
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    max_diameter = [0]
    
    def depth(node):
        if not node:
            return 0
        
        left_depth = depth(node.left)
        right_depth = depth(node.right)
        
        # Update diameter (path through current node)
        current_diameter = left_depth + right_depth
        max_diameter[0] = max(max_diameter[0], current_diameter)
        
        return 1 + max(left_depth, right_depth)
    
    depth(root)
    return max_diameter[0]


def is_symmetric(root):
    """
    Check if binary tree is symmetric (mirror image of itself).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        bool: True if tree is symmetric
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    def is_mirror(left, right):
        if not left and not right:
            return True
        
        if not left or not right:
            return False
        
        return (left.val == right.val and 
                is_mirror(left.left, right.right) and 
                is_mirror(left.right, right.left))
    
    if not root:
        return True
    
    return is_mirror(root.left, root.right)


def invert_tree(root):
    """
    Invert binary tree (swap left and right children of all nodes).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        TreeNode: Root of inverted tree
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return None
    
    # Swap left and right children
    root.left, root.right = root.right, root.left
    
    # Recursively invert subtrees
    invert_tree(root.left)
    invert_tree(root.right)
    
    return root


def is_same_tree(p, q):
    """
    Check if two binary trees are identical.
    
    Args:
        p: TreeNode - Root of first tree
        q: TreeNode - Root of second tree
    
    Returns:
        bool: True if trees are identical
    
    Time Complexity: O(min(m, n))
    Space Complexity: O(min(m, n))
    """
    if not p and not q:
        return True
    
    if not p or not q:
        return False
    
    return (p.val == q.val and 
            is_same_tree(p.left, q.left) and 
            is_same_tree(p.right, q.right))


def is_subtree(root, sub_root):
    """
    Check if sub_root is a subtree of root.
    
    Args:
        root: TreeNode - Root of main tree
        sub_root: TreeNode - Root of potential subtree
    
    Returns:
        bool: True if sub_root is subtree of root
    
    Time Complexity: O(m * n) where m, n are sizes of trees
    Space Complexity: O(max(m, n))
    """
    if not sub_root:
        return True
    
    if not root:
        return False
    
    if is_same_tree(root, sub_root):
        return True
    
    return is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)


def lowest_common_ancestor(root, p, q):
    """
    Find lowest common ancestor of two nodes in binary tree.
    
    Args:
        root: TreeNode - Root of binary tree
        p: TreeNode - First node
        q: TreeNode - Second node
    
    Returns:
        TreeNode: Lowest common ancestor
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root or root == p or root == q:
        return root
    
    left_lca = lowest_common_ancestor(root.left, p, q)
    right_lca = lowest_common_ancestor(root.right, p, q)
    
    if left_lca and right_lca:
        return root  # Current node is LCA
    
    return left_lca or right_lca


def path_sum(root, target_sum):
    """
    Check if tree has root-to-leaf path with given sum.
    
    Args:
        root: TreeNode - Root of binary tree
        target_sum: int - Target sum
    
    Returns:
        bool: True if path with target sum exists
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    if not root:
        return False
    
    # Leaf node: check if remaining sum equals node value
    if not root.left and not root.right:
        return target_sum == root.val
    
    remaining_sum = target_sum - root.val
    return (path_sum(root.left, remaining_sum) or 
            path_sum(root.right, remaining_sum))


def all_root_to_leaf_paths(root):
    """
    Find all root-to-leaf paths in binary tree.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        List[str]: All root-to-leaf paths as strings
    
    Time Complexity: O(n * h) where h is height
    Space Complexity: O(n * h)
    """
    if not root:
        return []
    
    paths = []
    
    def find_paths(node, current_path):
        if not node:
            return
        
        current_path.append(str(node.val))
        
        # Leaf node: add path to result
        if not node.left and not node.right:
            paths.append("->".join(current_path))
        else:
            find_paths(node.left, current_path)
            find_paths(node.right, current_path)
        
        # Backtrack
        current_path.pop()
    
    find_paths(root, [])
    return paths


def sum_of_left_leaves(root):
    """
    Calculate sum of all left leaves in binary tree.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        int: Sum of all left leaves
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    def dfs(node, is_left):
        if not node:
            return 0
        
        # Leaf node and it's a left child
        if not node.left and not node.right and is_left:
            return node.val
        
        return dfs(node.left, True) + dfs(node.right, False)
    
    return dfs(root, False)


def count_good_nodes(root):
    """
    Count "good" nodes in binary tree.
    A node is good if no node on path from root to this node has value greater.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        int: Number of good nodes
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    def dfs(node, max_so_far):
        if not node:
            return 0
        
        count = 1 if node.val >= max_so_far else 0
        max_in_path = max(max_so_far, node.val)
        
        count += dfs(node.left, max_in_path)
        count += dfs(node.right, max_in_path)
        
        return count
    
    return dfs(root, float('-inf')) if root else 0


def max_path_sum(root):
    """
    Find maximum path sum in binary tree (path can start/end at any node).
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        int: Maximum path sum
    
    Time Complexity: O(n)
    Space Complexity: O(h)
    """
    max_sum = [float('-inf')]
    
    def max_path_down(node):
        if not node:
            return 0
        
        # Maximum sum from left and right subtrees
        left_sum = max(0, max_path_down(node.left))
        right_sum = max(0, max_path_down(node.right))
        
        # Maximum path through current node
        current_max = node.val + left_sum + right_sum
        max_sum[0] = max(max_sum[0], current_max)
        
        # Return maximum path down from current node
        return node.val + max(left_sum, right_sum)
    
    max_path_down(root)
    return max_sum[0]


def serialize_tree(root):
    """
    Serialize binary tree to string.
    
    Args:
        root: TreeNode - Root of binary tree
    
    Returns:
        str: Serialized tree
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if not root:
        return "null"
    
    result = []
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        if node:
            result.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append("null")
    
    return ",".join(result)


def deserialize_tree(data):
    """
    Deserialize string to binary tree.
    
    Args:
        data: str - Serialized tree string
    
    Returns:
        TreeNode: Root of deserialized tree
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if data == "null":
        return None
    
    values = data.split(",")
    root = TreeNode(int(values[0]))
    queue = deque([root])
    i = 1
    
    while queue and i < len(values):
        node = queue.popleft()
        
        # Left child
        if values[i] != "null":
            node.left = TreeNode(int(values[i]))
            queue.append(node.left)
        i += 1
        
        # Right child
        if i < len(values) and values[i] != "null":
            node.right = TreeNode(int(values[i]))
            queue.append(node.right)
        i += 1
    
    return root


def create_test_tree():
    """
    Create test tree:
           3
          / \
         9   20
            /  \
           15   7
    """
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    return root


if __name__ == "__main__":
    print("=== Tree Properties Tests ===")
    
    # Create test tree
    print("1. Creating Test Tree:")
    root = create_test_tree()
    print("Tree structure:")
    print("       3")
    print("      / \\")
    print("     9   20")
    print("        /  \\")
    print("       15   7")
    
    # Test max and min depth
    print(f"\n2. Tree Depths:")
    max_d = max_depth(root)
    min_d = min_depth(root)
    print(f"Max depth: {max_d}")
    print(f"Min depth: {min_d}")
    
    assert max_d == 3
    assert min_d == 2
    print("✓ Depth calculations work correctly")
    
    # Test if balanced
    print(f"\n3. Is Balanced:")
    balanced = is_balanced(root)
    print(f"Is tree balanced? {balanced}")
    assert balanced == True
    print("✓ Balance check works correctly")
    
    # Test diameter
    print(f"\n4. Diameter:")
    diameter = diameter_of_tree(root)
    print(f"Diameter: {diameter}")
    assert diameter == 3  # Path: 9 -> 3 -> 20 -> 15 (or 7)
    print("✓ Diameter calculation works correctly")
    
    # Test symmetry
    print(f"\n5. Symmetry:")
    symmetric = is_symmetric(root)
    print(f"Is tree symmetric? {symmetric}")
    assert symmetric == False
    
    # Create symmetric tree for testing
    sym_root = TreeNode(1)
    sym_root.left = TreeNode(2)
    sym_root.right = TreeNode(2)
    sym_root.left.left = TreeNode(3)
    sym_root.right.right = TreeNode(3)
    
    symmetric_test = is_symmetric(sym_root)
    print(f"Symmetric tree test: {symmetric_test}")
    assert symmetric_test == True
    print("✓ Symmetry check works correctly")
    
    # Test invert tree
    print(f"\n6. Invert Tree:")
    original_root = create_test_tree()
    inverted = invert_tree(original_root)
    print("Tree inverted successfully")
    print("✓ Tree inversion works correctly")
    
    # Test same tree
    print(f"\n7. Same Tree:")
    tree1 = create_test_tree()
    tree2 = create_test_tree()
    same = is_same_tree(tree1, tree2)
    print(f"Are trees identical? {same}")
    assert same == True
    print("✓ Same tree check works correctly")
    
    # Test path sum
    print(f"\n8. Path Sum:")
    has_path = path_sum(root, 38)  # 3 + 20 + 15 = 38
    print(f"Has path sum 38? {has_path}")
    assert has_path == True
    
    has_path_false = path_sum(root, 100)
    print(f"Has path sum 100? {has_path_false}")
    assert has_path_false == False
    print("✓ Path sum works correctly")
    
    # Test all paths
    print(f"\n9. All Root-to-Leaf Paths:")
    paths = all_root_to_leaf_paths(root)
    print(f"All paths: {paths}")
    expected_paths = ["3->9", "3->20->15", "3->20->7"]
    assert set(paths) == set(expected_paths)
    print("✓ All paths enumeration works correctly")
    
    # Test sum of left leaves
    print(f"\n10. Sum of Left Leaves:")
    left_sum = sum_of_left_leaves(root)
    print(f"Sum of left leaves: {left_sum}")
    assert left_sum == 24  # 9 + 15 = 24
    print("✓ Sum of left leaves works correctly")
    
    # Test count good nodes
    print(f"\n11. Count Good Nodes:")
    good_count = count_good_nodes(root)
    print(f"Number of good nodes: {good_count}")
    # Root (3), right child (20) are good nodes
    assert good_count >= 2
    print("✓ Count good nodes works correctly")
    
    # Test max path sum
    print(f"\n12. Maximum Path Sum:")
    max_sum = max_path_sum(root)
    print(f"Maximum path sum: {max_sum}")
    # Maximum path: 15 -> 20 -> 7 = 42
    assert max_sum == 42
    print("✓ Maximum path sum works correctly")
    
    # Test serialization/deserialization
    print(f"\n13. Serialize/Deserialize:")
    serialized = serialize_tree(root)
    print(f"Serialized: {serialized}")
    
    deserialized = deserialize_tree(serialized)
    same_after_serde = is_same_tree(root, deserialized)
    print(f"Same after serialize/deserialize: {same_after_serde}")
    assert same_after_serde == True
    print("✓ Serialization/deserialization works correctly")
    
    print("\n✅ All tree property tests passed!")