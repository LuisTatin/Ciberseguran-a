'''
Se o Port Scanner é bater na porta para ver quem responde, o Packet Sniffer é ficar invisível no corredor ouvindo a conversa através da parede.
É a essência da ciberespionagem.

Para o "Fator Uau" funcionar aqui, precisamos tornar o invisível, visível. Ver bytes brutos (\x00\x1a...) é chato.
Ver senhas, URLs e imagens sendo reconstruídas em tempo real é o que ganha o aluno.

Vamos usar a biblioteca Scapy (a "faca suíça" das redes) porque trabalhar com Sockets puros (Raw Sockets) em Python é
doloroso e instável entre Windows/Linux para uma aula introdutória. O Scapy nos dá poder imediato.
'''

#%% V1

"""
Objetivo: Criar um interceptador de tráfego capaz de filtrar protocolos, roubar credenciais (HTTP) em texto claro e detectar anomalias de rede.

Pré-requisitos do Lab
Permissões: Sniffing requer root (Linux/Mac) ou Administrator (Windows).
Interface: O aluno precisa saber o nome da interface de rede (ex: eth0, wlan0, Loopback). 
Vamos focar em Loopback (Localhost) para facilitar e não quebrar a política de privacidade da rede da universidade.

1. Conceito: O Modelo OSI na Prática Não mostre apenas o diagrama. Mostre o pacote como uma "Boneca Russa" (Matrioska).
Ethernet (Camada 2): Quem enviou (MAC Address).
IP (Camada 3): Para onde vai (IP Address).
TCP/UDP (Camada 4): Qual porta (Serviço).
Raw/Data (Camada 7): O conteúdo (A mensagem).

2. O Código: O Hello World do Sniffer Vamos usar a função sniff() do Scapy.
"""

from scapy.all import *

# Função de CallBack (chamada a cada pacote capturado)
def process_packet(packet):
    # Verifica se o pacote tem camada IP
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        print(f"[+] Pacote: {src_ip} -> {dst_ip}")

print("[*] Iniciando Sniffer (CTRL+C para parar)...")
# iface="lo" (Linux) ou "Loopback..." (Windows). Se não definir, ele tenta adivinhar.
# store=False evita guardar tudo na RAM e travar o PC
sniff(filter="ip", prn=process_packet, store=False)

#%% V2
"""
Filtros e o Poder do BPF

Snifar tudo é inútil. É como tentar beber água de um hidrante. Precisamos de filtros.
1. Conceito: Berkeley Packet Filter (BPF) É a linguagem usada por hackers para isolar tráfego.
port 80: Só tráfego web.
host 192.168.1.5: Só esse computador.
tcp and not port 22: Tudo TCP, menos meu próprio SSH.
2. O Código: O "Visualizador de Conversas" Vamos filtrar apenas tráfego TCP contendo dados (Payload).
"""

def show_payload(packet):
    if packet.haslayer(TCP) and packet.haslayer(Raw):
        # O payload fica na camada 'Raw'
        payload = packet[Raw].load
        try:
            # Tentar decodificar para texto legível
            content = payload.decode('utf-8', 'ignore')
            print(f"\n[*] Dados capturados:\n{content}")
            print("-" * 50)
        except:
            pass

# Sniffando apenas a porta 2121 (do nosso servidor da aula anterior) ou 80
sniff(filter="tcp port 80", prn=show_payload, store=False)


#%% V3

"""
O "Heist" (Roubo de Credenciais HTTP)

Aqui entra o Fator Uau. Vamos capturar senhas. Como hoje em dia quase tudo é HTTPS (criptografado),
não conseguiremos ler senhas do Facebook ou Google facilmente. Solução: 

Criamos nosso próprio Site de Banco Falso (HTTP).
Passo A: O Servidor Vítima (Fake Bank) O aluno roda isso no Terminal 1.
"""

