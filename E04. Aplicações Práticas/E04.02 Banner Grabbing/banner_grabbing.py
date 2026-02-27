"""
O Banner Grabbing é a fase de "Reconhecimento Ativo" onde deixamos de olhar
para a porta fechada e começamos a interagir com quem está do outro lado.
É aqui que descobrimos se o servidor roda um Apache 2.4.49 (vulnerável) ou um IIS 10.0 (seguro).

"""

#%% V1
"""
Para testar um scanner de vulnerabilidades, precisamos de algo vulnerável. 
Não vamos depender da sorte na internet. 
A Solução: Vamos escrever um script Python simples que finge ser um serviço 
FTP antigo e perigoso (o infame vsFTPd 2.3.4, que tinha um backdoor).

1. O Código do Alvo (vulnerable_server.py) O aluno deve rodar isso no Terminal 1. 
É um servidor simples que escuta e responde com um banner específico.
"""

# Terminal 1: O Alvo (vulnerable_server.py)
import socket

def start_vuln_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Bind no localhost, porta 2121 (para não precisar de root)
    server.bind(("0.0.0.0", 2121))
    server.listen(5)

    print("[*] SERVIDOR ALVO RODANDO NA PORTA 2121...")
    print("[*] Simulando serviço: vsFTPd 2.3.4 (Backdoored)")

    while True:
        client, addr = server.accept()
        print(f"[*] Conexão recebida de: {addr[0]}")

        # Envia o banner "maldito" que nosso scanner vai caçar
        banner = b"220 (vsFTPd 2.3.4)\r\n"
        client.send(banner)
        client.close()


if __name__ == "__main__":
    start_vuln_server()

"""
Explique que bind e listen são o oposto de connect.

Mostre que estamos forjando a assinatura digital do serviço. Isso ensina como Honeypots (armadilhas) funcionam.
"""

#%% V2

"""
Agora, no Terminal 2, vamos construir o scanner que não apenas lê o banner, 
mas consulta um "banco de dados" interno de vulnerabilidades críticas.

1. O Banco de Dados de Vulnerabilidades Em vez de apenas imprimir texto, nosso scanner terá inteligência.
"""
# Dicionário de CVEs conhecidas (Exemplo didático)
vuln_db = {
    "vsFTPd 2.3.4": "CVE-2011-2523 (Backdoor Command Execution)",
    "FreeFloat Ftp Server 1.0": "Buffer Overflow",
    "3Com 3CDaemon FTP Server 2.0": "Remote DoS",
}

# Terminal 2: O Atacante (cve_scanner.py)
import socket
import time

# Cores para o terminal (ANSI Escape Codes)
RED = "\033[91m"
GREEN = "\033[92m"
RESET = "\033[0m"


def check_vulnerability(banner):
    # Simulação de banco de dados de assinaturas
    vulns = {
        "vsFTPd 2.3.4": "ALERTA CRÍTICO: Backdoor Detectado (CVE-2011-2523)",
        "Apache/2.2.8": "Vulnerável a Slowloris",
    }

    for software, flaw in vulns.items():
        if software in banner:
            return f"{RED}[!] {flaw}{RESET}"
    return f"{GREEN}[+] Serviço parece seguro ou desconhecido{RESET}"


def scan_target(ip, port):
    print(f"[*] Conectando ao alvo {ip}:{port}...")
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect((ip, port))

        # Recebendo o banner (Banner Grabbing)
        banner = s.recv(1024).decode().strip()
        print(f"[*] Banner Capturado: '{banner}'")

        # Análise de Vulnerabilidade
        resultado = check_vulnerability(banner)
        print(f"\n{resultado}")

    except Exception as e:
        print(f"[-] Erro: {e}")
    finally:
        s.close()


if __name__ == "__main__":
    # Atacando nosso próprio servidor falso
    scan_target("127.0.0.1", 2121)

#%% Exercício 1

"""
Expanda o Banco de Dados Adicione 3 novas assinaturas ao dicionário vuln_db (pesquise CVEs reais de FTP ou SSH). 
Modifique o vulnerable_server.py para alternar aleatoriamente qual banner ele entrega cada vez que você conecta. 
Objetivo: Testar se o scanner identifica diferentes ameaças dinamicamente.
"""

