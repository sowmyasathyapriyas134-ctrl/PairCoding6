import heapq

def dijkstra(V, adj, S):
    INF = 10**9
    dist = [INF] * V
    dist[S] = 0

    pq = []
    heapq.heappush(pq, (0, S))

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))

    return dist


# -------- INPUT --------
V = int(input())          # number of vertices
E = int(input())          # number of edges

adj = [[] for _ in range(V)]

for _ in range(E):
    u, v, w = map(int, input().split())
    adj[u].append([v, w])
    adj[v].append([u, w])   # because graph is undirected

S = int(input())           # source vertex

# -------- OUTPUT --------
result = dijkstra(V, adj, S)
print(result)
