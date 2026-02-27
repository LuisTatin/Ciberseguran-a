#%% V1

"""
1. Conceito: O Handshake e a Porta Antes de codar, precisamos entender o que estamos procurando.
Uma porta "aberta" significa que há um serviço ouvindo. Para confirmar isso, o protocolo TCP usa o Three-Way Handshake.
SYN: "Olá, quero conectar."
SYN-ACK: "Olá, recebi seu pedido. Vamos conversar."
ACK: "Ok, conexão estabelecida."
Se a porta estiver fechada, o servidor responde com um pacote RST (Reset).
Se houver um firewall bloqueando, o pacote pode ser simplesmente descartado (Drop), causando um timeout.
2. O Código: O "Socket" Básico Python nos dá acesso direto à API de rede do sistema operacional via biblioteca socket.

"""
import socket


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#nslookup example.com

result = s.connect_ex(('216.239.38.120', 80))
if result == 0:
     print(f"[+] Porta {80} ABERTA")
else:
# Num scanner real, geralmente ignoramos portas fechadas para limpar a tela
     pass
s.close()


#%% V2
import socket

def scan_single_port(ip, port):
    try:
        # AF_INET = IPv4, SOCK_STREAM = TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Timeout é crucial. Sem ele, o script trava em portas filtradas.
        s.settimeout(1.0)
        # connect_ex retorna 0 se sucesso, ou um código de erro se falha
        result = s.connect_ex((ip, port))
        if result == 0:
            print(f"[+] Porta {port} ABERTA")
        else:
        # Num scanner real, geralmente ignoramos portas fechadas para limpar a tela
            pass
        s.close()
    except Exception as e:
        print(f"[-] Erro na varredura: {e}")

# Teste em localhost
if __name__ == "__main__":
    target = input("Alvo (IP): ")
    scan_single_port(target, 80)

#%% V3

"""
Um scanner que verifica uma porta por vez manualmente é inútil. Precisamos varrer ranges.
1. A Lógica Sequencial (E por que ela é ruim) Vamos iterar sobre um intervalo de portas. 
O problema? É lento. Se cada porta demorar 1 segundo (timeout) e você varrer 1000 portas filtradas, você esperará ~16 minutos.
2. O Código: Varredura Sequencial com Banner Grabbing Vamos adicionar uma funcionalidade extra: 
Banner Grabbing. Se a porta estiver aberta, queremos ler o que o serviço diz (ex: versão do SSH ou HTTP).
"""

def scan_range(ip, start_port, end_port):
    print(f"[*] Iniciando varredura em {ip}...")

    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((ip, port))

        if result == 0:
            try:
                # Tentar pegar o banner
                s.send(b'HEAD / HTTP/1.0\r\n\r\n')  # Gatilho genérico
                banner = s.recv(1024).decode().strip()
                print(f"[+] Porta {port}: ABERTA | Banner: {banner[:50]}")
            except:
                print(f"[+] Porta {port}: ABERTA | Banner: N/A")

        s.close()

# Isso ainda é lento (single-thread), mas funcional.

#%% V4
"""
Aqui é onde o script se torna uma ferramenta real. 
Operações de rede são I/O Bound (o processador fica ocioso esperando a rede). 
Podemos usar Threads para lançar 100 conexões simultâneas.

1. O Código: Implementando ThreadPoolExecutor Vamos usar a biblioteca moderna concurrent.futures.
"""

import socket
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime


def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        result = s.connect_ex((ip, port))
        if result == 0:
            print(f"[+] Porta {port} está ABERTA no host {ip}")
        s.close()
    except:
        pass


def runner(target_ip, ports_to_scan):
    print(f"[*] Iniciando varredura Multithread em {target_ip}")
    start_time = datetime.now()

    # max_workers define quantas threads simultâneas (ex: 100 conexões de uma vez)
    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in ports_to_scan:
            executor.submit(scan_port, target_ip, port)

    end_time = datetime.now()
    print(f"[*] Varredura finalizada em {end_time - start_time}")

target = "216.239.38.120"  # Mude para seu alvo
ports = range(1, 1025)  # Portas comuns
runner(target, ports)

