import socket

# Take server name and port number
host = 'localhost'
port = 6767

# Create TCP socket
s = socket.socket()

# Bind socket to host and port number
s.bind((host, port))

# Maximum 1 connection is accepted
s.listen(1)

# Wait till client accepts a connection
c, addr = s.accept()
print("A client accepted connection")

# Accepts file name from client
fname = c.recv(1024)
# Convert file name into normal string
fname = fname.decode()
print("File name received from client: " + fname)

try:
    # Open the file at server side
    with open(fname, 'rb') as f:
        # Read content of the file
        content = f.read()

    # Send file content to client
    c.send(content)
    print("File content sent to client")

except FileNotFoundError:
    c.send(b'File does not exist')

# Disconnect server
c.close()
