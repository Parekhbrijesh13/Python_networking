import socket

# Take the server name and port number
host = 'localhost'
port = 5000

# Create a client side socket that uses UDP protocol
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind the socket to the host and port number
s.bind((host, port))

try:
    # Let the socket block for 5 seconds before timing out if no data is received
    s.settimeout(5)

    # Receive message string from server, max 1024 bytes at a time
    msg, addr = s.recvfrom(1024)

    # Repeat as long as message strings are not empty
    while msg:
        print('Received : ' + msg.decode())
        msg, addr = s.recvfrom(1024)

except socket.timeout:
    print("Time is over and hence terminating...")

# Disconnect the client
s.close()
