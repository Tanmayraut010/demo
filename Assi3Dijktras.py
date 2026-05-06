INF = 999999

def dijkstra(graph, src, n):
    dist = [INF] * n
    visited = [False] * n

    dist[src] = 0

    for _ in range(n):
        min_val = INF
        u = -1

        # find node with minimum distance
        for i in range(n):
            if not visited[i] and dist[i] < min_val:
                min_val = dist[i]
                u = i

        visited[u] = True

        # update distances
        for v in range(n):
            if graph[u][v] and not visited[v]:
                if dist[v] > dist[u] + graph[u][v]:
                    dist[v] = dist[u] + graph[u][v]

    print("Distances from source:", dist)


graph = [
    [0, 10, 0, 0, 5],
    [10, 0, 1, 0, 2],
    [0, 1, 0, 4, 0],
    [0, 0, 4, 0, 3],
    [5, 2, 0, 3, 0]
]

dijkstra(graph, 0, 5)