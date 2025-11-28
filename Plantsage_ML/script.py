import requests

url = "http://127.0.0.1:5000/predicttdis"
image_path = r"C:\Users\praja\OneDrive\Pictures\download.jpg"  # Replace with your image path

files = {'file': open(image_path, 'rb')}
response = requests.post(url, files=files)

print(response.json()) 