#%% V5
"""
Até agora fizemos o "TCP Connect Scan" (o sistema operacional completa a conexão). Isso gera logs no servidor alvo. Agora faremos o SYN Scan (Half-open).
1. Conceito: Half-Open Scan
Nós enviamos um SYN. Se recebermos SYN-ACK, a porta está aberta. Ao invés de mandar o ACK final, nós mandamos um RST (Reset).
Vantagem: É mais rápido e, em sistemas antigos, não era logado.
Requisito: Precisa de privilégios de root ou Administrator para manipular pacotes crus (Raw Sockets).
2. O Código: Usando Scapy
"""

from scapy.all import *
import logging

# Desativar logs verbosos do Scapy
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)

def syn_scan(target, port):
    # Criar pacote IP -> TCP
    # Flags="S" significa SYN
    packet = IP(dst=target) / TCP(dport=port, flags="S")

    # sr1 envia o pacote e espera 1 resposta
    response = sr1(packet, timeout=1, verbose=0)

    if response:
        # 0x12 (hex) é SYN-ACK (SYN=2 + ACK=16)
        if response.haslayer(TCP):
            flags = response.getlayer(TCP).flags
            if flags == 0x12:
                # Enviar RST para fechar conexão educadamente (stealth)
                rst_pkt = IP(dst=target) / TCP(dport=port, flags="R")
                send(rst_pkt, verbose=0)
                return True
            elif flags == 0x14:
                # 0x14 é RST-ACK (Porta Fechada)
                return False
    return False


target = "192.168.1.10"  # IP Local
print(f"[*] Iniciando SYN Scan (ROOT REQUIRED) em {target}")
for p in [21, 22, 80, 443, 3306]:
    if syn_scan(target, p):
        print(f"[!] Porta {p} ABERTA (SYN Detectado)")

#%% Exercício 1

"""
Ver Porta 80 Aberta é útil, mas o scanner deve informar ao operador qual serviço provavelmente roda ali. 
A Missão: Modifique seu scanner simples para que, ao encontrar uma porta aberta,
ele diga o nome do serviço padrão (ex: http, ssh, ftp). Dica: Use socket.getservbyport().
"""

import socket

import socket

def get_service_name(port):
    try:
        # Tenta descobrir o nome do serviço (ex: 80 -> http)
        service = socket.getservbyport(port, "tcp")
        return service
    except OSError:
        return "Desconhecido"

# Teste rápido
if __name__ == "__main__":
    print(f"Porta 80: {get_service_name(80)}")
    print(f"Porta 4444: {get_service_name(4444)}")

#%% Exercício 2
"""
O Problema: Hardcodar IPs e portas no código (target = "127.0.0.1") 
é coisa de amador. Ferramentas reais recebem argumentos. 
A Missão: Implemente a biblioteca argparse. 
O usuário deve poder rodar: python scanner.py -t 192.168.1.5 -p 80,443,8080 
Dica: Trate a string de portas para transformá-la em uma lista de inteiros.
"""
import argparse


def parse_arguments():
    parser = argparse.ArgumentParser(description="CyPy Port Scanner - Level 2")
    # Argumento obrigatório do alvo
    parser.add_argument("-t", "--target", dest="target", required=True, help="IP ou Hostname alvo")
    # Argumento das portas. Aceita string tipo "21,22,80"
    parser.add_argument("-p", "--ports", dest="ports", required=True,
                        help="Lista de portas separadas por vírgula (ex: 21,80,443)")
    args = parser.parse_args()
    # Processamento: "80,443" -> [80, 443]
    try:
        port_list = [int(p) for p in args.ports.split(',')]
    except ValueError:
        print("[-] Erro: Formato de portas inválido. Use números separados por vírgula.")
        exit()

    return args.target, port_list

if __name__ == "__main__":
    target, ports = parse_arguments()
    print(f"[*] Alvo definido: {target}")
    print(f"[*] Portas a varrer: {ports}")
#%% Exercício 3
"""
O Problema: Em um Pentest real, você escaneia centenas de hosts. Você precisa salvar isso para o relatório final.
 Prints no terminal se perdem. A Missão: 
 Faça o scanner salvar os resultados das portas abertas em um arquivo JSON estruturado. 
 Dica: Crie um dicionário para os resultados e use json.dump.
"""
import json
from datetime import datetime

def save_to_json(target_ip, open_ports_list, filename="scan_report.json"):
    data = {
        "target": target_ip,
        "scan_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_open": len(open_ports_list),
        "results": open_ports_list  # Lista de dicionários
    }
    try:
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print(f"[+] Relatório salvo com sucesso em: {filename}")
    except Exception as e:
        print(f"[-] Erro ao salvar arquivo: {e}")

