from collections import deque, defaultdict


class Graph:
    """
    Graph representation using adjacency list.
    """
    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u, v, directed=False):
        """Add edge between vertices u and v."""
        self.graph[u].append(v)
        self.vertices.add(u)
        self.vertices.add(v)
        if not directed:
            self.graph[v].append(u)
    
    def get_neighbors(self, vertex):
        """Get neighbors of a vertex."""
        return self.graph[vertex]
    
    def get_vertices(self):
        """Get all vertices in the graph."""
        return list(self.vertices)


def bfs_traversal(graph, start):
    """
    Breadth-First Search traversal of a graph.
    
    Args:
        graph: Graph - Graph object
        start: Any - Starting vertex
    
    Returns:
        List: BFS traversal order
    
    Time Complexity: O(V + E) where V is vertices, E is edges
    Space Complexity: O(V)
    """
    if start not in graph.vertices:
        return []
    
    visited = set()
    queue = deque([start])
    result = []
    
    while queue:
        vertex = queue.popleft()
        
        if vertex not in visited:
            visited.add(vertex)
            result.append(vertex)
            
            # Add unvisited neighbors to queue
            for neighbor in graph.get_neighbors(vertex):
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return result


def dfs_traversal_recursive(graph, start):
    """
    Depth-First Search traversal using recursion.
    
    Args:
        graph: Graph - Graph object
        start: Any - Starting vertex
    
    Returns:
        List: DFS traversal order
    
    Time Complexity: O(V + E)
    Space Complexity: O(V) for recursion stack
    """
    if start not in graph.vertices:
        return []
    
    visited = set()
    result = []
    
    def dfs_helper(vertex):
        visited.add(vertex)
        result.append(vertex)
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                dfs_helper(neighbor)
    
    dfs_helper(start)
    return result


def dfs_traversal_iterative(graph, start):
    """
    Depth-First Search traversal using stack (iterative).
    
    Args:
        graph: Graph - Graph object
        start: Any - Starting vertex
    
    Returns:
        List: DFS traversal order
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    if start not in graph.vertices:
        return []
    
    visited = set()
    stack = [start]
    result = []
    
    while stack:
        vertex = stack.pop()
        
        if vertex not in visited:
            visited.add(vertex)
            result.append(vertex)
            
            # Add neighbors to stack (reverse order for consistent traversal)
            neighbors = graph.get_neighbors(vertex)
            for neighbor in reversed(neighbors):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return result


def find_shortest_path_bfs(graph, start, end):
    """
    Find shortest path between two vertices using BFS.
    
    Args:
        graph: Graph - Graph object
        start: Any - Start vertex
        end: Any - End vertex
    
    Returns:
        List: Shortest path from start to end, empty if no path
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    if start not in graph.vertices or end not in graph.vertices:
        return []
    
    if start == end:
        return [start]
    
    visited = set()
    queue = deque([(start, [start])])
    
    while queue:
        vertex, path = queue.popleft()
        
        if vertex in visited:
            continue
        
        visited.add(vertex)
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor == end:
                return path + [neighbor]
            
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))
    
    return []  # No path found


def is_connected(graph):
    """
    Check if graph is connected using DFS.
    
    Args:
        graph: Graph - Graph object
    
    Returns:
        bool: True if graph is connected
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    vertices = graph.get_vertices()
    if not vertices:
        return True
    
    # Start DFS from any vertex
    start_vertex = vertices[0]
    visited = set()
    stack = [start_vertex]
    
    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.add(vertex)
            for neighbor in graph.get_neighbors(vertex):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    # Graph is connected if all vertices are visited
    return len(visited) == len(vertices)


def find_connected_components(graph):
    """
    Find all connected components in an undirected graph.
    
    Args:
        graph: Graph - Graph object
    
    Returns:
        List[List]: List of connected components
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    visited = set()
    components = []
    
    def dfs_component(vertex, component):
        visited.add(vertex)
        component.append(vertex)
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                dfs_component(neighbor, component)
    
    for vertex in graph.get_vertices():
        if vertex not in visited:
            component = []
            dfs_component(vertex, component)
            components.append(component)
    
    return components


