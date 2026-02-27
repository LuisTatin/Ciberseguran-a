"""
Você pediu para entrar no mundo da Quebra de Senhas (Password Cracking).
Se o Port Scanner é bater na porta e o Sniffer é escutar a conversa,
o Hash Cracker é a arte de criar a chave mestra para uma fechadura que foi desenhada matematicamente para não abrir.

Para esta aula, o "Fator Uau" será recuperar acesso a um "Banco de Dados Vazado" simulado.
Não vamos quebrar hashes aleatórios; vamos quebrar as credenciais de usuários fictícios de uma corporação.

!!!! Regra de Ouro: Quebrar hashes de terceiros sem permissão é crime. As técnicas ensinadas aqui servem para:
Auditar a força das senhas da sua própria organização.
Testar se seus sistemas armazenam senhas de forma segura (com Salt).
Recuperar acesso a sistemas legados onde a senha foi perdida e você é o administrador.


Estrutura da Aula: O Chaveiro Digital
Objetivo: Criar ferramentas em Python para realizar ataques de Dicionário e Força Bruta contra
hashes MD5 e SHA256, entendendo o conceito de Salting.

Materiais Necessários:
Python instalado.
Uma "Wordlist" (vamos criar uma pequena na aula).
"""

#%% V1
"""
A Matemática Não-Reversível (Hashing)

1. Conceito: Criptografia vs. Hashing A maioria confunde.
Criptografia (Bidirecional): Tenho a chave, tranco o cofre. Tenho a chave, abro o cofre.
Hashing (Unidirecional): Eu passo a senha num moedor de carne. Sai um hambúrguer (o Hash). Não dá para transformar o hambúrguer de volta em boi.
Como quebramos? Pegamos outro boi, moemos e vemos se o hambúrguer sai igual. Se sair, descobrimos o boi original.
"""

import hashlib


def string_to_hash(password):
    # Precisamos codificar a string para bytes antes de hashear
    password_bytes = password.encode('utf-8')

    # MD5 (Antigo, rápido, inseguro)
    md5_hash = hashlib.md5(password_bytes).hexdigest()

    # SHA256 (Padrão atual, mais seguro)
    sha256_hash = hashlib.sha256(password_bytes).hexdigest()

    return md5_hash, sha256_hash

if __name__ == "__main__":
    pwd = input("Digite uma senha para hashear: ")
    md5, sha256 = string_to_hash(pwd)

    print(f"\n[+] Senha: {pwd}")
    print(f"[+] MD5 ({len(md5)} chars):    {md5}")
    print(f"[+] SHA256 ({len(sha256)} chars): {sha256}")

"""
Atividade: Peça para o aluno hashear "123456". Resultado MD5: e10adc3949ba59abbe56e057f20f883e. 
Explique que se ele jogar isso no Google, o Google já "quebrou" porque é muito comum.
"""

#%% V2

"""
Seres humanos são previsíveis. Eles usam "senha123", "flamengo", "admin". Por que testar aab3#$ se a senha provável é batata?

1. Preparando o Cenário (O "Vazamento") Crie um arquivo chamado leaked_db.txt com o seguinte conteúdo (Usuário:HashMD5):
admin:21232f297a57a5a743894a0e4a801fc3
roberto:e10adc3949ba59abbe56e057f20f883e
alice:5f4dcc3b5aa765d61d8327deb882cf99
"""

import hashlib

# Cores
GREEN = "\033[92m"
RESET = "\033[0m"


def dictionary_attack(target_hash, wordlist_file):
    print(f"[*] Tentando quebrar: {target_hash}")

    try:
        with open(wordlist_file, "r", encoding="utf-8", errors="ignore") as f:
            for word in f:
                word = word.strip()  # Remove quebras de linha

                # Gera o hash da palavra atual
                attempt_hash = hashlib.md5(word.encode()).hexdigest()

                if attempt_hash == target_hash:
                    return f"{GREEN}[+] SUCESSO! Senha encontrada: {word}{RESET}"

        return "[-] Senha não encontrada na wordlist."
    except FileNotFoundError:
        return "[-] Erro: Arquivo de wordlist não encontrado."


