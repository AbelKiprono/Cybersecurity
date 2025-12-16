import socket

# Server setup
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 12345))
server_socket.listen(1)

print("Server is waiting for client connection...")

client_socket, addr = server_socket.accept()  # FIXED this line
print(f"Connection established: {addr}")

# Sending data to client
client_socket.send(b"Hello from server")

# Closing connections
client_socket.close()
server_socket.close()
