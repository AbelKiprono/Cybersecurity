import heapq
import sys

def dijkstra_min_heap(graph, source):
    V = len(graph)  # Total number of vertices in the graph

    # Step 1: Initialize distances
    dist = [sys.maxsize] * V  # Set all distances to "infinity"
    dist[source] = 0          # Distance from source to itself is 0

    # Step 2: Initialize min-heap with the source node
    min_heap = [(0, source)]  # Tuple format: (distance, vertex)

    # Step 3: Main loop - process nodes from the min-heap
    while min_heap:
        d, u = heapq.heappop(min_heap)  # Get node u with smallest distance d

        # Step 4: If this entry is outdated (a better path already exists), skip it
        if d > dist[u]:
            continue

        # Step 5: Explore neighbors of u
        for v, weight in graph[u]:
            # Check if going through u offers a shorter path to v
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight  # Update distance
                heapq.heappush(min_heap, (dist[v], v))  # Add updated entry to heap

    # Step 6: Return the final list of distances
    return dist
