import socket

host = 'www.facebook.com'  # Removed 'https://'

try:
    addr = socket.gethostbyname(host)
    print("Host is: " + addr)
except socket.gaierror:
    print("Hostname could not be resolved.")

