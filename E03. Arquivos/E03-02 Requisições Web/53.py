import requests

url = "http://localhost:8000/download"
payload = "segredo.txt"

r = requests.get(url, params={"file": payload})

print(r.status_code)
print(r.text)