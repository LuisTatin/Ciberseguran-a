# Solicita o nome do arquivo
nome_arquivo = input("Digite o nome do arquivo (.txt): ")

try:
    with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
        linhas = arquivo.readlines()

        total_linhas = len(linhas)

        total_palavras = 0
        contagem_palavras = {}

        for linha in linhas:
            palavras = linha.strip().split()
            total_palavras += len(palavras)

            for palavra in palavras:
                palavra = palavra.lower()

                if palavra in contagem_palavras:
                    contagem_palavras[palavra] += 1
                else:
                    contagem_palavras[palavra] = 1

        # Descobrir palavra mais comum
        palavra_mais_comum = max(contagem_palavras, key=contagem_palavras.get)
        frequencia = contagem_palavras[palavra_mais_comum]

        # Exibir resultados formatados
        print("\n===== RESULTADO DA ANÁLISE =====")
        print(f"Total de linhas: {total_linhas}")
        print(f"Total de palavras: {total_palavras}")
        print(f"Palavra mais comum: '{palavra_mais_comum}' ({frequencia} vezes)")
        print("================================")

except FileNotFoundError:
    print("Arquivo não encontrado.")