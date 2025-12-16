import copy
from heapq import heappush, heappop

# Direction vectors for moving the empty tile: up, down, left, right
row = [-1, 1, 0, 0]
col = [0, 0, -1, 1]

class Puzzle:
    def __init__(self, mat, empty_tile_pos, cost, level, parent):
        self.mat = mat
        self.empty_tile_pos = empty_tile_pos
        self.cost = cost
        self.level = level
        self.parent = parent

    # For priority queue comparison
    def __lt__(self, other):
        return (self.cost + self.level) < (other.cost + other.level)

def calculate_cost(mat, final):
    count = 0
    for i in range(3):
        for j in range(3):
            if mat[i][j] != 0 and mat[i][j] != final[i][j]:
                count += 1
    return count

def is_safe(x, y):
    return 0 <= x < 3 and 0 <= y < 3

def create_node(mat, empty_tile_pos, new_pos, level, parent, final):
    new_mat = copy.deepcopy(mat)
    x1, y1 = empty_tile_pos
    x2, y2 = new_pos
    new_mat[x1][y1], new_mat[x2][y2] = new_mat[x2][y2], new_mat[x1][y1]
    cost = calculate_cost(new_mat, final)
    return Puzzle(new_mat, new_pos, cost, level, parent)

def print_matrix(mat):
    for row in mat:
        print(" ".join(str(num) for num in row))
    print()

def print_solution(node):
    if node is None:
        return
    print_solution(node.parent)
    print_matrix(node.mat)

def solve_puzzle(initial, empty_tile_pos, final):
    pq = []
    cost = calculate_cost(initial, final)
    root = Puzzle(initial, empty_tile_pos, cost, 0, None)
    heappush(pq, root)

    while pq:
        current = heappop(pq)

        if current.cost == 0:
            print("Solution Path:")
            print_solution(current)
            return

        x, y = current.empty_tile_pos
        for i in range(4):
            new_x, new_y = x + row[i], y + col[i]
            if is_safe(new_x, new_y):
                child = create_node(current.mat, (x, y), (new_x, new_y), current.level + 1, current, final)
                heappush(pq, child)

# Example usage
initial = [
    [1, 2, 3],
    [5, 6, 0],
    [7, 8, 4]
]

final = [
    [1, 2, 3],
    [5, 8, 6],
    [0, 7, 4]
]

empty_tile_pos = (1, 2)
solve_puzzle(initial, empty_tile_pos, final)
