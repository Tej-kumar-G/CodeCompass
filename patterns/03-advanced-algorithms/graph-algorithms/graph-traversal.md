# Graph Traversal Algorithms

## Recognition Triggers
- Problems involving connected components, paths, or reachability
- Need to visit all nodes or find specific paths in a graph
- Problems with relationships, dependencies, or networks
- Shortest path in unweighted graphs
- Cycle detection in directed or undirected graphs
- Topological sorting for dependency resolution

## Core Concept
- Systematically visit all vertices and edges in a graph
- Key insight: BFS explores level by level (shortest path in unweighted), DFS explores as far as possible before backtracking
- Choose BFS for shortest paths, DFS for exhaustive exploration or topological sorting

### 📊 Visual Learning Resources
- **Graph Traversal Visualization**: [VisuAlgo Graph Traversal](https://visualgo.net/en/dfsbfs)
- **Interactive BFS/DFS**: [Graph Traversal Animations](https://www.cs.usfca.edu/~galles/visualization/BFS.html)
- **Complete Guide**: [GeeksforGeeks BFS vs DFS](https://www.geeksforgeeks.org/difference-between-bfs-and-dfs/)

```
Visual Example Graph:
    A ——— B
    |     |
    |     |
    C ——— D

BFS from A: A → B → C → D  (level by level)
DFS from A: A → B → D → C  (go deep first)

BFS Queue: [A] → [B,C] → [C,D] → [D] → []
DFS Stack: [A] → [B,C] → [D,C] → [C] → []
```

## Time & Space Complexity
- **Time**: O(V + E) where V is vertices and E is edges
- **Space**: O(V) for visited array and recursion stack/queue

## Implementation Template
```python
from collections import deque, defaultdict

def bfs_traversal(graph, start):
    """Breadth-First Search traversal"""
    visited = set()
    queue = deque([start])
    result = []
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            # Add all unvisited neighbors
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return result

def dfs_traversal_recursive(graph, start, visited=None):
    """Depth-First Search traversal (recursive)"""
    if visited is None:
        visited = set()
    
    visited.add(start)
    result = [start]
    
    for neighbor in graph[start]:
        if neighbor not in visited:
            result.extend(dfs_traversal_recursive(graph, neighbor, visited))
    
    return result

def dfs_traversal_iterative(graph, start):
    """Depth-First Search traversal (iterative)"""
    visited = set()
    stack = [start]
    result = []
    
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            # Add neighbors in reverse order for consistent ordering
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return result

def shortest_path_bfs(graph, start, target):
    """Find shortest path in unweighted graph using BFS"""
    if start == target:
        return [start]
    
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        node, path = queue.popleft()
        
        for neighbor in graph[node]:
            if neighbor == target:
                return path + [neighbor]
            
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return []  # No path found

def connected_components_dfs(graph):
    """Find all connected components using DFS"""
    visited = set()
    components = []
    
    def dfs(node, component):
        visited.add(node)
        component.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor, component)
    
    for node in graph:
        if node not in visited:
            component = []
            dfs(node, component)
            components.append(component)
    
    return components

def has_cycle_undirected(graph):
    """Detect cycle in undirected graph using DFS"""
    visited = set()
    
    def dfs(node, parent):
        visited.add(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:  # Back edge found
                return True
        
        return False
    
    for node in graph:
        if node not in visited:
            if dfs(node, -1):
                return True
    
    return False

def has_cycle_directed(graph):
    """Detect cycle in directed graph using DFS with colors"""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = defaultdict(int)
    
    def dfs(node):
        if color[node] == GRAY:  # Back edge found
            return True
        if color[node] == BLACK:
            return False
        
        color[node] = GRAY  # Mark as being processed
        
        for neighbor in graph[node]:
            if dfs(neighbor):
                return True
        
        color[node] = BLACK  # Mark as completed
        return False
    
    for node in graph:
        if color[node] == WHITE:
            if dfs(node):
                return True
    
    return False

def topological_sort_dfs(graph):
    """Topological sort using DFS"""
    visited = set()
    stack = []
    
    def dfs(node):
        visited.add(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
        
        stack.append(node)  # Add after visiting all neighbors
    
    for node in graph:
        if node not in visited:
            dfs(node)
    
    return stack[::-1]  # Reverse to get topological order

def topological_sort_kahns(graph, in_degree):
    """Topological sort using Kahn's algorithm (BFS-based)"""
    queue = deque([node for node in graph if in_degree[node] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == len(graph) else []  # Empty if cycle exists
```

## Common Variations
1. **BFS Applications**: Shortest path, level-order traversal, minimum steps
2. **DFS Applications**: Path finding, topological sort, strongly connected components
3. **Cycle Detection**: Different approaches for directed vs undirected graphs
4. **Connected Components**: Using either BFS or DFS
5. **Bipartite Check**: BFS/DFS with 2-coloring
6. **Bridge/Articulation Points**: Advanced DFS with timestamps

## Example Problems
- **LeetCode 200**: Number of Islands
- **LeetCode 133**: Clone Graph
- **LeetCode 207**: Course Schedule
- **LeetCode 210**: Course Schedule II
- **LeetCode 785**: Is Graph Bipartite?
- **LeetCode 127**: Word Ladder
- **LeetCode 695**: Max Area of Island
- **LeetCode 547**: Number of Provinces
- **LeetCode 994**: Rotting Oranges
- **LeetCode 721**: Accounts Merge