def has_cycle_undirected(graph):
    """
    Detect cycle in undirected graph using DFS.
    
    Args:
        graph: Graph - Undirected graph object
    
    Returns:
        bool: True if graph has a cycle
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    visited = set()
    
    def dfs_cycle_check(vertex, parent):
        visited.add(vertex)
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                if dfs_cycle_check(neighbor, vertex):
                    return True
            elif parent != neighbor:
                # Back edge found (not to parent) - cycle detected
                return True
        
        return False
    
    # Check each component
    for vertex in graph.get_vertices():
        if vertex not in visited:
            if dfs_cycle_check(vertex, None):
                return True
    
    return False


def has_cycle_directed(graph):
    """
    Detect cycle in directed graph using DFS with color coding.
    
    Args:
        graph: Graph - Directed graph object
    
    Returns:
        bool: True if graph has a cycle
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    # Color coding: WHITE (0) = unvisited, GRAY (1) = visiting, BLACK (2) = visited
    color = {vertex: 0 for vertex in graph.get_vertices()}
    
    def dfs_cycle_check(vertex):
        if color[vertex] == 1:  # GRAY - back edge found
            return True
        if color[vertex] == 2:  # BLACK - already processed
            return False
        
        color[vertex] = 1  # Mark as GRAY (visiting)
        
        for neighbor in graph.get_neighbors(vertex):
            if dfs_cycle_check(neighbor):
                return True
        
        color[vertex] = 2  # Mark as BLACK (visited)
        return False
    
    # Check each unvisited vertex
    for vertex in graph.get_vertices():
        if color[vertex] == 0 and dfs_cycle_check(vertex):
            return True
    
    return False


def topological_sort_dfs(graph):
    """
    Perform topological sort on directed acyclic graph using DFS.
    
    Args:
        graph: Graph - Directed acyclic graph object
    
    Returns:
        List: Topologically sorted vertices, empty if cycle exists
    
    Time Complexity: O(V + E)
    Space Complexity: O(V)
    """
    # First check if graph has cycle
    if has_cycle_directed(graph):
        return []  # Cannot topologically sort graph with cycle
    
    visited = set()
    result = []
    
    def dfs_topo(vertex):
        visited.add(vertex)
        
        for neighbor in graph.get_neighbors(vertex):
            if neighbor not in visited:
                dfs_topo(neighbor)
        
        # Add vertex to result after visiting all its neighbors
        result.append(vertex)
    
    # Visit all vertices
    for vertex in graph.get_vertices():
        if vertex not in visited:
            dfs_topo(vertex)
    
    # Return vertices in reverse order
    return result[::-1]


