
from collections import deque

def BFS(graph, start):
    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)


def DFS(graph, vertex, visited):
    visited.add(vertex)
    print(vertex, end=" ")

    for neighbour in graph[vertex]:
        if neighbour not in visited:
            DFS(graph, neighbour, visited)


def has_cycle(graph):
    visited = set()

    def DFS(vertex, parent):
        visited.add(vertex)

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                if DFS(neighbour, vertex):
                    return True

            elif neighbour != parent:
                return True

        return False

    for vertex in graph:
        if vertex not in visited:
            if DFS(vertex, -1):
                return True

    return False


import heapq

def dijkstra(graph, start):
    distance = {v: float('inf') for v in graph}
    distance[start] = 0

    pq = [(0, start)]

    while pq:
        dist, vertex = heapq.heappop(pq)

        if dist > distance[vertex]:
            continue

        for neighbour, weight in graph[vertex]:
            new_dist = dist + weight

            if new_dist < distance[neighbour]:
                distance[neighbour] = new_dist
                heapq.heappush(pq, (new_dist, neighbour))

    return distance


graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1, 3],
    3: [2]
}
#DFS
print("DFS Traversal:")
DFS(graph, 0, set())

#BFS
print("BFS Traversal:")
BFS(graph, 0)

#Cycle detection
if has_cycle(graph):
    print("Cycle exists")
else:
    print("No cycle exists")

#Dijkstra
graph1 = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}

result = dijkstra(graph, 0)

print("Shortest Distances:")
for vertex, dist in result.items():
    print(vertex, ":", dist)


#===================================
#output

# DFS Traversal:
# 0 1 3 4 5 2

# BFS Traversal:
# 0 1 2 3 4 5


# Cycle exists

# Shortest Distances:
# 0 : 0
# 1 : 3
# 2 : 1
# 3 : 4


#Time complexities
# BFS = O(V+E)
# DFS = O(V+E)
# Cycle Detection = O(V+E)
# Dijkstra = O((V+E)logV)

# here, V = number of vertices, E = number of edges