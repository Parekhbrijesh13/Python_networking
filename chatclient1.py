import socket

host = '127.0.0.1'
port = 9000

# create client side socket
s = socket.socket()
s.connect((host, port))
print("Connected to server.")

# client runs continuously
while True:
    msg = input("Enter Message (or 'exit' to quit): ")

    # if user types exit, break the loop
    if msg.lower() == 'exit':
        break

    # send message to server
    s.send(msg.encode())

    # receive response from server
    data = s.recv(1024)
    print("From server:", data.decode())

# close connection
s.close()
print("Disconnected from server.")