# Servidor

import socket
import random


def start_vuln_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 2121))
    server.listen(5)
    print("[*] SERVER ALVO ATIVO NA PORTA 2121 (Modo: Aleatório)")

    # Lista de banners possíveis (Alguns seguros, outros perigosos)
    banners = [
        b"220 (vsFTPd 2.3.4)\r\n",  # VULNERÁVEL
        b"220 FTP Server ready.\r\n",  # SEGURO (Genérico)
        b"220 3Com 3CDaemon Version 2.0\r\n",  # VULNERÁVEL
        b"220 Microsoft FTP Service\r\n"  # SEGURO
    ]

    while True:
        client, addr = server.accept()
        # Escolhe um banner aleatório da lista
        selected_banner = random.choice(banners)
        print(f"[*] Conexão de {addr[0]} -> Entregando banner: {selected_banner.strip()}")

        client.send(selected_banner)
        client.close()


if __name__ == "__main__":
    start_vuln_server()


#Scanner atualizado

vuln_db = {
    "vsFTPd 2.3.4": "CVE-2011-2523 (Backdoor)",
    "3Com 3CDaemon": "CVE-2005-0277 (Remote Buffer Overflow)"
}
# O resto da lógica permanece igual. Rode o scanner várias vezes e veja resultados diferentes.


#%% Exercício 2
"""
Gatilho HTTP Malicioso Modifique o scanner. Se a porta for 80, envie um request GET. 
Se o servidor responder com Server: Apache-Coyote/1.1, 
imprima um alerta de vulnerabilidade específico. Objetivo: Praticar Active Grabbing com lógica condicional.
"""

import socket

def scan_smart(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)

    try:
        s.connect((ip, port))

        # Lógica de Gatilho (Active Grabbing)
        if port == 80 or port == 8080:
            print(f"[*] Porta Web {port} detectada. Enviando Gatilho HTTP...")
            # Envia um request real
            trigger = b"GET / HTTP/1.1\r\nHost: target\r\n\r\n"
            s.send(trigger)

        # Recebe a resposta (Seja do FTP passivo ou do HTTP ativo)
        banner = s.recv(1024).decode('utf-8', errors='ignore')

        # Análise específica
        if "Apache-Coyote/1.1" in banner:
            print("\033[91m[!] ALERTA: Apache Tomcat Antigo Detectado (Potencialmente Vulnerável)\033[0m")
        else:
            print(f"[+] Banner recebido: {banner[:50]}...")

    except Exception as e:
        print(f"[-] Erro: {e}")
    finally:
        s.close()


# Para testar isso, você precisaria de um servidor web real ou simular um no Terminal 1 respondendo a HTTP.



#%% Exercício 3
"""
O Modo "Stealth" (Log Analysis) No vulnerable_server.py, adicione um sistema de log que salva o IP de quem conectou 
e o horário em um arquivo intruder_log.txt.
"""


import socket
from datetime import datetime

def log_intrusion(ip, raw_banner):
    # Abre o arquivo em modo 'append' (adicionar ao final)
    with open("intruder_log.txt", "a") as log:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log.write(f"[{timestamp}] ALERTA: Conexão de {ip}. Banner entregue: {raw_banner}\n")
    print(f"[!] Log gravado para o IP {ip}")

def start_logged_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 2121))
    server.listen(5)
    print("[*] SERVER MONITORADO ATIVO NA PORTA 2121")

    banner = b"220 (vsFTPd 2.3.4)\r\n"

    while True:
        client, addr = server.accept()
        # Antes de fechar, logamos a atividade
        log_intrusion(addr[0], banner)
        client.send(banner)
        client.close()

if __name__ == "__main__":
    start_logged_server()



#%% Exercício 4
"""
Bruteforce Simulado Se o Scanner detectar "vsFTPd 2.3.4", faça o script perguntar: "Deseja tentar login padrão? (s/n)". 
Se sim, o script deve enviar USER smiley e PASS 12345. 
Nota: Não precisa funcionar de verdade, apenas envie os bytes. O objetivo é a lógica de automação pós-detecção.
"""


