import socket

host = 'localhost'
port = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((host, port))
s.listen(1)
c, addr = s.accept()
print("Connected by", str(addr))

c.send(b"hello client , how are youuu")
msg = "Byee"
c.send(msg.encode())
c.close()