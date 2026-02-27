import requests
import json

#%%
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

#%%

url = "http://127.0.0.1:5000/api/pacientes"
params = {'id': '1'}

response = requests.get(url, params=params)
print(response.status_code)
print(response.text)

#%% Paciente com foto

import requests

url = "http://127.0.0.1:5000/api/pacientes/upload"

data = {
    "nome": "Carlos"
}

files = {
    "foto": open("foto.png", "rb")
}

response = requests.post(url, data=data, files=files)

print(response.status_code)
print(response.text)
#%%

import requests

url = "http://127.0.0.1:5000/uploads/yoshi.png"

response = requests.get(url)

with open("foto_baixada.jpg", "wb") as f:
    f.write(response.content)

print("Download concluído")
