import threading
import time
import random

# Shared memory (dictionary to simulate multiple variables)
shared_memory = {"X": 0}
lock = threading.Lock()

# Each node keeps a local copy
class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.local_memory = {"X": 0}

    def read(self):
        return self.local_memory["X"]

    def write(self, value, consistency, all_nodes):
        print(f"[Node {self.node_id}] Writing value {value} under {consistency} consistency")
        if consistency == "strong":
            self.strong_write(value, all_nodes)
        elif consistency == "weak":
            self.weak_write(value, all_nodes)

    def strong_write(self, value, all_nodes):
        with lock:  # Global lock to simulate serialization
            shared_memory["X"] = value
            for node in all_nodes:
                node.local_memory["X"] = value
            print(f"-> [Strong Consistency] All nodes updated to {value}")

    def weak_write(self, value, all_nodes):
        shared_memory["X"] = value
        delay_list = []
        for node in all_nodes:
            delay = random.uniform(0.5, 2.0)
            delay_list.append(threading.Timer(delay, lambda n=node: self.delayed_update(n, value)))
        for t in delay_list:
            t.start()

    def delayed_update(self, node, value):
        node.local_memory["X"] = value
        print(f"-> [Weak Consistency] Node {node.node_id} updated to {value} (delayed)")

# Simulate reads from all nodes
def print_all_node_values(nodes):
    print("Current Node States:")
    for node in nodes:
        print(f"Node {node.node_id}: X = {node.read()}")
    print("-" * 40)

# Main simulation
def simulate():
    num_nodes = 4
    nodes = [Node(i) for i in range(num_nodes)]

    print("==== STRONG CONSISTENCY SIMULATION ====")
    nodes[0].write(10, "strong", nodes)
    print_all_node_values(nodes)
    time.sleep(1)

    print("==== WEAK CONSISTENCY SIMULATION ====")
    nodes[1].write(20, "weak", nodes)
    print_all_node_values(nodes)
    print("Waiting for eventual consistency...")
    time.sleep(3)
    print_all_node_values(nodes)

simulate()