# fake_bank_server.py
from flask import Flask, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form.get('username')
        pwd = request.form.get('password')
        print(f"[SERVIDOR] Recebi login: {user} / {pwd}")
        return "Login falhou (propositalmente)"

    return '''
        <form method="post">
            User: <input type="text" name="username"><br>
            Pass: <input type="password" name="password"><br>
            <input type="submit" value="Login">
        </form>
    '''


if __name__ == '__main__':
    # Roda na porta 8080 em HTTP puro (texto claro)
    app.run(host='0.0.0.0', port=8080)



"""
Passo B: O Sniffer Hacker (Credential Harvester) O aluno coda isso no Terminal 2. 
Ele vai procurar por palavras-chave específicas dentro dos pacotes: username, password, user, pass.
"""

# credential_sniffer.py
from scapy.all import *
import re

# Cores
RED = "\033[91m"
RESET = "\033[0m"


def extract_credentials(packet):
    if packet.haslayer(Raw):
        load = packet[Raw].load.decode(errors='ignore')

        # Palavras-chave comuns em formulários de login HTML
        keywords = ["username", "user", "login", "password", "pass"]

        # Se alguma palavra-chave estiver no pacote
        if any(key in load.lower() for key in keywords):
            print(f"\n{RED}[!] POTENCIAL CREDENCIAL CAPTURADA!{RESET}")
            print(f"[*] Origem: {packet[IP].src}")
            print(f"[*] Dados Brutos:\n{load}\n")


print("[*] Monitorando logins HTTP...")
sniff(filter="tcp port 8080", prn=extract_credentials, store=False)


"""
A Experiência:
O aluno abre o navegador e vai em http://localhost:8080.
Digita admin e senha supersecreta123.
No Terminal 2, o Sniffer acende em vermelho e mostra: username=admin&password=supersecreta123.
Lição: "É por isso que o cadeado verde (HTTPS) é obrigatório."
"""

#%% V4

"""
Detecção de Intrusão (O Sniffer Defensivo)

Para fechar, invertemos o papel. Como saber se alguém está escaneando nossa rede (como fizemos na aula de Port Scanner)?
O Desafio: Detectar um SYN Scan (o scan rápido que ensinamos antes).
Lógica: Se recebermos muitos pacotes SYN em pouco tempo de um mesmo IP, é um ataque.
"""

from scapy.all import *
from collections import defaultdict

# Dicionário para contar pacotes por IP
syn_counter = defaultdict(int)
THRESHOLD = 15  # Limite de pacotes para considerar ataque


def detect_scan(packet):
    # Verifica se é TCP e se a Flag é SYN (S)
    if packet.haslayer(TCP) and packet[TCP].flags == "S":
        ip_src = packet[IP].src
        syn_counter[ip_src] += 1

        if syn_counter[ip_src] > THRESHOLD:
            print(f"\033[91m[!] ALERTA: Port Scan detectado vindo de {ip_src}!\033[0m")
            # Reseta para não spammar
            syn_counter[ip_src] = 0


print("[*] IDS (Intrusion Detection System) Simples Ativo...")
sniff(filter="tcp", prn=detect_scan, store=False)

"""
Atividade: Peça para o aluno rodar o nmap ou o Port Scanner que criaram na aula anterior contra a própria máquina. O IDS vai gritar.
"""


#%% Exercício 1
"""
(O Historiador): Modifique o sniffer básico para não apenas mostrar na tela, 
mas salvar todos os pacotes capturados em um arquivo .pcap. 
O objetivo é poder abrir esse arquivo depois no Wireshark.
"""
from scapy.all import *

# PcapWriter permite salvar pacotes conforme chegam (append=True)
pktdump = PcapWriter("captura_aula.pcap", append=True, sync=True)

def save_packet(packet):
    # Salva no arquivo
    pktdump.write(packet)

    # Mostra um resumo na tela só para sabermos que está vivo
    if packet.haslayer(IP):
        print(f"[*] Capturado: {packet[IP].src} -> {packet[IP].dst}")


print("[*] Gravando pacotes em 'captura_aula.pcap' (CTRL+C para parar)...")
sniff(prn=save_packet, store=False)



