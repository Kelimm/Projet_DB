import requests

BASE_URL = "http://127.0.0.1:5000/requirements/2"

payload = {
    "requirement_description":"ab"
}

res = requests.patch(BASE_URL, json=payload)

print(res.text)