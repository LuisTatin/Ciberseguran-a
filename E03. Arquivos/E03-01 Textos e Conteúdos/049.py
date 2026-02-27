import os

# Lista todos os arquivos da pasta atual
arquivos = os.listdir()

# Filtra apenas arquivos .txt
arquivos_txt = [arquivo for arquivo in arquivos if arquivo.endswith(".txt")]

if not arquivos_txt:
    print("Nenhum arquivo .txt encontrado.")
else:
    print("Arquivos .txt encontrados:\n")

    # Exibe numerado
    for i, arquivo in enumerate(arquivos_txt, start=1):
        print(f"{i} - {arquivo}")

    try:
        escolha = int(input("\nDigite o número do arquivo que deseja apagar: "))

        if 1 <= escolha <= len(arquivos_txt):
            arquivo_escolhido = arquivos_txt[escolha - 1]

            os.remove(arquivo_escolhido)
            print(f"Arquivo '{arquivo_escolhido}' apagado com sucesso!")
        else:
            print("Número inválido.")

    except ValueError:
        print("Digite apenas números.")