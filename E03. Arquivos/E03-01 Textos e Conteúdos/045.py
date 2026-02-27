import csv

with open("notas.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.reader(arquivo)
    next(leitor)  # pula cabeçalho

    with open("resultado.csv", "w", newline="", encoding="utf-8") as resultado:
        escritor = csv.writer(resultado)

        escritor.writerow(["nome", "media", "situacao"])

        for linha in leitor:
            nome = linha[0]
            nota1 = float(linha[1])
            nota2 = float(linha[2])

            media = (nota1 + nota2) / 2
            situacao = "APROVADO" if media >= 7 else "REPROVADO"

            escritor.writerow([nome, f"{media:.2f}", situacao])

print("Arquivo resultado.csv criado com sucesso.")