if __name__ == "__main__":
    # Hash do usuário 'admin' do nosso vazamento
    target = "21232f297a57a5a743894a0e4a801fc3"
    print(dictionary_attack(target, "wordlist.txt"))

#%% V3
"""
Força Bruta Pura (O Método Exaustivo)

E se a senha não estiver no dicionário? E se for aaa1? Temos que gerar todas as combinações. 
Atenção: Python é lento para isso. Ferramentas como Hashcat usam a placa de vídeo (GPU) para testar bilhões por segundo.
O Python testará milhares. Mas serve para entender a lógica.
1. O Código: itertools Vamos usar a biblioteca itertools para gerar permutações.
"""

import hashlib
import itertools
import string
import time


def brute_force(target_hash, max_length=4):
    # Caracteres a testar (letras minúsculas + números)
    chars = string.ascii_lowercase + string.digits
    print(f"[*] Iniciando Brute Force (Max chars: {max_length})...")

    start_time = time.time()

    # Loop pelo tamanho da senha (1 char, 2 chars, 3 chars...)
    for length in range(1, max_length + 1):
        # Gera todas as combinações possíveis desse tamanho
        for guess_tuple in itertools.product(chars, repeat=length):
            # Junta a tupla ('a', 'b') virando 'ab'
            guess = ''.join(guess_tuple)

            attempt = hashlib.md5(guess.encode()).hexdigest()

            if attempt == target_hash:
                end_time = time.time()
                print(f"\n\033[92m[+] QUEBRADA EM {end_time - start_time:.2f}s: {guess}\033[0m")
                return

    print("[-] Falha ao quebrar com os parâmetros atuais.")


if __name__ == "__main__":
    # Hash de "abc" (simples para ser rápido)
    target = "900150983cd24fb0d6963f7d28e17f72"
    brute_force(target, 4)


#%% V4

"""
O Pesadelo do Hacker (Salting)
Agora vamos separar os amadores dos profissionais. Se dois usuários têm a senha "123456", eles terão o mesmo hash MD5.
Isso permite ataques de Rainbow Table (tabelas pré-calculadas).
Para evitar isso, administradores usam Salt (Sal).
Hash Simples: md5("senha")
Hash com Salt: md5("senha" + "k3yR@nd0m")
O salt é um valor aleatório único por usuário. Mesmo que a senha seja igual, o hash final é diferente.
O Desafio: Para quebrar um hash com salt, precisamos saber qual é o salt usado 
(geralmente ele vaza junto com o hash no banco de dados, no formato salt$hash ou hash:salt).
"""

def salted_crack(target_hash, salt, wordlist):
    print(f"[*] Tentando quebrar hash com Salt: {salt}")

    with open(wordlist, "r") as f:
        for word in f:
            word = word.strip()

            # A lógica de concatenação depende do sistema (Ex: salt + senha, senha + salt, etc)
            # Vamos assumir o padrão simples: senha + salt
            combo = word + salt
            attempt = hashlib.md5(combo.encode()).hexdigest()

            if attempt == target_hash:
                return f"\033[92m[+] SENHA PURA: {word}\033[0m"
    return "[-] Falha."


if __name__ == "__main__":
    # Cenário: Senha é "admin", Salt é "X8z"
    # md5("adminX8z") = ...
    salt = "X8z"
    real_hash = hashlib.md5(b"adminX8z").hexdigest()  # Simulando o que achamos no DB

    print(f"Alvo: {real_hash} | Salt: {salt}")
    print(salted_crack(real_hash, salt, "wordlist.txt"))

#%% Exercício 1
"""
O Identificador

Desafio: Crie um script que receba um hash do usuário e tente adivinhar qual algoritmo foi usado baseando-se apenas no comprimento da string.
MD5 = 32 caracteres
SHA1 = 40 caracteres
SHA256 = 64 caracteres
Dica: Use len(hash_string).
"""


