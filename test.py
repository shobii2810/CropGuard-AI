import requests

image_path = r"C:\cropguard\leaf.jpg"

with open(image_path, "rb") as f:
    response = requests.post("http://127.0.0.1:8000/predict", files={"file": f})

print(response.json())