# Exemplo de estrutura de dados que a função espera receber:
# lista_exemplo = [{"port": 80, "service": "http"}, {"port": 22, "service": "ssh"}]
# save_to_json("192.168.0.1", lista_exemplo)

#%% Exercício 4
"""
O Problema: Usuários cometem erros. O que acontece se o usuário digitar um hostname (google.com) em vez de IP? 
Ou se colocar portas inválidas? 
A Missão: Adicione uma função que resolva DNS para IP antes de escanear. Dica: Use socket.gethostbyname().
"""
import socket
import sys

def resolve_target(target):
    try:
        # Converte hostname para IPv4
        ip = socket.gethostbyname(target)
        print(f"[*] Alvo resolvido: {target} -> {ip}")
        return ip
    except socket.gaierror:
        print(f"[-] Erro Crítico: Não foi possível resolver o hostname '{target}'.")
        sys.exit(1)

# Teste
# ip = resolve_target("google.com")

#%% Exercício 5
"""
O Problema: Scripts soltos são difíceis de manter. A Missão (Final): Junte TUDO o que aprendeu acima em uma Classe CyPyScanner.
Recebe argumentos via CLI.
Usa Multithreading.
Identifica nomes de serviços.
Resolve DNS.
Salva em JSON.
"""

import socket
import argparse
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import sys


class CyPyScanner:
    def __init__(self, target, ports, output_file):
        self.target = target
        self.ports = ports
        self.output_file = output_file
        self.ip = self._resolve_ip(target)
        self.results = []
        # Lock para evitar condição de corrida ao escrever na lista/tela
        self.lock = threading.Lock()

    def _resolve_ip(self, target):
        try:
            return socket.gethostbyname(target)
        except socket.gaierror:
            print(f"[-] Erro: Não foi possível resolver o host {target}")
            sys.exit(1)

    def _get_service_name(self, port):
        try:
            return socket.getservbyport(port, "tcp")
        except:
            return "unknown"

    def _scan_worker(self, port):
        """Função executada por cada thread individualmente"""
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)  # Timeout curto para agilidade

        try:
            result = s.connect_ex((self.ip, port))
            if result == 0:
                service = self._get_service_name(port)

                # Região Crítica: Apenas uma thread imprime/salva por vez
                with self.lock:
                    print(f"[+] Aberta: {port} \t[{service}]")
                    self.results.append({
                        "port": port,
                        "service": service
                    })
            s.close()
        except Exception:
            pass

    def save_report(self):
        report_data = {
            "target": self.target,
            "ip": self.ip,
            "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "open_ports": self.results
        }
        try:
            with open(self.output_file, "w") as f:
                json.dump(report_data, f, indent=4)
            print(f"\n[*] Relatório JSON salvo em: {self.output_file}")
        except Exception as e:
            print(f"[-] Erro ao salvar JSON: {e}")

    def run(self):
        print(f"[*] Iniciando CyPy Scanner em {self.target} ({self.ip})")
        print(f"[*] Varrendo {len(self.ports)} portas com 50 threads...")
        print("-" * 40)

        # Gerenciador de contexto para Thread Pool
        with ThreadPoolExecutor(max_workers=50) as executor:
            # Mapeia a função _scan_worker para cada porta na lista
            executor.map(self._scan_worker, self.ports)

        print("-" * 40)
        print("[*] Varredura finalizada.")
        self.save_report()


# --- Bloco Principal de Execução ---
if __name__ == "__main__":
    # Parsing de argumentos (Nível 2 integrado)
    parser = argparse.ArgumentParser(description="CyPy Scanner - Advanced")
    parser.add_argument("-t", "--target", required=True, help="Alvo (IP ou Domain)")
    parser.add_argument("-p", "--ports", required=True, help="Portas (ex: 80,443,8080 ou 'common')")
    parser.add_argument("-o", "--output", default="scan_result.json", help="Arquivo de saída (JSON)")

    args = parser.parse_args()

    # Tratamento simples para portas
    target_ports = []
    if args.ports == 'common':
        target_ports = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3306, 8080]
    else:
        try:
            target_ports = [int(p) for p in args.ports.split(',')]
        except ValueError:
            print("[-] Erro: Lista de portas inválida.")
            sys.exit(1)

    # Instancia e roda a classe
    scanner = CyPyScanner(args.target, target_ports, args.output)
    scanner.run()
