def identify_hash_type(hash_string):
    length = len(hash_string)

    if length == 32:
        return "MD5 (Muito provável)"
    elif length == 40:
        return "SHA1 (Provável)"
    elif length == 64:
        return "SHA-256 (Padrão atual)"
    elif length == 128:
        return "SHA-512 (Alta segurança)"
    else:
        return "Desconhecido ou formato não-hexadecimal"


if __name__ == "__main__":
    # Teste com hash MD5 de '123'
    h = "202cb962ac59075b964b07152d234b70"
    print(f"Hash: {h}")
    print(f"Análise: {identify_hash_type(h)}")


#%% Exercício 2
"""
O Leitor de Banco de Dados

Desafio: Crie um arquivo users.csv com o formato usuario,hash_md5. 
O seu script deve ler esse arquivo e tentar quebrar as senhas de todos os usuários usando uma wordlist, 
imprimindo um relatório final: [+] Roberto: 123456 [-] Ana: Não encontrada
"""

import hashlib


def batch_crack(users_file, wordlist_file):
    # 1. Carregar wordlist na memória para não ler disco toda hora (IO é lento)
    try:
        with open(wordlist_file, "r", errors="ignore") as f:
            words = [line.strip() for line in f]
    except FileNotFoundError:
        print("[-] Wordlist não encontrada.")
        return

    # 2. Ler o banco de dados (formato: usuario,hash)
    with open(users_file, "r") as f:
        for line in f:
            if "," not in line: continue

            user, target_hash = line.strip().split(",")
            print(f"[*] Atacando usuário: {user}...")

            found = False
            for word in words:
                # Gera hash da palavra atual
                attempt = hashlib.md5(word.encode()).hexdigest()

                if attempt == target_hash:
                    print(f"\033[92m[+] QUEBRADO: {user} -> {word}\033[0m")
                    found = True
                    break  # Passa para o próximo usuário

            if not found:
                print(f"[-] Falha para {user}")


# Crie um arquivo users.csv com: admin,21232f297a57a5a743894a0e4a801fc3
# batch_crack("users.csv", "wordlist.txt")



#%% Exercício 3
"""
Brute Force Numérico (PIN Cracker)

Desafio: Esqueça letras. Crie um script otimizado para quebrar PINs de 4 a 6 dígitos 
(ex: senhas de banco ou celular).
Use itertools.product(string.digits, repeat=4).
Deve ser capaz de quebrar o hash de "9999" em menos de 1 segundo.
"""
import hashlib
import itertools
import string
import time


def crack_pin(target_hash, max_digits=6):
    print(f"[*] Iniciando ataque a PIN (4 a {max_digits} dígitos)...")
    start = time.time()

    # Loop de 4 até 6 dígitos
    for length in range(4, max_digits + 1):
        # Gera '0000', '0001'... até '999999'
        for pin_tuple in itertools.product(string.digits, repeat=length):
            pin = "".join(pin_tuple)

            # Supondo SHA256 (comum em bancos/celulares)
            attempt = hashlib.sha256(pin.encode()).hexdigest()

            if attempt == target_hash:
                total_time = time.time() - start
                print(f"\033[92m[+] PIN ENCONTRADO: {pin} ({total_time:.4f}s)\033[0m")
                return
    print("[-] PIN não encontrado.")


# Teste com SHA256 de '9999'
target = "0f5321ebf33b1fb5d64e9a9307d0f993d0473a2df46eb527d7049c664b97d81a"
crack_pin(target)


#%% Exercício 4
"""
O "Hybrid Attack" (Rule Based)

Desafio: As senhas nem sempre são apenas "senha". São "Senha123" ou "senha!". 
Modifique seu cracker de dicionário. Para cada palavra da wordlist, teste também:
A palavra com a primeira letra maiúscula (word.capitalize()).
A palavra seguida de "123".
A palavra seguida de "!". Isso aumentará drasticamente a taxa de sucesso.
"""
import hashlib