if __name__ == "__main__":
    print("=== Graph Traversal Tests ===")
    
    # Create test graph
    print("1. Creating Test Graph:")
    g = Graph()
    edges = [(0, 1), (0, 2), (1, 2), (2, 0), (2, 3), (3, 3)]
    for u, v in edges:
        g.add_edge(u, v, directed=False)
    
    print(f"Graph edges: {edges}")
    print(f"Vertices: {sorted(g.get_vertices())}")
    
    # Test BFS traversal
    print("\n2. BFS Traversal:")
    bfs_result = bfs_traversal(g, 2)
    print(f"BFS from vertex 2: {bfs_result}")
    assert len(bfs_result) == 4
    assert bfs_result[0] == 2  # Should start with 2
    print("✓ BFS traversal works correctly")
    
    # Test DFS traversal (recursive)
    print("\n3. DFS Traversal (Recursive):")
    dfs_recursive_result = dfs_traversal_recursive(g, 2)
    print(f"DFS (recursive) from vertex 2: {dfs_recursive_result}")
    assert len(dfs_recursive_result) == 4
    assert dfs_recursive_result[0] == 2
    print("✓ DFS recursive traversal works correctly")
    
    # Test DFS traversal (iterative)
    print("\n4. DFS Traversal (Iterative):")
    dfs_iterative_result = dfs_traversal_iterative(g, 2)
    print(f"DFS (iterative) from vertex 2: {dfs_iterative_result}")
    assert len(dfs_iterative_result) == 4
    assert dfs_iterative_result[0] == 2
    print("✓ DFS iterative traversal works correctly")
    
    # Test shortest path
    print("\n5. Shortest Path (BFS):")
    path = find_shortest_path_bfs(g, 0, 3)
    print(f"Shortest path from 0 to 3: {path}")
    assert path == [0, 2, 3]  # 0 -> 2 -> 3
    
    path_same = find_shortest_path_bfs(g, 1, 1)
    print(f"Path from 1 to 1: {path_same}")
    assert path_same == [1]
    print("✓ Shortest path works correctly")
    
    # Test connectivity
    print("\n6. Graph Connectivity:")
    is_conn = is_connected(g)
    print(f"Is graph connected? {is_conn}")
    assert is_conn == True
    print("✓ Connectivity check works correctly")
    
    # Test connected components with disconnected graph
    print("\n7. Connected Components:")
    g2 = Graph()
    # Create disconnected graph: 0-1-2 and 3-4
    g2.add_edge(0, 1)
    g2.add_edge(1, 2)
    g2.add_edge(3, 4)
    
    components = find_connected_components(g2)
    print(f"Connected components: {components}")
    assert len(components) == 2
    print("✓ Connected components works correctly")
    
    # Test cycle detection in undirected graph
    print("\n8. Cycle Detection (Undirected):")
    has_cycle = has_cycle_undirected(g)
    print(f"Does undirected graph have cycle? {has_cycle}")
    assert has_cycle == True  # 0-1-2-0 forms a cycle
    
    # Test with tree (no cycle)
    tree = Graph()
    tree.add_edge(0, 1)
    tree.add_edge(0, 2)
    tree.add_edge(1, 3)
    has_cycle_tree = has_cycle_undirected(tree)
    print(f"Does tree have cycle? {has_cycle_tree}")
    assert has_cycle_tree == False
    print("✓ Undirected cycle detection works correctly")
    
    # Test cycle detection in directed graph
    print("\n9. Cycle Detection (Directed):")
    directed_g = Graph()
    directed_g.add_edge(0, 1, directed=True)
    directed_g.add_edge(1, 2, directed=True)
    directed_g.add_edge(2, 0, directed=True)  # Creates cycle
    
    has_directed_cycle = has_cycle_directed(directed_g)
    print(f"Does directed graph have cycle? {has_directed_cycle}")
    assert has_directed_cycle == True
    
    # Test DAG (no cycle)
    dag = Graph()
    dag.add_edge(0, 1, directed=True)
    dag.add_edge(0, 2, directed=True)
    dag.add_edge(1, 3, directed=True)
    dag.add_edge(2, 3, directed=True)
    
    has_dag_cycle = has_cycle_directed(dag)
    print(f"Does DAG have cycle? {has_dag_cycle}")
    assert has_dag_cycle == False
    print("✓ Directed cycle detection works correctly")
    
    # Test topological sort
    print("\n10. Topological Sort:")
    topo_order = topological_sort_dfs(dag)
    print(f"Topological order of DAG: {topo_order}")
    assert topo_order[0] == 0  # 0 has no incoming edges
    assert topo_order[-1] == 3  # 3 has no outgoing edges
    print("✓ Topological sort works correctly")
    
    # Test topological sort with cycle
    topo_cycle = topological_sort_dfs(directed_g)
    print(f"Topological sort of graph with cycle: {topo_cycle}")
    assert topo_cycle == []  # Should return empty for cyclic graph
    print("✓ Topological sort handles cycles correctly")
    
    print("\n✅ All graph traversal tests passed!")