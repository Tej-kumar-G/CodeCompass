# DSA Pattern Quick Reference 🚀

> **The fastest way to identify and access the right pattern for your problem**

## ⚡ Lightning Pattern Identification

### By Problem Keywords (30-second lookup)

| Problem Contains... | Pattern | Category | Confidence |
|-------------------|---------|----------|------------|
| **"pair", "triplet", "two sum"** | Two Pointers | Foundational | 95% |
| **"frequency", "count", "anagram"** | Hashing | Foundational | 90% |
| **"sorted array", "search"** | Binary Search | Foundational | 85% |
| **"substring", "subarray", "window"** | Sliding Window | Foundational | 80% |
| **"parentheses", "valid", "parse"** | Stack | Data Structure | 90% |
| **"level order", "BFS", "shortest unweighted"** | Queue/BFS | Data Structure | 85% |
| **"reverse", "cycle", "merge lists"** | Linked List | Data Structure | 80% |
| **"binary tree", "traverse", "ancestor"** | Tree Algorithms | Data Structure | 85% |
| **"top k", "kth", "merge k"** | Heap | Data Structure | 90% |
| **"optimal", "minimum", "maximum", "count ways"** | Dynamic Programming | Advanced | 80% |
| **"shortest path", "network", "graph"** | Graph Algorithms | Advanced | 85% |
| **"all possible", "generate", "combinations"** | Backtracking | Advanced | 85% |
| **"activity", "interval", "schedule"** | Greedy | Advanced | 75% |
| **"range sum", "range query", "interval"** | Range Queries | Advanced | 80% |

---

## 🎯 By Input/Output Characteristics

### Input Type → Primary Patterns
```
Sorted Array        → Binary Search, Two Pointers
Unsorted Array      → Hashing, Sorting + Pattern
String             → Sliding Window, Hashing, Stack
Tree/Binary Tree   → Tree Algorithms (DFS/BFS)
Graph/Network      → Graph Algorithms
Matrix             → DFS/BFS, Dynamic Programming
Intervals          → Sorting + Greedy, Range Queries
```

### Output Type → Algorithm Class
```
Single Value (min/max/count)     → DP, Greedy, Heap
Boolean (exists/valid)           → Hashing, Two Pointers, Stack
All Solutions                    → Backtracking, DFS
Optimal Path/Sequence            → DP, Graph Algorithms
Transformed Structure            → Linked List, Tree Algorithms
```

---

## ⏱️ By Time/Space Constraints

### Optimization Priority → Pattern Choice
```
Speed Critical (tight time)      → Greedy > Hashing > Two Pointers
Space Critical (low memory)      → Two Pointers > Binary Search > Greedy  
Balanced (both important)        → DP > Sliding Window > Tree Algorithms
Correctness Critical            → Backtracking > Graph Algorithms > DP
```

### Complexity Requirements → Algorithm
```
Need O(1) access                → Hashing
Need O(log n) search            → Binary Search, Heap
Need O(n) single pass           → Two Pointers, Sliding Window
O(n log n) acceptable           → Sorting + Pattern, Heap operations
O(n²) acceptable               → 2D DP, nested loops with optimization
O(2^n) acceptable              → Backtracking (small n)
```

---

## 🔄 Pattern Combination Signals

### When to Combine Patterns
```
"Optimize subarray/substring"           → Sliding Window + Hashing
"Find in sorted with condition"         → Binary Search + Two Pointers  
"Tree paths with optimization"          → Tree Algorithms + DP
"Graph with shortest/optimal"           → Graph Algorithms + DP/Heap
"Generate valid sequences"              → Backtracking + Stack (validation)
"Range operations with updates"         → Range Queries + appropriate updates
```

---

## 🎲 Decision Tree (30-second pattern selection)

```
START: Read problem statement
   ↓
Is data SORTED?
├─ YES → Try Binary Search or Two Pointers
└─ NO → Continue
   ↓
Need FAST LOOKUPS?
├─ YES → Use Hashing
└─ NO → Continue
   ↓
Working with SUBARRAYS/SUBSTRINGS?
├─ YES → Try Sliding Window
└─ NO → Continue
   ↓
Is it a TREE/GRAPH problem?
├─ YES → Graph Algorithms or Tree Algorithms
└─ NO → Continue
   ↓
Need ALL POSSIBLE solutions?
├─ YES → Backtracking
└─ NO → Continue
   ↓
Is it an OPTIMIZATION problem?
├─ YES → Dynamic Programming or Greedy
└─ NO → Continue
   ↓
Need efficient RANGE OPERATIONS?
├─ YES → Range Queries
└─ NO → Use appropriate data structure pattern
```

---

## 📂 Direct Pattern Access

### 🟢 Beginner-Friendly (Start Here)
- **[Two Pointers](01-foundational-patterns/two-pointers/)** - Array/string processing
- **[Hashing](01-foundational-patterns/hashing/)** - Fast lookups and counting
- **[Binary Search](01-foundational-patterns/searching/)** - Sorted data searching
- **[Sliding Window](01-foundational-patterns/sliding-window/)** - Subarray optimization

### 🟡 Intermediate Level  
- **[Stack & Queue](02-data-structure-patterns/stack-queue/)** - LIFO/FIFO processing
- **[Linked Lists](02-data-structure-patterns/linked-lists/)** - Pointer manipulation
- **[Tree Algorithms](02-data-structure-patterns/tree-algorithms/)** - Tree traversal/properties
- **[Heap & Priority Queue](02-data-structure-patterns/heap-priority-queue/)** - Priority operations

### 🔴 Advanced Level
- **[Dynamic Programming](03-advanced-algorithms/dynamic-programming/)** - Complex optimization
- **[Graph Algorithms](03-advanced-algorithms/graph-algorithms/)** - Network problems
- **[Backtracking](03-advanced-algorithms/backtracking/)** - Generate all solutions
- **[Greedy Algorithms](03-advanced-algorithms/greedy/)** - Local optimal choices
- **[Range Queries](03-advanced-algorithms/range-queries/)** - Efficient range operations

---

## 🏆 Interview Success Formula

### Phase 1: Problem Understanding (30 seconds)
1. Identify input/output types
2. Note constraints and edge cases  
3. Check for sorted data or special properties

### Phase 2: Pattern Recognition (30 seconds)  
1. Use keyword matching from table above
2. Apply decision tree for systematic selection
3. Consider pattern combinations if needed

### Phase 3: Implementation (Remaining time)
1. Navigate to pattern directory using links above
2. Adapt template to specific problem requirements
3. Test with edge cases and optimize if needed

---

## 🎯 Pattern Mastery Checklist

**Quick Recognition Skills:**
- [ ] Can identify pattern from keywords in under 30 seconds
- [ ] Can navigate to correct pattern directory immediately  
- [ ] Can adapt pattern templates to specific problems
- [ ] Can identify when to combine multiple patterns

**Implementation Confidence:**
- [ ] Can implement any foundational pattern from memory
- [ ] Can work with data structure patterns efficiently
- [ ] Can tackle advanced algorithms with systematic approach
- [ ] Can optimize solutions based on constraint analysis

---

**💡 Pro Tip**: Bookmark this page! Use it during problem-solving sessions to quickly navigate to the right pattern and maintain momentum during interviews or contests.