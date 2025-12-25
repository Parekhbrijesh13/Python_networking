import urllib.request
import urllib.error

try:
    # Store the URL of the page into a file-like object
    file = urllib.request.urlopen("https://hoteldarshanamreli.com/")

    # Read data from file and store into content object
    content = file.read()

except urllib.error.HTTPError:
    print("The web page does not exist.")
    exit()
except urllib.error.URLError:
    print("Failed to reach the server.")
    exit()

# Open a file for writing in binary mode and write the content
with open('myfile.html', 'wb') as f:
    f.write(content)

print("Webpage saved successfully as 'myfile.html'.")
