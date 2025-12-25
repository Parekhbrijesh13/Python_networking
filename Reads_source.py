import urllib.request

# Store the URL of the page into the file-like object
file = urllib.request.urlopen("https://www.python.org/")

print(file.read())
