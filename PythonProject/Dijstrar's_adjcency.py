import sys

def dijkstra_adj_list(graph, source):
    V = len(graph)
    visited = [False] * V
    dist = [sys.maxsize] * V
    dist[source] = 0

    for _ in range(V):
        # Find unvisited vertex with smallest distance
        u = -1
        min_dist = sys.maxsize
        for i in range(V):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i

        visited[u] = True

        for neighbor, weight in graph[u]:
            if not visited[neighbor] and dist[u] + weight < dist[neighbor]:
                dist[neighbor] = dist[u] + weight

    return dist

def input_graph_adj_list():
    V = int(input("Enter number of vertices: "))
    E = int(input("Enter number of edges: "))
    graph = [[] for _ in range(V)]

    for _ in range(E):
        u = int(input("From vertex: "))
        v = int(input("To vertex: "))
        w = int(input(f"Enter weight for edge ({u}, {v}): "))
        graph[u].append((v, w))
        # For undirected graphs, also add:
        # graph[v].append((u, w))

    source = int(input("Enter the source vertex: "))
    return graph, source

# Run Task 1
graph1, source1 = input_graph_adj_list()
distances1 = dijkstra_adj_list(graph1, source1)
print("Shortest distances from source:", distances1)
