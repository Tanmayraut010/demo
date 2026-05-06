def prims_algorithm(graph, n):
    selected = [False] * n
    selected[0] = True  # start from node 0

    print("\nEdges in MST:")

    for _ in range(n - 1):
        min_weight = float('inf')
        x = y = -1

        for i in range(n):
            if selected[i]:
                for j in range(n):
                    if not selected[j] and graph[i][j] != 0:
                        if graph[i][j] < min_weight:
                            min_weight = graph[i][j]
                            x, y = i, j

        print(f"{x} - {y} : {graph[x][y]}")
        selected[y] = True


# 🔹 Taking input
n = int(input("Enter number of vertices: "))

print("Enter adjacency matrix (0 if no edge):")
graph = []
for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

# 🔹 Run Prim's Algorithm
prims_algorithm(graph, n)