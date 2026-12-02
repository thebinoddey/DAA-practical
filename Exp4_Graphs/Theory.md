# Theory

- A Graph is a non-linear data structure consisting of a set of vertices (nodes) and edges (connections between nodes).

A graph is mathematically represented as:
\[G=(V,E)\]

Where:
- \(V\) = Set of vertices.
- \(E\) = Set of edges.

### BFS
Breadth First Search (BFS) is a graph traversal algorithm that visits vertices level by level, exploring all adjacent vertices before moving to the next level.

It starts from a source vertex and explores its immediate neighbours first.

#### Working:
- Start from a source vertex.
- Mark the source vertex as visited.
- Insert it into the queue.
- Remove the front vertex from the queue.
- Visit all its unvisited adjacent vertices.
- Mark them visited and insert them into the queue.
- Repeat until the queue becomes empty.


#### Time Complexity
Time	\(O(V+E)\) using adjacency lists
Space	\(O(V)\) for queue and visited array

----

### DFS
Depth First Search (DFS) is a graph traversal algorithm that explores as far as possible along one branch before backtracking.

It visits a vertex, explores one unvisited neighbour deeply, and returns when no further unvisited neighbour is available.

Data structure used: Stack (LIFO) or Recursion.

Working
- Start from a source vertex.
- Mark it as visited.
- Visit an unvisited adjacent vertex.
- Continue exploring deeper into the graph.
- If no unvisited neighbour exists, backtrack.
- Continue until all reachable vertices are visited

#### Time complexity
Time	\(O(V+E)\)
Space	\(O(V)\) for visited and recursion/stack storage


![BFS vs DFS](https://media.geeksforgeeks.org/wp-content/uploads/20240216084522/bfs-vs-dfs-(1).png)

----
### Cycle detection
A Cycle is a path in a graph that starts and ends at the same vertex without repeating other vertices.

Cycle Detection is the process of determining whether a graph contains at least one cycle.

For an undirected graph, DFS or BFS can be used to detect cycles.

Data structure used: DFS recursion/stack and a visited array.

#### Working:
- Start DFS from an unvisited vertex.
- Mark the current vertex as visited.
- Visit its adjacent vertices.
- If an adjacent vertex is unvisited, recursively explore it while recording the current vertex as its parent.
- If an adjacent vertex is already visited and is not the parent of the current vertex, a cycle exists.
- If no such edge is found, continue exploring.
- Repeat for disconnected components

#### TIme complexity
Time = O(V+E)
Space = O(V)

----

### Dijkstra
Dijkstra's Algorithm is a greedy algorithm used to find the shortest distance from a single source vertex to all other vertices in a weighted graph.

It repeatedly selects the unvisited vertex with the smallest known distance and relaxes its outgoing edges.

Data structure used: Min Priority Queue (Min Heap).

#### Working:
- Initialize the source distance to 0.
- Initialize all other vertex distances to infinity.
- Insert the source into a min-priority queue.
- Extract the vertex with the minimum distance.
- Check all its adjacent vertices.
- Relax each edge if a shorter distance is found.
- Insert the updated distance into the priority queue.
- Repeat until the priority queue


#### TIme complexity:
Time = O((V+E)log V)
Space = O(V+E)

------

## VIVA
Q1. What is a graph?
A graph is a non-linear data structure consisting of vertices and edges connecting them.

Q2. What is the difference between BFS and DFS?
BFS explores vertices level by level using a queue, whereas DFS explores deeply along one path using a stack or recursion.

Q3. Which data structure is used in BFS?
Queue (FIFO).

Q4. Which data structure is used in DFS?
Stack (LIFO) or recursion.

Q5. Which algorithm is used to find the shortest path in an unweighted graph?
BFS.

Q6. Which algorithm finds shortest paths in a weighted graph with non-negative weights?
Dijkstra's algorithm.

Q7. Can Dijkstra handle negative edge weights?
No. Dijkstra does not guarantee correct shortest paths with negative edge weights. Bellman-Ford is an alternative.

Q8. What is edge relaxation?
It is the process of checking whether a shorter path to a vertex exists through another vertex and updating its distance if necessary.

Q9. Why do we use a visited array?
To avoid processing the same vertex repeatedly and prevent infinite traversal loops.

Q10. Why is parent tracking necessary in undirected cycle detection?
Because the edge leading back to the parent is not a cycle. We must ignore that edge.

Q11. What is the time complexity of BFS and DFS?
O(V+E) using an adjacency list.

Q12. Can BFS and DFS work on disconnected graphs?
Yes, but the traversal must be started again from each unvisited vertex to cover every connected component.

Q13. What is the difference between a directed and undirected graph?
Directed edges have a specific direction, whereas undirected edges allow movement in both directions.

Q14. What is a weighted graph?
A graph in which edges have associated numerical values called weights.

Q15. What is a priority queue?
A data structure that removes elements according to priority. Dijkstra uses a min-priority queue to process the vertex with the smallest tentative distance.
