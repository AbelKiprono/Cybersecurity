import multiprocessing
import time
import random


def node_process(node_id, clock_time, conn):
    """
    Simulates a clock node.
    Responds to leader with current time and applies received adjustment.
    """
    while True:
        msg = conn.recv()

        if msg == "TIME_REQUEST":
            delay = random.uniform(0.1, 0.5)  # Simulated network delay
            time.sleep(delay)
            conn.send(clock_time.value)

        elif isinstance(msg, float):  # Adjustment
            clock_time.value += msg
            print(f"Node {node_id}: Clock adjusted to {clock_time.value:.2f}")
            break


def leader_process(clocks, conns):
    """
    Acts as leader (lowest clock), collects all clocks, calculates adjustment,
    and sends correction to each node.
    """
    print("\nLeader elected based on lowest clock.")

    times = []
    for conn in conns:
        conn.send("TIME_REQUEST")

    for conn in conns:
        t = conn.recv()
        times.append(t)

    print("\nCollected Clocks:", times)

    avg_time = sum(times) / len(times)
    adjustments = [round(avg_time - t, 2) for t in times]
    print("Calculated Adjustments:", adjustments)

    for conn, adj in zip(conns, adjustments):
        conn.send(adj)


def berkeley_simulation():
    NUM_NODES = 4

    # Shared clocks for each process (multiprocessing.Value allows shared memory)
    clocks = [multiprocessing.Value('d', random.uniform(95.0, 105.0)) for _ in range(NUM_NODES)]

    print("Initial Clock Times:")
    for i, clk in enumerate(clocks):
        print(f"Node {i}: {clk.value:.2f}")

    # Set up communication pipes between main process and each node
    processes = []
    parent_conns = []
    child_conns = []

    for i in range(NUM_NODES):
        parent_conn, child_conn = multiprocessing.Pipe()
        parent_conns.append(parent_conn)
        child_conns.append(child_conn)
        p = multiprocessing.Process(target=node_process, args=(i, clocks[i], child_conn))
        processes.append(p)
        p.start()

    # Elect leader based on lowest clock value
    leader_index = min(range(NUM_NODES), key=lambda i: clocks[i].value)
    print(f"\nNode {leader_index} elected as leader.")

    # Leader collects times, computes adjustments, and syncs clocks
    leader_process(clocks, parent_conns)

    # Wait for all processes to finish
    for p in processes:
        p.join()

    print("\nFinal Synchronized Clocks:")
    for i, clk in enumerate(clocks):
        print(f"Node {i}: {clk.value:.2f}")


if __name__ == "__main__":
    berkeley_simulation()
