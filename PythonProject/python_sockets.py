import socket
import threading
import base64

HOST = 'localhost'
PORT = 12345

def handle_client(conn, addr):
    """Handle communication with a single client connection."""
    try:
        print(f"Connected by {addr}")

        data = conn.recv(1024)
        if data:
            # Decode base64
            decoded_data = base64.b64decode(data).decode()
            print(f"Received from client: {decoded_data}")

            # Prepare response
            response = "Hello from server"
            # Encode response with base64
            encoded_response = base64.b64encode(response.encode())

            conn.send(encoded_response)
    except Exception as e:
        print(f"Error handling client {addr}: {e}")
    finally:
        conn.close()
        print(f"Connection with {addr} closed.")

def start_server():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((HOST, PORT))
            s.listen()
            print(f"Server listening on {HOST}:{PORT}")

            while True:
                conn, addr = s.accept()
                # Spawn a thread for each client
                thread = threading.Thread(target=handle_client, args=(conn, addr))
                thread.start()
                print(f"Started thread {thread.name} for {addr}")

    except Exception as e:
        print(f"Server error: {e}")

if __name__ == "__main__":
    start_server()
