import socket
import threading
import multiprocessing
import time
import random
import json

HOST = 'localhost'
NODES = {
    1: 5001,
    2: 5002
}

class Node:
    def __init__(self, node_id, all_nodes):
        self.id = node_id
        self.port = NODES[node_id]
        self.other_nodes = [n for n in all_nodes if n != node_id]
        self.timestamp = 0
        self.requesting_cs = False
        self.replies_pending = set()
        self.deferred_queue = []
        self.failed = False

        # Start server listener in a thread
        t = threading.Thread(target=self.listen_server, daemon=True)
        t.start()

    def listen_server(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((HOST, self.port))
            s.listen()

            print(f"[Node {self.id}] Listening on port {self.port}")

            while True:
                conn, addr = s.accept()
                with conn:
                    data = conn.recv(4096)
                    if data:
                        msg = json.loads(data.decode())
                        self.handle_message(msg)

    def handle_message(self, msg):
        if self.failed:
            print(f"[Node {self.id}] Failed - ignoring message.")
            return

        if msg['type'] == 'REQUEST':
            sender = msg['sender']
            ts = msg['timestamp']
            print(f"[Node {self.id}] Received REQUEST from Node {sender} at time {ts}")

            # Ricart-Agrawala condition
            if (not self.requesting_cs or
                (ts, sender) < (self.timestamp, self.id)):
                self.send_reply(sender)
            else:
                # Defer reply
                print(f"[Node {self.id}] Deferring reply to Node {sender}")
                self.deferred_queue.append(sender)

        elif msg['type'] == 'REPLY':
            sender = msg['sender']
            print(f"[Node {self.id}] Received REPLY from Node {sender}")
            self.replies_pending.discard(sender)

    def send_request(self):
        self.timestamp = random.randint(1, 20)
        self.requesting_cs = True
        self.replies_pending = set(self.other_nodes)

        print(f"[Node {self.id}] Requesting CS at time {self.timestamp}")

        for node in self.other_nodes:
            self.send_message(node, {
                'type': 'REQUEST',
                'sender': self.id,
                'timestamp': self.timestamp
            })

    def send_reply(self, target_id):
        print(f"[Node {self.id}] Sending REPLY to Node {target_id}")
        self.send_message(target_id, {
            'type': 'REPLY',
            'sender': self.id
        })

    def enter_critical_section(self):
        while self.replies_pending:
            time.sleep(0.5)

        print(f"[Node {self.id}] *** ENTERING CRITICAL SECTION ***")
        time.sleep(random.uniform(1, 3))
        print(f"[Node {self.id}] *** EXITING CRITICAL SECTION ***")

        self.requesting_cs = False

        # Send deferred replies
        for deferred in self.deferred_queue:
            self.send_reply(deferred)
        self.deferred_queue = []

    def send_message(self, target_id, message):
        if self.failed:
            print(f"[Node {self.id}] Is failed. Not sending messages.")
            return

        # Simulate network delay
        delay = random.uniform(0.1, 0.5)
        time.sleep(delay)

        # Simulate random message loss
        if random.random() < 0.1:
            print(f"[Node {self.id}] Simulated message drop to Node {target_id}")
            return

        target_port = NODES[target_id]

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.connect((HOST, target_port))
                sock.send(json.dumps(message).encode())
        except ConnectionRefusedError:
            print(f"[Node {self.id}] Could not reach Node {target_id}")

    def simulate_failure(self):
        self.failed = True
        print(f"[Node {self.id}] Simulating failure. Ignoring messages.")

    def recover(self):
        self.failed = False
        print(f"[Node {self.id}] Recovered from failure.")

def node_runner(node_id, all_nodes):
    node = Node(node_id, all_nodes)

    # Allow time for all nodes to start
    time.sleep(2)

    # Simulate normal operation:
    node.send_request()
    node.enter_critical_section()

    # Optionally test failure:
    # time.sleep(2)
    # node.simulate_failure()
    # time.sleep(5)
    # node.recover()
    # node.send_request()
    # node.enter_critical_section()

    time.sleep(5)  # allow all comms to finish before process exits

if __name__ == "__main__":
    # Launch multiple nodes as separate processes
    processes = []
    for node_id in NODES.keys():
        p = multiprocessing.Process(target=node_runner, args=(node_id, list(NODES.keys())))
        p.start()
        processes.append(p)

    for p in processes:
        p.join()
