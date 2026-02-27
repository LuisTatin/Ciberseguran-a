import requests
import json
url = "https://pacientes-1bfs.onrender.com/api/pacientes"

response = requests.get(url)

print(response.status_code)
print(response.text)


url = "https://pacientes-1bfs.onrender.com/api/pacientes"

data = {'nome': 'Felipe'}
response = requests.post(url, json = data)
print(response.status_code)
print(response.text)



url = "https://pacientes-1bfs.onrender.com/api/pacientes"

response = requests.get(url)

print(response.status_code)
print(response.text)


url = "https://pacientes-1bfs.onrender.com/api/pacientes/1"
print(response.status_code)
print(response.text)

url = "https://pacientes-1bfs.onrender.com/api/pacientes/2"
response = requests.delete(url, json = data)
print(response.status_code)
print(response.text)


url = "https://pacientes-1bfs.onrender.com/api/pacientes"

response = requests.get(url)

print(response.status_code)
print(response.text)