def apply_rules(word):
    """Gera variações comuns de uma senha base"""
    variations = set()  # Set evita duplicatas

    variations.add(word)  # senha
    variations.add(word.capitalize())  # Senha
    variations.add(word.upper())  # SENHA
    variations.add(word + "123")  # senha123
    variations.add(word.capitalize() + "123")  # Senha123
    variations.add(word + "!")  # senha!
    variations.add(word + "@")  # senha@

    return variations


def hybrid_attack(target_hash, wordlist_file):
    print("[*] Iniciando ataque Híbrido (Dicionário + Regras)...")

    with open(wordlist_file, "r", errors="ignore") as f:
        for raw_word in f:
            base_word = raw_word.strip()

            # Para cada palavra, testamos as variações
            for candidate in apply_rules(base_word):
                attempt = hashlib.md5(candidate.encode()).hexdigest()

                if attempt == target_hash:
                    return f"\033[92m[+] SUCESSO! Senha complexa: {candidate}\033[0m"

    return "[-] Não encontrado mesmo com regras."


# Teste: Hash de "Admin123" (md5: 0192023a7bbd73250516f069df18b500)
# Note que 'Admin123' provavelmente NÃO está na wordlist básica, mas 'admin' está.
# O script vai derivar a senha correta a partir da errada.


#%% Exercício 5
"""
O Cracker Multiprocessado (High Performance)

Desafio: O Python roda em um único núcleo do processador (devido ao GIL). 
Use a biblioteca multiprocessing para dividir a wordlist em 4 pedaços e 
usar os 4 núcleos do seu processador para quebrar a senha 4x mais rápido.

Nota: Este é difícil e exige entender como dividir listas e gerenciar processos.
"""

import hashlib
import multiprocessing
import os


# Função que cada processo vai executar
def worker(chunk_of_words, target_hash, queue):
    for word in chunk_of_words:
        if hashlib.md5(word.encode()).hexdigest() == target_hash:
            # Coloca o resultado na fila para o processo pai ler
            queue.put(word)
            return
    return


def parallel_crack(target_hash, wordlist_file):
    # 1. Preparação
    num_cores = multiprocessing.cpu_count()
    print(f"[*] Detectados {num_cores} núcleos de CPU. Iniciando Turbo...")

    # Carrega wordlist
    with open(wordlist_file, "r", errors="ignore") as f:
        words = [line.strip() for line in f]

    # Divide a lista de palavras em pedaços iguais para cada núcleo
    chunk_size = len(words) // num_cores
    chunks = [words[i:i + chunk_size] for i in range(0, len(words), chunk_size)]

    # Fila para comunicação entre processos
    queue = multiprocessing.Queue()
    processes = []

    # 2. Criação e Início dos Processos
    for chunk in chunks:
        p = multiprocessing.Process(target=worker, args=(chunk, target_hash, queue))
        processes.append(p)
        p.start()

    # 3. Monitoramento
    found_password = None

    # Espera até alguém achar ou todos terminarem
    # Verificação simplificada: se a fila tiver algo, achamos.
    while any(p.is_alive() for p in processes):
        if not queue.empty():
            found_password = queue.get()
            # Matar todos os processos pois já achamos
            for p in processes:
                p.terminate()
            break

    # Caso o último processo termine e coloque na fila no último milissegundo
    if not found_password and not queue.empty():
        found_password = queue.get()

    if found_password:
        print(f"\033[92m[+] SENHA ENCONTRADA (Multicore): {found_password}\033[0m")
    else:
        print("[-] Senha não encontrada.")


# OBRIGATÓRIO no Windows para multiprocessing funcionar
if __name__ == "__main__":
    # Hash de "senha"
    target = "e8d95a51f3af4a3b134bf6bb680a213a"
    parallel_crack(target, "wordlist.txt")








