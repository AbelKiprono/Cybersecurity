from queue import PriorityQueue # Import PriorityQueue from queue module to manage the states

# Base class for State, representing a state of the string puzzle
class State(object):
    def __init__(self, value, parent, start=0, goal=0):
        self.children = []  # Initialize an empty list of children nodes
        self.parent = parent # The parent state
        self.value = value  # Current value (string)
        self.dist = 0 # Distance (cost) to goal (heuristic value)

        if parent:
            self.start = parent.start # Inherit start state from parent
            self.goal = parent.goal # Inherit goal state from parent
            self.path = parent.path[:] # Copy the parent's path
            self.path.append(value) # Append the current value to the path
        else:
            self.path = [value] # If it's the root node, the path only contains the current value

        self.start = start # Set start state
        self.goal = goal # Set goal state

    def get_distance(self):
        # To be implemented in the subclass
        pass

    def create_children(self):
        # To be implemented in the subclass
        pass

# Subclass for State with specific implementation for string-based goal
class StateString(State):
    def __init__(self, value, parent, start=0, goal=0):
        super(StateString, self).__init__(value, parent, start, goal)
        # Calculate the distance (cost) to the goal
        self.dist = self.get_distance()

    def get_distance(self):
        if self.value == self.goal:
            # If the current value is the goal, the distance is 0
            return 0
        dist = 0 # Initialize the distance to 0
        for i in range(len(self.goal)): # Loop through the goal string
            letter = self.goal[i]  # Get the letter at position i in the goal
            dist += abs(i - self.value.index(letter)) # Add the absolute difference in positions
        return dist # Return the computed heuristic (distance)

    def create_children(self):
        if not self.children: # If no children have been created yet
            for i in range(len(self.goal) - 1): # Loop through the string
                val = list(self.value) # Get the current string as a list
                # Swap two adjacent characters in the string
                val[i], val[i+1] = val[i+1], val[i]
                val = "".join(val) # Convert back to string
                child = StateString(val, self)  # Create a new child state
                self.children.append(child) # Add the child to the list of children

# A Solver class for solving the string puzzle
class AStarSolver:
    def __init__(self, start, goal):
        self.path = [] # Initialize the solution path
        self.visited_queue = [] # Initialize the visited queue to keep track of visited states
        self.priority_queue = PriorityQueue() # Initialize the priority queue
        self.start = start # Set the start string
        self.goal = goal # Set the goal string

    def solve(self):
        start_state = StateString(self.start, None, self.start, self.goal) # Initialize the start state
        count = 0 # Initialize the counter for priority queue management
        self.priority_queue.put((0, count, start_state)) # Push the start state into the queue

        while not self.path and self.priority_queue.qsize():
            # While the queue is not empty and the solution is not found
            closest_child = self.priority_queue.get()[2] # Get the node with the minimum cost
            closest_child.create_children() # Create children for the closest child
            self.visited_queue.append(closest_child.value) # Add the current state to visited

            for child in closest_child.children:
                if child.value not in self.visited_queue:
                    count += 1
                    if not child.dist: # If the distance is 0, we've reached the goal
                        self.path = child.path # Set the solution path
                        break
                    self.priority_queue.put((child.dist, count, child)) # Push the child into the priority queue

if __name__ == "__main__":
    start = "BHANU"
    goal = "HBNAU" # Example goal string from the sample output, assuming a typo in the PDF.
    # The PDF sample output seems to indicate "BHANU" transforms to "NHBUA" in 5 steps.
    # However, "HBNAU" is a rearrangement of "BHANU".
    # If the user intended "NHBUA" as the goal, please clarify.

    solver = AStarSolver(start, goal)
    solver.solve()

    print("Starting:")
    for i in range(len(solver.path)):
        print(f"{i}x {solver.path[i]}")