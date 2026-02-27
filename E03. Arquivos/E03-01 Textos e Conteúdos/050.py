arquivo_nome = input("Digite o nome do arquivo (.txt): ")

try:
    # Ler conteúdo
    with open(arquivo_nome, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()

    palavra_antiga = input("Digite a palavra que deseja substituir: ")
    nova_palavra = input("Digite a nova palavra: ")

    # Substituir
    conteudo_modificado = conteudo.replace(palavra_antiga, nova_palavra)

    # Sobrescrever o arquivo
    with open(arquivo_nome, "w", encoding="utf-8") as arquivo:
        arquivo.write(conteudo_modificado)

    print("Arquivo modificado com sucesso!")

except FileNotFoundError:
    print("Arquivo não encontrado.")