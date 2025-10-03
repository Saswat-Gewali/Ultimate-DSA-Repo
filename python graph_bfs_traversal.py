"""
Graph Data Structure and Breadth-First Search (BFS) Traversal

This script provides a simple, self-contained implementation of an undirected
Graph using an adjacency list (dictionary). It includes the Breadth-First Search
algorithm, which is used to find the shortest path between two nodes in an
unweighted graph.

It is dependency-free and uses only Python's built-in collections.

Usage:
    python graph_bfs_traversal.py
    (Run directly to see the sample graph traversal.)
"""

from collections import deque
from typing import Dict, Set, List, Any, Optional

class Graph:
    """
    Represents an undirected graph using an adjacency list.
    """
    def __init__(self):
        # Adjacency list: node -> set of neighbors
        self.adj_list: Dict[Any, Set[Any]] = {}

    def add_node(self, node: Any):
        """Adds a node to the graph if it doesn't already exist."""
        if node not in self.adj_list:
            self.adj_list[node] = set()

    def add_edge(self, node1: Any, node2: Any):
        """Adds an undirected edge between node1 and node2."""
        self.add_node(node1)
        self.add_node(node2)

        # Since it's an undirected graph, add edges in both directions
        self.adj_list[node1].add(node2)
        self.adj_list[node2].add(node1)

    def bfs_traverse(self, start_node: Any) -> List[Any]:
        """
        Performs a Breadth-First Search (BFS) traversal starting from a given node.

        BFS explores all neighbors at the current depth before moving to the next depth.

        Args:
            start_node: The node to begin the traversal from.

        Returns:
            List[Any]: The nodes in the order they were visited.
        """
        if start_node not in self.adj_list:
            print(f"Error: Start node '{start_node}' not found in the graph.")
            return []

        visited: Set[Any] = set()
        queue: deque = deque([start_node]) # Queue for BFS
        traversal_order: List[Any] = []

        visited.add(start_node)

        while queue:
            # Dequeue a vertex from the queue
            current_node = queue.popleft()
            traversal_order.append(current_node)

            # Get all adjacent vertices of the dequeued vertex.
            # If an adjacent vertex has not been visited, mark it visited
            # and enqueue it.
            for neighbor in sorted(list(self.adj_list[current_node])):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal_order

    def find_shortest_path(self, start_node: Any, end_node: Any) -> Optional[List[Any]]:
        """
        Finds the shortest path between two nodes in an unweighted graph using BFS.

        Args:
            start_node: The starting node.
            end_node: The target node.

        Returns:
            Optional[List[Any]]: A list of nodes representing the path, or None if no path exists.
        """
        if start_node not in self.adj_list or end_node not in self.adj_list:
            return None

        # Queue stores nodes to visit
        queue: deque = deque([start_node])
        
        # Dictionary to reconstruct the path: child -> parent
        parent_map: Dict[Any, Optional[Any]] = {start_node: None}
        
        visited: Set[Any] = {start_node}

        while queue:
            current_node = queue.popleft()

            if current_node == end_node:
                # Path found, reconstruct it by backtracking from the end_node
                path = []
                temp_node = end_node
                while temp_node is not None:
                    path.append(temp_node)
                    temp_node = parent_map.get(temp_node)
                
                return path[::-1] # Reverse the path to get start-to-end order

            for neighbor in sorted(list(self.adj_list[current_node])):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent_map[neighbor] = current_node
                    queue.append(neighbor)
        
        return None # Path not found


def main():
    """Demonstrates the usage of the Graph and BFS functions."""
    
    print("--- Graph and Breadth-First Search (BFS) Demonstration ---")
    
    # 1. Create a sample graph
    g = Graph()
    
    # Adding nodes
    g.add_node("A")
    g.add_node("B")
    g.add_node("C")
    g.add_node("D")
    g.add_node("E")
    g.add_node("F")
    g.add_node("G")
    
    # Adding edges
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    g.add_edge("B", "D")
    g.add_edge("C", "E")
    g.add_edge("D", "F")
    g.add_edge("E", "G")
    g.add_edge("F", "G")
    g.add_edge("B", "E") # A short circuit for path finding

    print("\nAdjacency List:")
    for node, neighbors in g.adj_list.items():
        print(f"  {node}: {sorted(list(neighbors))}")
        
    # 2. Perform BFS Traversal
    start_node = "A"
    print(f"\n--- BFS Traversal starting from '{start_node}' ---")
    traversal_path = g.bfs_traverse(start_node)
    print(f"Traversal Order: {traversal_path}") # Expected: A, B, C, D, E, F, G

    # 3. Find Shortest Path
    start_path = "A"
    end_path = "G"
    print(f"\n--- Shortest Path (BFS) from '{start_path}' to '{end_path}' ---")
    shortest_path = g.find_shortest_path(start_path, end_path)
    
    if shortest_path:
        print(f"Shortest Path Found: {' -> '.join(shortest_path)}")
        # Expected path is A -> B -> E -> G (length 3), not A -> C -> E -> G (also length 3)
        # or A -> B -> D -> F -> G (length 4)
    else:
        print(f"No path found between {start_path} and {end_path}.")

    # 4. Find Path in Disconnected Graph (Should be None)
    print("\n--- Shortest Path (BFS) from 'A' to 'X' (Disconnected) ---")
    shortest_path_disconnected = g.find_shortest_path("A", "X")
    if shortest_path_disconnected:
        print(f"Path Found: {' -> '.join(shortest_path_disconnected)}")
    else:
        print("Path Not Found (Correctly handled missing node/connection).")


if __name__ == "__main__":
    main()