def check_and_exploit(s, banner):
    if "vsFTPd 2.3.4" in banner:
        print("\033[91m[!] ALVO VULNERÁVEL DETECTADO!\033[0m")

        # Interação com o usuário
        choice = input(">>> Deseja tentar o login backdoor padrão? (s/n): ")

        if choice.lower() == 's':
            print("[*] Enviando payload malicioso...")
            # O backdoor do vsFTPd era ativado com um user terminado em :)
            try:
                s.send(b"USER smiley:)\r\n")
                s.send(b"PASS 12345\r\n")
                print("[+] Payload enviado. Se fosse real, a porta 6200 abriria agora.")
            except:
                print("[-] Conexão caiu durante o exploit.")
        else:
            print("[*] Abortando ataque.")


# Integre isso dentro da sua função scan_target logo após receber o banner.
# Nota: Você precisará não fechar o socket 's' imediatamente para poder enviar os dados.




#%% Exercício 5
"""
Combine tudo. Crie um script que:

Aceite uma faixa de IP (ex: 192.168.1.1 a 192.168.1.50).
Teste a porta 21 em cada IP.
Se aberta, pegue o banner.
Compare com seu banco de CVEs.
Gere um relatório HTML com os IPs vulneráveis em destaque.
"""

import socket

# Configuração
TARGET_IP_BASE = "127.0.0."  # Vamos simular IPs locais
START_IP = 1
END_IP = 5  # Escanear do .1 ao .5 para ser rápido
PORT = 2121

# Dicionário de CVEs
VULN_DB = {
    "vsFTPd 2.3.4": "CRÍTICO: Backdoor RCE",
    "3Com": "ALTO: Buffer Overflow"
}


def scan_range():
    results = []
    print(f"[*] Iniciando varredura na rede {TARGET_IP_BASE}x na porta {PORT}")

    for i in range(START_IP, END_IP + 1):
        ip = f"{TARGET_IP_BASE}{i}"

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)

            # Tenta conectar
            if s.connect_ex((ip, PORT)) == 0:
                # Se conectar, pega o banner
                s.send(b"HELP\r\n")  # Gatilho genérico
                banner = s.recv(1024).decode().strip()

                status = "Seguro/Desconhecido"
                css_class = "safe"

                # Checa vulnerabilidade
                for vuln_sig, vuln_name in VULN_DB.items():
                    if vuln_sig in banner:
                        status = vuln_name
                        css_class = "danger"

                print(f"[+] {ip} -> {banner} | {status}")
                results.append({"ip": ip, "banner": banner, "status": status, "class": css_class})

            s.close()
        except:
            pass  # IP Offline ou porta fechada

    generate_html(results)


def generate_html(data):
    html = """
    <html>
    <head>
        <style>
            body { font-family: sans-serif; background: #222; color: #fff; }
            table { width: 80%; margin: auto; border-collapse: collapse; }
            th, td { padding: 10px; border: 1px solid #444; text-align: left; }
            th { background: #333; }
            .danger { color: #ff4444; font-weight: bold; }
            .safe { color: #44ff44; }
        </style>
    </head>
    <body>
        <h1 style="text-align:center">Relatório de Vulnerabilidade CyPy</h1>
        <table>
            <tr><th>IP</th><th>Banner Capturado</th><th>Status</th></tr>
    """

    for row in data:
        html += f"""
        <tr>
            <td>{row['ip']}</td>
            <td>{row['banner']}</td>
            <td class="{row['class']}">{row['status']}</td>
        </tr>
        """

    html += "</table></body></html>"

    with open("relatorio.html", "w") as f:
        f.write(html)
    print(f"\n[*] Relatório gerado: relatorio.html (Abra no navegador)")


if __name__ == "__main__":
    # DICA: Para testar isso, o seu 'vulnerable_server.py' deve estar rodando!
    # Como ele roda em 0.0.0.0, ele responderá em 127.0.0.1.
    scan_range()









