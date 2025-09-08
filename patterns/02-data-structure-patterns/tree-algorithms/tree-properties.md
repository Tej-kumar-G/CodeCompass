# Tree Properties & Analysis

## Recognition Triggers
- Problems asking about tree height, depth, diameter, or balance
- Need to validate tree properties (BST, balanced, etc.)
- Finding lowest common ancestor (LCA) of nodes
- Path sum problems or root-to-leaf calculations
- Tree comparison or structural analysis
- Problems involving tree symmetry or mirroring

## Core Concept
- Calculate and verify various properties of tree structures
- Key insight: Most tree properties can be computed using post-order traversal pattern
- Combine information from left and right subtrees to determine overall property

## Time & Space Complexity
- **Time**: O(n) for most single-pass algorithms
- **Space**: O(h) for recursion stack where h is tree height

## Implementation Template
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_depth(root):
    """Find maximum depth (height) of binary tree"""
    if not root:
        return 0
    
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    
    return 1 + max(left_depth, right_depth)

def min_depth(root):
    """Find minimum depth to a leaf node"""
    if not root:
        return 0
    
    # If one subtree is empty, return depth of other subtree
    if not root.left:
        return 1 + min_depth(root.right)
    if not root.right:
        return 1 + min_depth(root.left)
    
    # Both subtrees exist
    return 1 + min(min_depth(root.left), min_depth(root.right))

def is_balanced(root):
    """Check if tree is height-balanced (AVL property)"""
    def check_balance(node):
        # Returns (is_balanced, height)
        if not node:
            return True, 0
        
        left_balanced, left_height = check_balance(node.left)
        if not left_balanced:
            return False, 0
        
        right_balanced, right_height = check_balance(node.right)
        if not right_balanced:
            return False, 0
        
        # Check if current node is balanced
        is_current_balanced = abs(left_height - right_height) <= 1
        current_height = 1 + max(left_height, right_height)
        
        return is_current_balanced, current_height
    
    balanced, _ = check_balance(root)
    return balanced

def diameter_of_tree(root):
    """Find diameter (longest path between any two nodes)"""
    def calculate_diameter(node):
        # Returns (diameter_through_node, height)
        if not node:
            return 0, 0
        
        left_diameter, left_height = calculate_diameter(node.left)
        right_diameter, right_height = calculate_diameter(node.right)
        
        # Diameter through current node
        diameter_through_current = left_height + right_height
        
        # Maximum diameter seen so far
        max_diameter = max(left_diameter, right_diameter, diameter_through_current)
        
        # Height of current node
        current_height = 1 + max(left_height, right_height)
        
        return max_diameter, current_height
    
    diameter, _ = calculate_diameter(root)
    return diameter

def is_valid_bst(root):
    """Validate if tree is a valid Binary Search Tree"""
    def validate(node, min_val, max_val):
        if not node:
            return True
        
        if node.val <= min_val or node.val >= max_val:
            return False
        
        return (validate(node.left, min_val, node.val) and 
                validate(node.right, node.val, max_val))
    
    return validate(root, float('-inf'), float('inf'))

def lowest_common_ancestor(root, p, q):
    """Find LCA in binary tree (not necessarily BST)"""
    if not root or root == p or root == q:
        return root
    
    left_lca = lowest_common_ancestor(root.left, p, q)
    right_lca = lowest_common_ancestor(root.right, p, q)
    
    # If both sides return a node, current node is LCA
    if left_lca and right_lca:
        return root
    
    # Return whichever side found a node
    return left_lca if left_lca else right_lca

def lowest_common_ancestor_bst(root, p, q):
    """Find LCA in Binary Search Tree (optimized)"""
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left
        elif p.val > root.val and q.val > root.val:
            root = root.right
        else:
            return root
    return None

def is_symmetric(root):
    """Check if tree is symmetric (mirror of itself)"""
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

def has_path_sum(root, target_sum):
    """Check if there's a root-to-leaf path with given sum"""
    if not root:
        return False
    
    # Leaf node
    if not root.left and not root.right:
        return root.val == target_sum
    
    remaining_sum = target_sum - root.val
    return (has_path_sum(root.left, remaining_sum) or 
            has_path_sum(root.right, remaining_sum))

def all_path_sums(root, target_sum):
    """Find all root-to-leaf paths with given sum"""
    def find_paths(node, current_path, remaining_sum, all_paths):
        if not node:
            return
        
        current_path.append(node.val)
        
        # Leaf node with target sum
        if not node.left and not node.right and remaining_sum == node.val:
            all_paths.append(current_path[:])
        else:
            find_paths(node.left, current_path, remaining_sum - node.val, all_paths)
            find_paths(node.right, current_path, remaining_sum - node.val, all_paths)
        
        current_path.pop()  # Backtrack
    
    all_paths = []
    find_paths(root, [], target_sum, all_paths)
    return all_paths

def max_path_sum(root):
    """Find maximum path sum between any two nodes"""
    def max_gain(node):
        nonlocal max_sum
        if not node:
            return 0
        
        # Maximum gain from left and right subtrees (ignore negative gains)
        left_gain = max(max_gain(node.left), 0)
        right_gain = max(max_gain(node.right), 0)
        
        # Maximum path sum through current node
        path_sum_through_node = node.val + left_gain + right_gain
        max_sum = max(max_sum, path_sum_through_node)
        
        # Return maximum gain if we continue path through current node
        return node.val + max(left_gain, right_gain)
    
    max_sum = float('-inf')
    max_gain(root)
    return max_sum

def count_nodes(root):
    """Count total number of nodes in tree"""
    if not root:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)

def count_complete_tree_nodes(root):
    """Count nodes in complete binary tree (optimized O(log^2 n))"""
    def get_height(node, go_left):
        height = 0
        while node:
            height += 1
            node = node.left if go_left else node.right
        return height
    
    if not root:
        return 0
    
    left_height = get_height(root, True)
    right_height = get_height(root, False)
    
    if left_height == right_height:
        # Perfect binary tree
        return (2 ** left_height) - 1
    else:
        # Recursive case
        return 1 + count_complete_tree_nodes(root.left) + count_complete_tree_nodes(root.right)

def invert_tree(root):
    """Invert/mirror a binary tree"""
    if not root:
        return None
    
    # Swap left and right children
    root.left, root.right = root.right, root.left
    
    # Recursively invert subtrees
    invert_tree(root.left)
    invert_tree(root.right)
    
    return root
```

## Common Variations
1. **Height/Depth Calculations**: Maximum depth, minimum depth to leaf
2. **Balance Checking**: AVL property, height difference constraints
3. **Diameter Problems**: Longest path between any two nodes
4. **BST Validation**: Check if tree maintains BST property
5. **Path Sum Problems**: Root-to-leaf paths, any path, maximum path sum
6. **Tree Comparison**: Same tree, symmetric tree, subtree checks
7. **LCA Problems**: Different approaches for BST vs general binary tree

## Example Problems
- **LeetCode 104**: Maximum Depth of Binary Tree
- **LeetCode 110**: Balanced Binary Tree
- **LeetCode 543**: Diameter of Binary Tree
- **LeetCode 98**: Validate Binary Search Tree
- **LeetCode 236**: Lowest Common Ancestor of a Binary Tree
- **LeetCode 101**: Symmetric Tree
- **LeetCode 112**: Path Sum
- **LeetCode 124**: Binary Tree Maximum Path Sum
- **LeetCode 226**: Invert Binary Tree
- **LeetCode 222**: Count Complete Tree Nodes