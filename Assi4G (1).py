def is_safe(graph, color, node, c):
    for i in range(len(graph)):
        if graph[node][i] == 1 and color[i] == c:
            return False
    return True


def solve(graph, m, color, node):
    if node == len(graph):
        print("Coloring:", color)
        return True

    for c in range(1, m + 1):
        if is_safe(graph, color, node, c):
            color[node] = c
            solve(graph, m, color, node + 1)
            color[node] = 0   # backtrack

    return False


# Example graph (Adjacency Matrix)
graph = [
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [1, 0, 1, 0]
]

m = 3  # number of colors
color = [0] * len(graph)

solve(graph, m, color, 0)