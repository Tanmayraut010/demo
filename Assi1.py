from collections import deque

def bfs(s):
    v = [s]
    q = deque([s])

    while q:
        n = q.popleft()
        print(n, end=" ")

        for ng in g[n]:   
            if ng not in v:
                v.append(ng)
                q.append(ng)

def dfs(n, v):
    v.append(n)
    print(n, end=" ")

    for ng in g[n]:
        if ng not in v:
            dfs(ng, v)

g = {}

n = int(input("Enter number of nodes: "))
for _ in range(n):
    node = input("Node: ")
    g[node] = input("Neighbors: ").split()

bfs('A')
print()
dfs('A', [])