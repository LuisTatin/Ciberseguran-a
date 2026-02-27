# Requisições HTTP
'''
Testar endpoints
Coletar informações sensíveis
Detectar configurações incorretas
Testar injeções
Automatizar ataques de força bruta
Explorar APIs expostas
Analisar respostas do servidor (headers, códigos, cookies)

•   Método (Get, Post, Put, Patch, Delete)
•	Headers (informações adicionais)
•	Body (dados enviados — quando necessário)
'''
#1. Biblioteca
import requests
'''
#2. Importando informações
url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)

print("Código:", response.status_code)
print("Conteúdo:", response.text)


#3. Enviar dados
import requests

url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "Meu título",
    "body": "Conteúdo do post",
    "userId": 1
}
response = requests.post(url, json=data)

print("Status:", response.status_code)
print("Resposta:", response.json())


#4. Enviando parâmetros personalizados
params = {
    "busca": "python",
    "pagina": 2
}
response = requests.get("https://httpbin.org/get", params=params)

print(response.url)
print(response.text)

#5. Enviandos dados de formulário
data = {
    "usuario": "luis",
    "senha": "1234"
}
response = requests.post("https://httpbin.org/post", data=data)
print(response.json())

#6. Upload de Arquivos
files = {
    "arquivo": open("segredo.txt", "rb")
}
response = requests.post("https://httpbin.org/post", files=files)
print(response.json())
'''
#7 Download de Arquivos
import requests

url = "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"
response = requests.get(url)
with open("arquivo_baixado.pdf", "wb") as f:
    f.write(response.content)
print("Download concluído!")
'''
#8 Tratamento de Erros
try:
    r = requests.get("https://site-invalido.com", timeout=5)
    r.raise_for_status()
except requests.exceptions.Timeout:
    print("Tempo excedido!")
except requests.exceptions.HTTPError as e:
    print("Erro HTTP:", e)
except requests.exceptions.RequestException as e:
    print("Erro geral:", e)

#9 Trabalhando com Json
response = requests.get("https://jsonplaceholder.typicode.com/users")

usuarios = response.json()
for u in usuarios:
    print(u["name"], "-", u["email"])


# 10 Exemplo detalhado
import requests

url = input("Digite a URL para testar (ex: https://example.com): ")

try:
    response = requests.get(url, timeout=5)
    print(f"[+] Site ativo! Status: {response.status_code}")
except requests.exceptions.RequestException:
    print("[-] Site fora do ar ou inacessível.")

#11. Exemplo detalhado
import requests

url_base = "https://example.com/"
wordlist = ["admin", "login", "dashboard", "hidden", "backup"]

for palavra in wordlist:
    url = url_base + palavra
    response = requests.get(url)

    if response.status_code == 200:
        print(f"[+] Encontrado: {url}")
    elif response.status_code == 403:
        print(f"[!] Acesso proibido, mas existe: {url}")


#12. Exemplo Detalhado
import requests

url = "https://example.com"
response = requests.get(url)
headers = response.headers

print("\n[+] Analisando Headers de Segurança:\n")

security_headers = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Content-Type-Options",
    "X-Frame-Options",
    "X-XSS-Protection",
    "Referrer-Policy"
]

for h in security_headers:
    if h in headers:
        print(f"[OK] {h}: {headers[h]}")
    else:
        print(f"[FALTA] {h} não encontrado!")
'''









