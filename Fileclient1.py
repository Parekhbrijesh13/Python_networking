import socket

# Take server name and port number
host = 'localhost'
port = 6767

# Create a TCP socket
s = socket.socket()

# Connect to server
s.connect((host, port))

# Type file name from the keyboard
filename = input("Enter file name: ")

# Send the file name to the server
s.send(filename.encode())

# Receive file content from server (up to 1024 bytes)
content = s.recv(1024)

# Print the received content
print(content.decode())

# Disconnect the client
s.close()
