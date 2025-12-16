import socket
import base64

HOST = 'localhost'
PORT = 12345

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))

        message = "Hello from client"
        # Encode message in base64
        encoded_message = base64.b64encode(message.encode())
        s.send(encoded_message)

        data = s.recv(1024)
        if data:
            decoded_data = base64.b64decode(data).decode()
            print("Received from server:", decoded_data)

except ConnectionRefusedError:
    print("Could not connect to server. Is it running?")
except Exception as e:
    print("An error occurred:", e)
