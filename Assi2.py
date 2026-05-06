# Graph
graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'D': 3, 'E': 1},
    'C': {'F': 5},
    'D': {},
    'E': {'G': 2},
    'F': {},
    'G': {}
}

# Heuristic
heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 6,
    'E': 1,
    'F': 6,
    'G': 0
}

def a_star(start, goal):
    open_list = [start]
    g = {start: 0}
    parent = {start: None}

    while open_list:
        current = open_list[0]

        # find node with minimum f(n) = g + h
        for node in open_list:
            if g[node] + heuristic[node] < g[current] + heuristic[current]:
                current = node

        # goal check
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            print("Path:", path[::-1])
            return

        open_list.remove(current)

        # explore neighbors
        for neighbor in graph[current]:
            cost = graph[current][neighbor]
            temp_g = g[current] + cost

            if neighbor not in g or temp_g < g[neighbor]:
                g[neighbor] = temp_g
                parent[neighbor] = current
                open_list.append(neighbor)


a_star('A', 'G')