
"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Check whether the starting node exists in the graph.
    if start not in graph:
        return []

    # A queue uses FIFO (First In, First Out) ordering.
    # This allows BFS to visit the closest neighbors first.
    queue = deque([start])

    # Keep track of visited cats to prevent revisiting nodes.
    visited = {start}

    # Store the order in which cats are visited.
    traversal_order = []

    while queue:
        # Remove the first cat added to the queue.
        current = queue.popleft()

        # Add the current cat to the traversal results.
        traversal_order.append(current)

        # Add unvisited neighboring cats to the queue.
        # This allows BFS to explore one level at a time.
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS explores neighboring nodes level by level.
    # DFS instead follows one path as deeply as possible
    # before returning to explore other paths.
    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Each node represents a cat.
    # Connections represent cats that share similar interests,
    # personalities, or habits.
    graph = {
        "Kona": ["Pele", "Maui"],
        "Pele": ["Kona", "Princess", "Cheddar"],
        "Maui": ["Kona", "Eggroll"],
        "Princess": ["Pele", "Eggroll"],
        "Cheddar": ["Pele", "Eggroll"],
        "Eggroll": ["Maui", "Princess", "Cheddar"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    # Display each cat and its connected neighbors.
    for cat, neighbors in graph.items():
        print(f"{cat} -> {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Start the traversal with Kona.
    start_node = "Kona"
    result = bfs(graph, start_node)

    print(f"Starting Cat: {start_node}")
    print("Traversal Order:", " -> ".join(result))

    # Add a new cat named Pumpkin to the graph.
    # Pumpkin shares similar interests with Maui.
    graph["Pumpkin"] = ["Maui"]
    graph["Maui"].append("Pumpkin")

    print("\n=== UPDATED BFS TRAVERSAL ===")

    updated_result = bfs(graph, start_node)

    print("Added Cat: Pumpkin")
    print("Updated Traversal Order:", " -> ".join(updated_result))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Start from a cat that does not exist.
    # BFS returns an empty list instead of causing an error.
    print("\nEdge Case 1: Missing Starting Node")
    print("Traversal:", bfs(graph, "Unknown Cat"))

    # Edge Case 2: A graph containing only one cat.
    # BFS visits the starting cat and stops because
    # there are no neighboring cats to visit.
    single_cat_graph = {
        "Whiskers": []
    }

    print("\nEdge Case 2: Single-Node Graph")
    print("Traversal:", bfs(single_cat_graph, "Whiskers"))

    # Edge Case 3: An empty graph.
    # BFS returns an empty list because no starting node exists.
    empty_graph = {}

    print("\nEdge Case 3: Empty Graph")
    print("Traversal:", bfs(empty_graph, "Kona"))


if __name__ == "__main__":
    main()
