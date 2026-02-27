import os
from datetime import datetime

def log(msg):
    # Data atual
    agora = datetime.now()

    # Nome do arquivo: AAAA-MM-DD.log
    nome_arquivo = agora.strftime("%Y-%m-%d") + ".log"

    # Caminho da pasta logs
    pasta = "logs"

    # Criar pasta se não existir
    if not os.path.exists(pasta):
        os.makedirs(pasta)

    # Caminho completo do arquivo
    caminho_completo = os.path.join(pasta, nome_arquivo)

    # Formatar mensagem
    linha = f"[{agora.strftime('%Y-%m-%d %H:%M:%S')}] {msg}\n"

    # Escrever no arquivo (modo append)
    with open(caminho_completo, "a", encoding="utf-8") as arquivo:
        arquivo.write(linha)