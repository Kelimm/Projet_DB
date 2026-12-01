import requests
var = "http://127.0.0.1:5000/requirements/2"

payload = {"requirement_description" : "a"}

rep = requests.patch(var,json=payload)
if rep.status_code == 201:
    data = res.json()
    print("succes")
print(rep.text)
