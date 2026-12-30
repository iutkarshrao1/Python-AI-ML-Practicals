
import heapq

graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 3, 'E': 1},
    'C': {'F': 2},
    'D': {'G': 2},
    'E': {'G': 2},
    'F': {'G': 1},
    'G': {}
}

# Heuristic values
h = {
    'A': 5,
    'B': 4,
    'C': 3,
    'D': 2,
    'E': 1,
    'F': 1,
    'G': 0
}

def astar(start, goal):
    queue = [(h[start], 0, start, [start])]
    visited = {}

    while queue:
        f, cost, node, path = heapq.heappop(queue)

        if node == goal:
            return path, cost

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        for neighbour, weight in graph[node].items():
            new_cost = cost + weight
            new_f = new_cost + h[neighbour]

            heapq.heappush(
                queue,
                (new_f, new_cost, neighbour, path + [neighbour])
            )

    return None, float("inf")

path, cost = astar('A', 'G')

print("Shortest Path:", path)
print("Total Cost:", cost)
