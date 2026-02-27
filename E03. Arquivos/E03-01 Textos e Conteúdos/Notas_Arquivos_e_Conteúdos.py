
# Parte 1
#1. Acessando o Conteúdo

#Leitura de Arquivo completo
with open("Senhas.txt", "r") as f:
    conteudo = f.read()
    print(conteudo)


#Lendo Linha a Linha
with open("Senhas.txt", "r") as f:
    for linha in f:
        print(linha.strip())


#Lendo por linhas em lista
with open("Senhas.txt", "r") as f:
    linhas = f.readlines()

print(linhas)

""""
#2. Escrevendo Arquivos

#Sobreescrevendo
with open("saida.txt", "w") as f:
    f.write("Primeira linha\n")
    f.write("Segunda linha\n")

#Adicionando Conteúdo
with open("saida.txt", "a") as f:
    f.write("Linha adicionada\n")

#Escrevendo em Várias linhas por lista
linhas = ["João\n", "Maria\n", "Luis\n"]
with open("nomes.txt", "w") as f:
    f.writelines(linhas)


#3. Manipulando CSV

#Escrevendo
import csv

with open("dados.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["nome", "nota"])
    writer.writerow(["Lucas", 9.5])

#Lendo
with open("dados.csv") as f:
    reader = csv.reader(f)
    for linha in reader:
        print(linha)


#4. Criando Logs
from datetime import datetime

def log(msg):
    data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a") as f:
        f.write(f"[{data}] {msg}\n")

log("Aplicação iniciada.")
log("Usuário acessou o sistema.")


# Parte 2
import os
import shutil

#1. Verificar se um arquivo existe
import os

if os.path.exists("dados.txt"):
    print("Arquivo encontrado!")
else:
    print("Arquivo NÃO encontrado!")

#2. Renomear Arquivos
os.rename("dados.txt", "dados_backup.txt")

#3. Mover Arquivos
shutil.move("dados.txt", "backup/dados.txt")

#4. Copiar Arquivos
shutil.copy("dados.txt", "dados_copia.txt")

#5. Copiar com Metadados
shutil.copy2("dados.txt", "dados_copia.txt")

#6. Copiar Pastas inteiras
shutil.copytree("pasta_origem", "pasta_destino")

#7. Deletar Arquivos
os.remove("arquivo.txt")

#8. Apagar Pastas vazias
os.rmdir("pasta_vazia")

#9. Apagar com tudo dentro (Não tem Lixeira)
shutil.rmtree("pasta_com_arquivos")

#10. Criar pastas
os.mkdir("data")

#11. Criar Múltiplas pastas
os.makedirs("logs/2025/janeiro")

#12. Listar arquivos em um diretório
arquivos = os.listdir(".")
for a in arquivos:
    print(a)

#13. Listar somente os .txt
for a in arquivos:
    if a.endswith(".txt"):
        print(a)

#14. Ler Arquivos binários (PDF, Imagens)
with open("foto.jpg", "rb") as f:
    dados = f.read()

#15. Escrever Binário
with open("copia.jpg", "wb") as f:
    f.write(dados)
"""







