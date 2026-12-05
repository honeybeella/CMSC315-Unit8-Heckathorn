# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explored graph traversal using Breadth-First Search (BFS). I created a graph using an adjacency list to represent a network of cats connected through shared interests and personalities. I implemented BFS in Python using a queue to visit each connected node level by level.

## Learning Objectives

- Represented graphs using adjacency lists.
- Implemented BFS.
- Used queues in graph traversal.
- Analyzed graph traversal behavior.

## Requirements

### 1. Create a Graph

I created an adjacency list containing six cats: Kona, Pele, Maui, Princess, Cheddar, and Eggroll. Each cat represented a node, while the connections between cats represented shared interests, personalities, or habits.

### 2. Perform BFS Traversal

I implemented Breadth-First Search using Python's `deque` collection. The algorithm used a queue to manage the traversal order and a visited set to prevent revisiting nodes.

I started the traversal with Kona and displayed the order in which the connected cats were visited.

### 3. Add Nodes or Edges

I added a seventh cat named Pumpkin and connected it to Maui. I then performed BFS again to demonstrate how adding another node affected the traversal results.

### 4. Demonstrate Edge Cases

I tested three edge cases:

- Missing starting node: The algorithm returned an empty list when the requested starting cat did not exist.
- Single-node graph: The algorithm successfully visited Whiskers without encountering any neighboring nodes.
- Empty graph: The algorithm returned an empty list when no nodes were available.

### 5. Analyze BFS Behavior

BFS used a First In, First Out (FIFO) queue to visit neighboring nodes before moving farther through the graph. The visited set prevented duplicate visits and helped avoid infinite loops when nodes were connected in both directions.

The algorithm had a time complexity of O(V + E), where V represented the number of vertices and E represented the number of edges.

### 6. Create a Real-World Graph Example

I used a cat connection network to demonstrate how graph traversal could support a recommendation system. For example, a system could recommend other cats based on shared interests or personalities. BFS could identify the closest connections first, while DFS could explore longer chains of relationships.

## Discussion Board Reflection

Completing this assignment helped me understand how graphs represent relationships and how BFS uses a queue to move through connected nodes. I learned how an adjacency list organizes connections and why keeping track of visited nodes is important when working with graphs.

One challenge was understanding how the queue determined the order in which nodes were visited. I worked through this by following the traversal step by step and observing how each neighboring node was added to the queue. Testing additional nodes and edge cases also helped me understand how the algorithm handled different situations.

BFS and DFS both traverse graphs, but they approach the process differently. BFS explores neighboring nodes level by level, making it useful for finding the shortest path in an unweighted graph or identifying nearby connections in a recommendation system. DFS follows one path as deeply as possible before backtracking, making it useful for exploring connected components or discovering less obvious relationships. I found it helpful to see how choosing a different traversal strategy could change the results depending on what a program needed to accomplish.
