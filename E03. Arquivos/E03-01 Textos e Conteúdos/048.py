import os

arquivo_atual = input("Digite o nome do arquivo existente: ")
novo_nome = input("Digite o novo nome do arquivo: ")

if os.path.exists(arquivo_atual):
    os.rename(arquivo_atual, novo_nome)
    print("Arquivo renomeado com sucesso!")
else:
    print("Arquivo não encontrado.")