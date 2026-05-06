INF = 999999

def prim(graph, n):
    selected = [False] * n
    selected[0] = True
    edges = 0

    print("Edges in MST:")

    while edges < n - 1:
        min_val = INF
        x = y = 0

        for i in range(n):
            if selected[i]:
                for j in range(n):
                    if not selected[j] and graph[i][j]:
                        if min_val > graph[i][j]:
                            min_val = graph[i][j]
                            x, y = i, j

        print(x, "-", y, ":", graph[x][y])
        selected[y] = True
        edges += 1


graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]

prim(graph, 5)