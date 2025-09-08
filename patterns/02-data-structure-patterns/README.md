# Data Structure Patterns 🏗️

> **Master data structure manipulation and optimization techniques**

These patterns focus on how different data structures enable specific algorithmic approaches. Understanding these patterns helps you choose the right data structure and implement efficient operations.

## 📋 Pattern Categories

### Linear Data Structures
| Pattern | Difficulty | Key Operations | Use Cases |
|---------|------------|----------------|-----------|
| [Stack & Queue](#stack--queue) | ⭐⭐⭐ Medium | Push/Pop, Enqueue/Dequeue | Parsing, BFS/DFS, Scheduling |
| [Linked Lists](#linked-lists) | ⭐⭐⭐ Medium | Insert, Delete, Reverse | Memory efficiency, Dynamic size |

### Non-Linear Data Structures  
| Pattern | Difficulty | Key Operations | Use Cases |
|---------|------------|----------------|-----------|
| [Tree Algorithms](#tree-algorithms) | ⭐⭐⭐⭐ Medium-Hard | Traverse, Search, Modify | Hierarchical data, Decision trees |
| [Heap & Priority Queue](#heap--priority-queue) | ⭐⭐⭐⭐ Medium-Hard | Extract-min/max, Insert | Priority systems, Top-K problems |

---

## 📚 Stack & Queue
**Core Concept**: LIFO (Stack) and FIFO (Queue) data structures for ordered processing

### When to Use Stacks
- ✅ Expression evaluation and parsing
- ✅ Parentheses/bracket matching
- ✅ Function call management (recursion simulation)
- ✅ Undo operations
- ✅ Monotonic stack for next greater/smaller element

### When to Use Queues
- ✅ Breadth-First Search (BFS)
- ✅ Level-order tree traversal
- ✅ Process scheduling
- ✅ Buffer for streaming data

### Advanced Patterns
- **Monotonic Stack**: Maintain elements in monotonic order
- **Deque (Double-ended Queue)**: Insert/delete from both ends
- **Priority Queue**: Elements with priority ordering

### 🔗 **[Go to Stack & Queue →](stack-queue/)**

---

## 🔗 Linked Lists
**Core Concept**: Dynamic data structure with nodes containing data and pointers

### When to Use
- ✅ Dynamic size requirements
- ✅ Frequent insertions/deletions at arbitrary positions
- ✅ Memory efficiency (no pre-allocated space)
- ✅ Implementation of other data structures

### Essential Techniques
- **Pointer Manipulation**: Fast/slow pointers, dummy nodes
- **Reversal**: Iterative and recursive approaches
- **Cycle Detection**: Floyd's cycle detection algorithm
- **Merging**: Merge sorted lists efficiently

### Pattern Variations
- **Singly Linked Lists**: Basic forward traversal
- **Doubly Linked Lists**: Bidirectional traversal
- **Circular Linked Lists**: Last node points to first

### 🔗 **[Go to Linked Lists →](linked-lists/)**

---

## 🌳 Tree Algorithms
**Core Concept**: Hierarchical data structure with parent-child relationships

### When to Use
- ✅ Hierarchical data representation
- ✅ Fast searching (BST: O(log n) average)
- ✅ Expression trees and syntax parsing
- ✅ Decision making processes

### Core Traversal Patterns
- **Depth-First**: Inorder, Preorder, Postorder
- **Breadth-First**: Level-order traversal
- **Morris Traversal**: O(1) space traversal

### Advanced Tree Techniques
- **Binary Search Trees**: Maintain sorted order property
- **Balanced Trees**: AVL, Red-Black trees
- **Tree Properties**: Height, diameter, path sums
- **Lowest Common Ancestor**: Find common ancestors efficiently

### 🔗 **[Go to Tree Algorithms →](tree-algorithms/)**

---

## ⛰️ Heap & Priority Queue
**Core Concept**: Complete binary tree where parent nodes have priority over children

### When to Use
- ✅ Find min/max element quickly (O(1))
- ✅ Top-K problems (K largest/smallest elements)
- ✅ Merge K sorted arrays/lists
- ✅ Scheduling with priorities
- ✅ Graph algorithms (Dijkstra's, Prim's)

### Heap Types
- **Min Heap**: Parent ≤ Children (smallest at root)
- **Max Heap**: Parent ≥ Children (largest at root)
- **Binary Heap**: Complete binary tree implementation
- **D-ary Heap**: Each node has up to D children

### Common Operations
```python
# Essential heap operations
heappush(heap, item)     # O(log n)
heappop(heap)           # O(log n) 
heapify(list)           # O(n)
nlargest(k, iterable)   # O(n + k log n)
```

### 🔗 **[Go to Heap & Priority Queue →](heap-priority-queue/)**

---

## 🎓 Learning Path for Data Structure Patterns

### Phase 1: Linear Structures (Week 1)
1. **Stack Fundamentals** (Days 1-2)
   - Basic operations, expression evaluation
   - Monotonic stack patterns
2. **Queue Fundamentals** (Days 3-4)  
   - BFS implementation, level-order traversal
   - Deque for sliding window problems
3. **Linked List Mastery** (Days 5-7)
   - Pointer manipulation, reversal techniques
   - Cycle detection and merging

### Phase 2: Non-Linear Structures (Week 2)
1. **Tree Traversals** (Days 1-3)
   - All DFS and BFS traversal methods
   - Iterative vs recursive implementations
2. **Tree Properties & Operations** (Days 4-5)
   - Height, diameter, path problems
   - Binary Search Tree operations
3. **Heap Operations** (Days 6-7)
   - Min/max heap implementation
   - Priority queue applications

## ⚡ Data Structure Selection Guide

**Choose based on primary operations:**

| Operation Priority | Recommended Structure |
|-------------------|----------------------|
| **Fast min/max access** | Heap/Priority Queue |
| **LIFO processing** | Stack |
| **FIFO processing** | Queue |
| **Dynamic insertion/deletion** | Linked List |
| **Hierarchical relationships** | Tree |
| **Range of values maintenance** | Monotonic Stack/Deque |

## 🔄 Pattern Combination Strategies

### Stack + Other Patterns
- Stack + DFS = Tree/Graph traversal
- Stack + Parsing = Expression evaluation
- Monotonic Stack + Array = Next greater element

### Heap + Other Patterns  
- Heap + Greedy = Optimal selection problems
- Heap + Graph = Shortest path algorithms
- Multiple Heaps = Median maintenance

### Tree + Other Patterns
- Tree + DP = Optimal subtree problems
- Tree + DFS = Path-based problems
- Tree + BFS = Level-based processing

## 🎯 Mastery Checklist

**Linear Structures:**
- [ ] Can implement stack and queue from scratch
- [ ] Understand when to use monotonic stack/deque
- [ ] Can manipulate linked list pointers confidently
- [ ] Can detect and handle cycles in linked lists

**Non-Linear Structures:**
- [ ] Can implement all tree traversal methods
- [ ] Can solve tree property problems (height, diameter, etc.)
- [ ] Can implement min/max heap operations
- [ ] Can use heaps for top-K and merging problems

**Integration:**
- [ ] Can choose optimal data structure for given requirements
- [ ] Can combine data structures with other algorithmic patterns
- [ ] Can analyze space-time tradeoffs of different implementations

---

**Next Step**: Progress to [Advanced Algorithms](../03-advanced-algorithms/) to learn complex problem-solving techniques that often utilize these data structures.