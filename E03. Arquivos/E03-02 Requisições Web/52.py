import requests

url_base = "http://localhost:5000/"

wordlist = ["admin", "backup", "dashboard", "private"]

for rota in wordlist:
    url = url_base + rota
    r = requests.get(url)

    if r.status_code == 200:
        print(f"[+] ENCONTREI UMA ROTA VÁLIDA: /{rota}")
        print("Resposta:", r.text)