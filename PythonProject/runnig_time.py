import time

# For Task 1
start1 = time.time()
dist1 = Dijstrar's_adjacency(graph1, source1)
end1 = time.time()
print("Time (Adj List):", end1 - start1)

# For Task 2
start2 = time.time()
dist2 = Dijkstra's_min_heap(graph2, source2)
end2 = time.time()
print("Time (Min Heap):", end2 - start2)
