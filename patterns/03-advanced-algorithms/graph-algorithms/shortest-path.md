# Shortest Path Algorithms

## Recognition Triggers
- Find shortest/minimum cost path between nodes
- Weighted graphs (positive or negative weights)
- All-pairs shortest paths or single-source shortest paths
- Network routing, GPS navigation, or optimization problems
- Problems involving distances, costs, or minimum time
- Need to handle negative edge weights or detect negative cycles

## Core Concept
- Find the path with minimum total weight/cost between vertices
- Key insight: Different algorithms for different constraints (unweighted vs weighted, negative weights, etc.)
- Choose algorithm based on graph properties and requirements

## Time & Space Complexity
- **BFS (unweighted)**: O(V + E) time, O(V) space
- **Dijkstra**: O((V + E) log V) time, O(V) space
- **Bellman-Ford**: O(VE) time, O(V) space
- **Floyd-Warshall**: O(V³) time, O(V²) space

## Implementation Template
```python
import heapq
from collections import deque, defaultdict

def dijkstra_shortest_path(graph, start):
    """Dijkstra's algorithm for single-source shortest paths (non-negative weights)"""
    distances = defaultdict(lambda: float('inf'))
    distances[start] = 0
    previous = {}
    
    # Priority queue: (distance, node)
    pq = [(0, start)]
    visited = set()
    
    while pq:
        current_dist, current = heapq.heappop(pq)
        
        if current in visited:
            continue
        
        visited.add(current)
        
        # Check all neighbors
        for neighbor, weight in graph[current]:
            if neighbor not in visited:
                new_dist = current_dist + weight
                
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = current
                    heapq.heappush(pq, (new_dist, neighbor))
    
    return dict(distances), previous

def reconstruct_path(previous, start, target):
    """Reconstruct shortest path from previous pointers"""
    path = []
    current = target
    
    while current is not None:
        path.append(current)
        current = previous.get(current)
    
    path.reverse()
    return path if path[0] == start else []

def bellman_ford(graph, start):
    """Bellman-Ford algorithm (handles negative weights, detects negative cycles)"""
    # Initialize distances
    distances = defaultdict(lambda: float('inf'))
    distances[start] = 0
    
    # Get all vertices and edges
    vertices = set()
    edges = []
    for u in graph:
        vertices.add(u)
        for v, weight in graph[u]:
            vertices.add(v)
            edges.append((u, v, weight))
    
    # Relax edges V-1 times
    for _ in range(len(vertices) - 1):
        for u, v, weight in edges:
            if distances[u] + weight < distances[v]:
                distances[v] = distances[u] + weight
    
    # Check for negative cycles
    for u, v, weight in edges:
        if distances[u] + weight < distances[v]:
            raise ValueError("Graph contains negative cycle")
    
    return dict(distances)

def floyd_warshall(vertices, edges):
    """Floyd-Warshall algorithm for all-pairs shortest paths"""
    # Initialize distance matrix
    dist = defaultdict(lambda: defaultdict(lambda: float('inf')))
    
    # Distance from vertex to itself is 0
    for v in vertices:
        dist[v][v] = 0
    
    # Set edge weights
    for u, v, weight in edges:
        dist[u][v] = weight
    
    # Main algorithm: try all intermediate vertices
    for k in vertices:
        for i in vertices:
            for j in vertices:
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    
    # Convert to regular dict for easier use
    result = {}
    for i in vertices:
        result[i] = dict(dist[i])
    
    return result

def shortest_path_with_k_stops(flights, src, dst, k):
    """Find cheapest flight with at most k stops (Bellman-Ford variant)"""
    # Use Bellman-Ford approach with limited iterations
    prices = defaultdict(lambda: float('inf'))
    prices[src] = 0
    
    # Relax edges at most k+1 times
    for _ in range(k + 1):
        temp_prices = prices.copy()
        
        for u, v, price in flights:
            if prices[u] + price < temp_prices[v]:
                temp_prices[v] = prices[u] + price
        
        prices = temp_prices
    
    return prices[dst] if prices[dst] != float('inf') else -1

def network_delay_time(times, n, k):
    """Find time for signal to reach all nodes (Dijkstra application)"""
    # Build graph
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    
    # Run Dijkstra
    distances, _ = dijkstra_shortest_path(graph, k)
    
    # Check if all nodes are reachable
    if len(distances) != n:
        return -1
    
    return max(distances.values())

def cheapest_flights_within_k_stops(flights, src, dst, k):
    """Modified Dijkstra for flight booking with stop constraints"""
    # Priority queue: (cost, node, stops_used)
    pq = [(0, src, 0)]
    
    # Track minimum cost to reach each node with each number of stops
    visited = {}
    
    while pq:
        cost, node, stops = heapq.heappop(pq)
        
        # Skip if we've seen this (node, stops) combination with lower cost
        if (node, stops) in visited:
            continue
        visited[(node, stops)] = cost
        
        # Found destination
        if node == dst:
            return cost
        
        # Can't make more stops
        if stops > k:
            continue
        
        # Explore neighbors
        for next_node, flight_cost in flights.get(node, []):
            if (next_node, stops + 1) not in visited:
                heapq.heappush(pq, (cost + flight_cost, next_node, stops + 1))
    
    return -1

def minimum_effort_path(heights):
    """Find path with minimum maximum effort (Dijkstra on grid)"""
    rows, cols = len(heights), len(heights[0])
    
    # Priority queue: (effort, row, col)
    pq = [(0, 0, 0)]
    efforts = [[float('inf')] * cols for _ in range(rows)]
    efforts[0][0] = 0
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while pq:
        effort, row, col = heapq.heappop(pq)
        
        # Reached destination
        if row == rows - 1 and col == cols - 1:
            return effort
        
        # Skip if we've found better path
        if effort > efforts[row][col]:
            continue
        
        # Check all directions
        for dr, dc in directions:
            nr, nc = row + dr, col + dc
            
            if 0 <= nr < rows and 0 <= nc < cols:
                new_effort = max(effort, abs(heights[nr][nc] - heights[row][col]))
                
                if new_effort < efforts[nr][nc]:
                    efforts[nr][nc] = new_effort
                    heapq.heappush(pq, (new_effort, nr, nc))
    
    return -1
```

## Common Variations
1. **Unweighted Graphs**: Use BFS for O(V + E) solution
2. **Non-negative Weights**: Use Dijkstra's algorithm
3. **Negative Weights**: Use Bellman-Ford algorithm
4. **All-pairs Shortest Paths**: Use Floyd-Warshall
5. **Constrained Shortest Paths**: Modified Dijkstra with additional constraints
6. **Grid-based Shortest Paths**: Apply algorithms on 2D grids

## Example Problems
- **LeetCode 743**: Network Delay Time
- **LeetCode 787**: Cheapest Flights Within K Stops
- **LeetCode 1631**: Path With Minimum Effort
- **LeetCode 1514**: Path with Maximum Probability
- **LeetCode 1334**: Find the City With the Smallest Number of Neighbors
- **LeetCode 882**: Reachable Nodes In Subdivided Graph
- **LeetCode 1368**: Minimum Cost to Make at Least One Valid Path
- **LeetCode 1293**: Shortest Path in a Grid with Obstacles Elimination