#%% Exercício 2
"""
(O Fotógrafo): Aprofunde-se na inspeção de Magic Bytes. 
Crie um script que analise o payload e alerte: 
[+] Imagem PNG detectada ou [+] Imagem JPG detectada, 
baseando-se nos cabeçalhos hexadecimais dos arquivos.
"""

from scapy.all import *

def detect_images(packet):
    if packet.haslayer(Raw):
        payload = packet[Raw].load

        # Verificando assinaturas de arquivo (Magic Bytes)
        if payload.startswith(b'\x89PNG'):
            print(f"\033[92m[+] Imagem PNG interceptada de {packet[IP].src}!\033[0m")
        elif payload.startswith(b'\xff\xd8'):
            print(f"\033[93m[+] Imagem JPEG interceptada de {packet[IP].src}!\033[0m")


print("[*] Monitorando transferência de imagens...")
sniff(filter="tcp port 80", prn=detect_images, store=False)

#%% Exercício 3
"""
O Policial de URL): Crie um monitor HTTP que extraia 
e monte a URL completa que o usuário está visitando (combinando o campo Host com o caminho GET).
"""

from scapy.all import *


def get_url(packet):
    if packet.haslayer(Raw):
        # Tenta decodificar bytes para string
        try:
            load = packet[Raw].load.decode('utf-8', 'ignore')
        except:
            return

        # Verifica se é uma requisição GET
        if "GET " in load and "Host: " in load:
            # Divide o payload em linhas
            lines = load.split('\r\n')

            host = ""
            path = ""

            for line in lines:
                if line.startswith("Host: "):
                    host = line.split("Host: ")[1]
                if line.startswith("GET "):
                    # Pega o que está entre "GET " e " HTTP/1.1"
                    path = line.split(" ")[1]

            if host and path:
                print(f"[+] URL Visitada: http://{host}{path}")


print("[*] Sniffer de URLs ativo...")
sniff(filter="tcp port 80", prn=get_url, store=False)


#%% Exercício 4
"""
(O Vigia de DNS): Quase todo malware precisa resolver um domínio para contactar seu criador. 
Crie um script que monitore a porta 53 (UDP) e imprima em tempo real: [?] Alvo perguntou o IP de: www.site-malicioso.com.
"""
from scapy.all import *


def dns_monitor(packet):
    # Verifica se o pacote tem a camada de Consulta DNS (DNSQR)
    if packet.haslayer(DNSQR):
        # query_name vem em bytes, ex: b'google.com.'
        query = packet[DNSQR].qname.decode('utf-8')

        # IP de quem perguntou
        src_ip = packet[IP].src

        print(f"[?] {src_ip} está procurando por: {query}")


print("[*] Monitor de DNS iniciado (UDP Port 53)...")
# Filtro específico para UDP porta 53
sniff(filter="udp port 53", prn=dns_monitor, store=False)




#%% Exercício 5
"""
(O Espião de FTP): O protocolo FTP (Porta 21) é tão inseguro quanto HTTP. 
Crie um script focado exclusivamente em capturar comandos USER e PASS de conexões FTP.
"""

from scapy.all import *
import re


def ftp_sniffer(packet):
    if packet.haslayer(Raw):
        try:
            load = packet[Raw].load.decode('utf-8', 'ignore')
        except:
            return

        # Regex para capturar USER ou PASS seguido de qualquer coisa até o fim da linha
        # (?i) torna case-insensitive
        user_match = re.search(r'(?i)USER (.*)', load)
        pass_match = re.search(r'(?i)PASS (.*)', load)

        if user_match:
            print(f"[+] FTP USER Detectado: {user_match.group(1).strip()}")

        if pass_match:
            print(f"\033[91m[!] FTP PASS Detectado: {pass_match.group(1).strip()}\033[0m")


print("[*] Monitorando credenciais FTP (Porta 21)...")
# Para testar, você pode usar o site 'test.rebex.net' que é um servidor FTP de teste público
# Ou subir o seu 'vulnerable_server.py' da aula anterior adaptado para FTP real.
sniff(filter="tcp port 21", prn=ftp_sniffer, store=False)





















