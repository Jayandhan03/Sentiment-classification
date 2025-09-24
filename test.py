import requests

# URL of your running FastAPI server
url = "http://127.0.0.1:8000/predict"

# JSON payload
data = {"text": "Looking forward to the demo!"}

# Make POST request
response = requests.post(url, json=data)

# Print response
print(response.json())
