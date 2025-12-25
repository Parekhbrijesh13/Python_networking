import urllib.parse  # take any URL

url = 'http://www.dreamtechpress.com:80/engineering/computer-science.html'

# Get a tuple with parts of the URL
tpl = urllib.parse.urlparse(url)

# Display the contents of the tuple
print(tpl)

# Display different parts of the URL
print('Scheme       =', tpl.scheme)
print('Net location =', tpl.netloc)
print('Path         =', tpl.path)
print('Parameters   =', tpl.params)
print('Port number  =', tpl.port)
print('Total URL    =', tpl.geturl())
