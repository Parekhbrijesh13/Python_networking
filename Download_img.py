import urllib.request

# Copy the image URL
url = "https://i.pinimg.com/1200x/73/4e/cf/734ecf9be7abb092a9e7b3a98c5277c3.jpg"

# Download the image and save it as 'myimage1.jpg' in the current directory
urllib.request.urlretrieve(url, "myimage1.jpg")

print("Image downloaded successfully as 'myimage1.jpg'.")
