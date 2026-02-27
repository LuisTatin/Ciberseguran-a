# Solicita os nomes dos arquivos
arquivo_entrada = input("Digite o nome do arquivo de entrada: ")
arquivo_saida = input("Digite o nome do arquivo de saída: ")

try:
    with open(arquivo_entrada, "r", encoding="utf-8") as entrada:
        linhas = entrada.readlines()

    with open(arquivo_saida, "w", encoding="utf-8") as saida:
        for linha in linhas:
            # Remove espaços extras nas extremidades
            linha_limpa = linha.strip()

            # Ignora linhas vazias
            if linha_limpa != "":
                # Converte para maiúsculo
                linha_maiuscula = linha_limpa.upper()

                # Escreve no novo arquivo
                saida.write(linha_maiuscula + "\n")

    print("Arquivo processado com sucesso!")

except FileNotFoundError:
    print("Arquivo de entrada não encontrado.")