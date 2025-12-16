from itertools import permutations

# Define the graph with distances between nodes
graph = {
    1: {2: 10, 3: 15, 4: 20},
    2: {1: 10, 3: 35, 4: 25},
    3: {1: 15, 2: 35, 4: 30},
    4: {1: 20, 2: 25, 3: 30}
}

# Function to calculate total distance of a route
def route_distance(route):
    return sum(graph[route[i]][route[i+1]] for i in range(len(route) - 1)) + graph[route[-1]][route[0]]

# Find the shortest tour
nodes = list(graph.keys())
shortest_route = None
min_distance = float('inf')

for perm in permutations(nodes):
    distance = route_distance(perm)
    if distance < min_distance:
        min_distance = distance
        shortest_route = perm

print(f"Shortest Route: {shortest_route}, Minimum Distance: {min_distance}")


""" BEGIN
    DEFINE graph AS adjacency matrix with distances between nodes
    SET nodes AS list of all cities

    SET min_distance TO infinity
    SET shortest_route TO empty

    FOR each possible permutation of nodes:
        SET current_distance TO 0
        FOR each city in the permutation:
            CALCULATE distance from current city to next city
            ADD distance to current_distance
        END FOR
        ADD distance from last city back to start

        IF current_distance < min_distance THEN
            UPDATE min_distance WITH current_distance
            UPDATE shortest_route WITH current permutation
        END IF
    END FOR

    PRINT shortest_route AND min_distance
END
""" ""