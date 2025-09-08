# Advanced Algorithms 🧠

> **Complex problem-solving techniques for optimization and sophisticated data processing**

These patterns represent the pinnacle of algorithmic thinking. They handle complex optimization problems, generate solution spaces, and work with intricate data relationships. Master these to tackle the most challenging interview and competitive programming problems.

## 📋 Algorithm Categories

### Optimization & Decision Making
| Pattern | Difficulty | Problem Type | Success Strategy |
|---------|------------|--------------|------------------|
| [Dynamic Programming](#dynamic-programming) | ⭐⭐⭐⭐⭐ Hard | Overlapping subproblems, optimal structure | Identify recurrence relation |
| [Greedy Algorithms](#greedy-algorithms) | ⭐⭐⭐⭐ Medium-Hard | Local optimal → Global optimal | Prove greedy choice property |

### Graph & Network Problems  
| Pattern | Difficulty | Problem Type | Success Strategy |
|---------|------------|--------------|------------------|
| [Graph Algorithms](#graph-algorithms) | ⭐⭐⭐⭐⭐ Hard | Networks, paths, connectivity | Model problem as graph |

### Solution Generation & Search
| Pattern | Difficulty | Problem Type | Success Strategy |
|---------|------------|--------------|------------------|
| [Backtracking](#backtracking) | ⭐⭐⭐⭐ Medium-Hard | Generate all valid solutions | Prune search space effectively |

### Efficient Query Processing
| Pattern | Difficulty | Problem Type | Success Strategy |
|---------|------------|--------------|------------------|
| [Range Queries](#range-queries) | ⭐⭐⭐⭐⭐ Hard | Fast range operations | Choose right data structure |

---

## 🧩 Dynamic Programming
**Core Concept**: Break complex problems into simpler overlapping subproblems, store solutions to avoid recomputation

### When to Use
- ✅ Optimization problems (min/max/count)
- ✅ Overlapping subproblems exist
- ✅ Optimal substructure property
- ✅ Multiple ways to reach same state
- ✅ Decision-making at each step affects future choices

### Problem Recognition Patterns
```
Keywords: "optimal", "minimum/maximum", "count ways", "possible"
Structure: "Given X, find optimal Y"
Recurrence: Can express f(n) in terms of f(smaller values)
```

### DP Categories
- **Linear DP**: 1D state space (Fibonacci, coin change)
- **Grid DP**: 2D state space (paths, edit distance)  
- **Interval DP**: Problems on ranges/intervals
- **Tree DP**: DP on tree structures
- **State Machine DP**: Explicit state transitions
- **Bitmask DP**: State represented as bitmask

### 🔗 **[Go to Dynamic Programming →](dynamic-programming/)**

---

## 🌐 Graph Algorithms
**Core Concept**: Model problems as graphs (vertices + edges) and apply graph theory algorithms

### When to Use
- ✅ Network/relationship problems
- ✅ Pathfinding and shortest routes
- ✅ Connectivity and component analysis
- ✅ Dependency resolution
- ✅ Flow and matching problems

### Graph Problem Categories
- **Traversal**: Visit all vertices/edges systematically
- **Shortest Path**: Find minimum cost paths
- **Connectivity**: Determine if vertices are connected
- **Topological Ordering**: Order with dependency constraints
- **Minimum Spanning Tree**: Connect all vertices with minimum cost
- **Maximum Flow**: Find maximum flow through network

### Essential Algorithms
```
Traversal: BFS, DFS, Topological Sort
Shortest Path: Dijkstra's, Bellman-Ford, Floyd-Warshall
MST: Kruskal's, Prim's
Flow: Ford-Fulkerson, Edmonds-Karp
```

### 🔗 **[Go to Graph Algorithms →](graph-algorithms/)**

---

## 🔄 Backtracking
**Core Concept**: Systematically explore solution space, backtrack when constraints violated

### When to Use
- ✅ Generate ALL possible solutions
- ✅ Solution has specific constraints/conditions
- ✅ Need to explore decision tree
- ✅ "Find all ways/combinations/permutations"

### Backtracking Categories
- **Subset Generation**: All possible subsets
- **Permutation Generation**: All arrangements
- **Combination Problems**: Choose K from N
- **Constraint Satisfaction**: N-Queens, Sudoku solving
- **Path Finding**: All paths with constraints

### Template Structure
```python
def backtrack(path, remaining_choices):
    # Base case: valid solution found
    if is_valid_solution(path):
        result.append(path.copy())
        return
    
    # Try each possible choice
    for choice in remaining_choices:
        if is_valid_choice(choice, path):
            path.append(choice)              # Make choice
            backtrack(path, updated_choices)  # Recurse
            path.pop()                       # Backtrack
```

### 🔗 **[Go to Backtracking →](backtracking/)**

---

## 🎯 Greedy Algorithms  
**Core Concept**: Make locally optimal choices at each step, hoping to achieve global optimum

### When to Use (Must satisfy greedy choice property)
- ✅ Optimization problems with greedy choice property
- ✅ Activity selection, scheduling problems
- ✅ Huffman coding, fractional knapsack
- ✅ Minimum spanning tree construction

### Greedy Strategy Types
- **Activity Selection**: Choose non-overlapping activities
- **Huffman Coding**: Build optimal prefix codes
- **Fractional Problems**: Take fractions of items
- **Graph Problems**: MST, shortest path trees
- **Interval Scheduling**: Optimize time/resource usage

### How to Verify Greedy Works
1. **Greedy Choice Property**: Local optimum leads to global optimum
2. **Optimal Substructure**: Optimal solution contains optimal subproblems  
3. **Proof by Exchange**: Show greedy solution is at least as good as any other

### 🔗 **[Go to Greedy Algorithms →](greedy/)**

---

## 📊 Range Queries
**Core Concept**: Efficiently answer queries on ranges/intervals of data

### When to Use
- ✅ Multiple queries on array ranges
- ✅ Need fast range sum/min/max queries
- ✅ Point updates with range queries
- ✅ 2D range queries (matrices)

### Data Structures for Range Queries
- **Prefix Sums**: Fast range sum queries (O(1) query, O(n) space)
- **Segment Trees**: General range queries (O(log n) query/update)
- **Fenwick Trees (BIT)**: Range sum with updates (O(log n), less space)
- **Sparse Tables**: Static range min/max queries (O(1) query)
- **Square Root Decomposition**: Balance between simplicity and efficiency

### Query Types
```
Range Sum: sum(arr[l:r+1])
Range Min/Max: min/max(arr[l:r+1])  
Range Update: arr[l:r+1] += value
Point Update: arr[i] = value
```

### 🔗 **[Go to Range Queries →](range-queries/)**

---

## 🎓 Advanced Algorithms Learning Path

### Phase 1: Foundation Building (Week 1)
1. **Greedy Introduction** (Days 1-2)
   - Activity selection, basic scheduling
   - Learn to identify greedy choice property
2. **Basic Backtracking** (Days 3-4)
   - Subset and permutation generation
   - Understanding pruning strategies
3. **Graph Traversals** (Days 5-7)
   - Master BFS and DFS thoroughly
   - Topological sorting implementation

### Phase 2: Core Mastery (Week 2-3)  
1. **Dynamic Programming Fundamentals** (Days 1-5)
   - 1D DP problems (Fibonacci, coin change)
   - 2D DP problems (paths, edit distance)
   - Memoization vs tabulation approaches
2. **Graph Algorithms** (Days 6-10)
   - Shortest path algorithms (Dijkstra's, Floyd-Warshall)
   - Minimum spanning tree (Kruskal's, Prim's)
3. **Advanced Backtracking** (Days 11-14)
   - Constraint satisfaction problems
   - Complex pruning strategies

### Phase 3: Specialized Techniques (Week 4)
1. **Advanced DP** (Days 1-3)
   - Interval DP, bitmask DP
   - State machine DP patterns
2. **Range Query Structures** (Days 4-7)
   - Segment trees and Fenwick trees
   - 2D range query problems

## ⚡ Algorithm Selection Framework

### Problem Analysis Questions
1. **What type of answer?** → Optimization (DP/Greedy), All solutions (Backtracking), Path (Graph)
2. **What constraints exist?** → Time limits favor Greedy, space limits affect DP approach
3. **What's the input structure?** → Graph relationships, array ranges, decision trees
4. **What operations are frequent?** → Queries favor Range Query structures

### Complexity Decision Matrix
| Time Limit | Space Limit | Recommended Approach |
|------------|-------------|---------------------|
| Tight | Generous | Greedy → DP → Advanced structures |
| Generous | Tight | Iterative DP → Space-optimized solutions |
| Very Tight | Very Tight | Greedy only, simple heuristics |
| Generous | Generous | Any algorithm, prioritize correctness |

## 🔗 Pattern Integration Strategies

### Cross-Pattern Combinations
- **DP + Graph**: Shortest path with states, network flow
- **Backtracking + Pruning**: Use bounds to eliminate branches early
- **Greedy + DP**: Hybrid approaches for complex optimization
- **Graph + Range Queries**: Path queries, tree-based range operations

## 🎯 Mastery Checklist

**Optimization Algorithms:**
- [ ] Can identify DP vs Greedy problems correctly
- [ ] Can write recurrence relations for DP problems
- [ ] Can implement both top-down and bottom-up DP
- [ ] Can prove greedy choice property

**Graph Algorithms:**
- [ ] Can model problems as graphs effectively  
- [ ] Can implement all major graph algorithms from scratch
- [ ] Can handle both directed and undirected graphs
- [ ] Can optimize for sparse vs dense graphs

**Search & Generate:**
- [ ] Can implement backtracking with effective pruning
- [ ] Can estimate time complexity of backtracking solutions
- [ ] Can optimize backtracking with constraint propagation

**Range Processing:**  
- [ ] Can choose appropriate range query data structure
- [ ] Can implement segment trees and Fenwick trees
- [ ] Can handle both point and range updates efficiently

**Integration:**
- [ ] Can combine multiple advanced patterns in single solution
- [ ] Can analyze trade-offs between different algorithmic approaches
- [ ] Can optimize solutions based on specific constraint patterns

---

**Graduation Milestone**: You've mastered advanced algorithms when you can tackle any competitive programming problem by recognizing the pattern, choosing the right technique, and implementing an optimal solution efficiently.