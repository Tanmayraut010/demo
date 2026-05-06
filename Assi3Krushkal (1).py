class Edge:
    def __init__(self, u, v, w):
        self.u = u
        self.v = v
        self.w = w


def find(parent, i):
    if parent[i] == i:
        return i
    return find(parent, parent[i])


def union(parent, x, y):
    parent[x] = y


def kruskal(edges, n):
    edges.sort(key=lambda x: x.w)
    parent = [i for i in range(n)]

    print("MST edges:")

    for e in edges:
        x = find(parent, e.u)
        y = find(parent, e.v)

        if x != y:
            print(e.u, "-", e.v, ":", e.w)
            union(parent, x, y)


edges = [
    Edge(0, 1, 10),
    Edge(0, 2, 6),
    Edge(0, 3, 5),
    Edge(1, 3, 15),
    Edge(2, 3, 4)
]

kruskal(edges, 4)