import itertools

# Number of cities
N = 4

# Distance matrix (0-indexed: cities 1–4 are at index 0–3)
#       1   2   3   4
graph = [
    [0, 10, 15, 20],  # 1
    [10, 0, 35, 25],  # 2
    [15, 35, 0, 30],  # 3
    [20, 25, 30, 0]   # 4
]

# Starting from city 0 (which represents city 1)
start = 0

# Generate all possible paths starting from city 0
cities = list(range(N))
cities.remove(start)

min_path = None
min_cost = float('inf')

for perm in itertools.permutations(cities):
    current_cost = 0
    k = start
    for j in perm:
        current_cost += graph[k][j]
        k = j
    current_cost += graph[k][start]  # return to start

    if current_cost < min_cost:
        min_cost = current_cost
        min_path = (start,) + perm + (start,)

# Display result
city_names = [str(i + 1) for i in min_path]
print("Minimum cost path:", " -> ".join(city_names))
print("Total cost:", min_cost)