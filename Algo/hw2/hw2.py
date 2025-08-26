def dfs(graph, node, visited, traversal):
    """
    Recursive DFS that visits node and then all its neighbors
    (in the order given in the neighbor list).
    """
    visited.add(node)
    traversal.append(node)
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            dfs(graph, neighbor, visited, traversal)

def main():
    # Read the number of test cases
    T = int(input())
    
    for _ in range(T):
        # Read the number of vertices for this instance
        instance_cnt = int(input())
        
        graph = {}   # This will map each node to its list of neighbors.
        order = []   # To remember the order in which nodes are defined.
        
        # Read the vertex definitions.
        for _ in range(instance_cnt):
            # Read a whole line, split it into tokens.
            line = input().strip()
            if not line:
                continue  # Skip any empty lines.
            tokens = line.split()
            first_vertex = tokens[0]
            rest_vertices = tokens[1:]
            order.append(first_vertex)
            graph[first_vertex] = rest_vertices
        
        visited = set()   # To keep track of visited nodes.
        traversal = []    # This list will store the DFS traversal order.
        
        # Start DFS from the first node in input order.
        if order:
            dfs(graph, order[0], visited, traversal)
        
        # For any disconnected parts of the graph, continue DFS in input order.
        for node in order:
            if node not in visited:
                dfs(graph, node, visited, traversal)
        
        # Print the DFS traversal (space-separated, no trailing space).
        print(" ".join(traversal))

if __name__ == "__main__":
    main()