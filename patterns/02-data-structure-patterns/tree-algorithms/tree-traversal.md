# Tree Traversal Algorithms

## Recognition Triggers
- Problems involving binary trees or general trees
- Need to visit all nodes in a specific order
- Tree construction, serialization, or validation
- Finding paths, diameters, or tree properties
- Level-order processing or layer-by-layer operations
- Converting between different tree representations

## Core Concept
- Systematically visit every node in a tree exactly once
- Key insight: Different traversal orders reveal different tree properties and are useful for different problems
- Choose traversal based on when you need to process the current node

### 📊 Visual Learning Resources
- **Tree Traversal Visualization**: [VisuAlgo Binary Tree](https://visualgo.net/en/bst)
- **Interactive Tree Traversals**: [Tree Traversal Animations](https://www.cs.usfca.edu/~galles/visualization/BinaryTree.html)
- **Complete Guide**: [GeeksforGeeks Tree Traversal](https://www.geeksforgeeks.org/tree-traversals-inorder-preorder-and-postorder/)

```
Visual Example Tree:
       1
     /   \
    2     3
   / \   /
  4   5 6

Inorder (Left-Root-Right):   4 → 2 → 5 → 1 → 6 → 3
Preorder (Root-Left-Right):  1 → 2 → 4 → 5 → 3 → 6
Postorder (Left-Right-Root): 4 → 5 → 2 → 6 → 3 → 1
Level-order (BFS):           1 → 2 → 3 → 4 → 5 → 6
```

## Time & Space Complexity
- **Time**: O(n) where n is the number of nodes
- **Space**: O(h) for recursive stack, O(w) for BFS queue where h is height and w is maximum width

## Implementation Template
```python
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder_traversal_recursive(root):
    """In-order: Left → Root → Right (gives sorted order for BST)"""
    result = []
    
    def inorder(node):
        if node:
            inorder(node.left)   # Visit left subtree
            result.append(node.val)  # Process current node
            inorder(node.right)  # Visit right subtree
    
    inorder(root)
    return result

def inorder_traversal_iterative(root):
    """In-order traversal using stack"""
    result = []
    stack = []
    current = root
    
    while stack or current:
        # Go to leftmost node
        while current:
            stack.append(current)
            current = current.left
        
        # Process current node
        current = stack.pop()
        result.append(current.val)
        
        # Move to right subtree
        current = current.right
    
    return result

def preorder_traversal_recursive(root):
    """Pre-order: Root → Left → Right (useful for tree construction)"""
    result = []
    
    def preorder(node):
        if node:
            result.append(node.val)  # Process current node
            preorder(node.left)      # Visit left subtree
            preorder(node.right)     # Visit right subtree
    
    preorder(root)
    return result

def preorder_traversal_iterative(root):
    """Pre-order traversal using stack"""
    if not root:
        return []
    
    result = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        result.append(node.val)
        
        # Push right first (will be processed after left)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return result

def postorder_traversal_recursive(root):
    """Post-order: Left → Right → Root (useful for deletion, calculating properties)"""
    result = []
    
    def postorder(node):
        if node:
            postorder(node.left)     # Visit left subtree
            postorder(node.right)    # Visit right subtree
            result.append(node.val)  # Process current node
    
    postorder(root)
    return result

def postorder_traversal_iterative(root):
    """Post-order traversal using stack"""
    if not root:
        return []
    
    result = []
    stack = [root]
    last_visited = None
    
    while stack:
        peek_node = stack[-1]
        
        # Go down the tree
        if last_visited is None or last_visited.left == peek_node or last_visited.right == peek_node:
            if peek_node.left:
                stack.append(peek_node.left)
            elif peek_node.right:
                stack.append(peek_node.right)
        
        # Go up from left subtree
        elif peek_node.left == last_visited:
            if peek_node.right:
                stack.append(peek_node.right)
        
        # Go up from right subtree or leaf
        else:
            result.append(peek_node.val)
            stack.pop()
        
        last_visited = peek_node
    
    return result

def level_order_traversal(root):
    """Level-order (BFS): Process nodes level by level"""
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

def zigzag_level_order(root):
    """Zigzag level order: alternate left-to-right and right-to-left"""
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
            
            # Add to appropriate end based on direction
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
    """Vertical order: group nodes by their horizontal distance from root"""
    if not root:
        return []
    
    from collections import defaultdict
    
    # Map: horizontal_distance -> [(row, value)]
    column_map = defaultdict(list)
    
    def dfs(node, row, col):
        if node:
            column_map[col].append((row, node.val))
            dfs(node.left, row + 1, col - 1)
            dfs(node.right, row + 1, col + 1)
    
    dfs(root, 0, 0)
    
    result = []
    for col in sorted(column_map.keys()):
        # Sort by row, then by value
        column_map[col].sort()
        result.append([val for row, val in column_map[col]])
    
    return result

def serialize_tree(root):
    """Serialize tree to string using preorder traversal"""
    def preorder(node):
        if not node:
            return "null"
        return str(node.val) + "," + preorder(node.left) + "," + preorder(node.right)
    
    return preorder(root)

def deserialize_tree(data):
    """Deserialize string back to tree"""
    def build_tree(nodes):
        val = next(nodes)
        if val == "null":
            return None
        
        node = TreeNode(int(val))
        node.left = build_tree(nodes)
        node.right = build_tree(nodes)
        return node
    
    return build_tree(iter(data.split(",")))

def morris_inorder_traversal(root):
    """Morris traversal: In-order without extra space (O(1) space)"""
    result = []
    current = root
    
    while current:
        if not current.left:
            result.append(current.val)
            current = current.right
        else:
            # Find inorder predecessor
            predecessor = current.left
            while predecessor.right and predecessor.right != current:
                predecessor = predecessor.right
            
            if not predecessor.right:
                # Create thread
                predecessor.right = current
                current = current.left
            else:
                # Remove thread
                predecessor.right = None
                result.append(current.val)
                current = current.right
    
    return result
```

## Common Variations
1. **In-order Traversal**: Left → Root → Right (BST gives sorted order)
2. **Pre-order Traversal**: Root → Left → Right (tree construction/copying)
3. **Post-order Traversal**: Left → Right → Root (deletion, calculating properties)
4. **Level-order Traversal**: BFS, process level by level
5. **Zigzag Traversal**: Alternate left-to-right and right-to-left
6. **Vertical Order**: Group by horizontal distance from root
7. **Morris Traversal**: O(1) space complexity using threading

## Example Problems
- **LeetCode 94**: Binary Tree Inorder Traversal
- **LeetCode 144**: Binary Tree Preorder Traversal
- **LeetCode 145**: Binary Tree Postorder Traversal
- **LeetCode 102**: Binary Tree Level Order Traversal
- **LeetCode 103**: Binary Tree Zigzag Level Order Traversal
- **LeetCode 297**: Serialize and Deserialize Binary Tree
- **LeetCode 987**: Vertical Order Traversal of a Binary Tree
- **LeetCode 314**: Binary Tree Vertical Order Traversal
- **LeetCode 107**: Binary Tree Level Order Traversal II