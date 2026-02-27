tarefas = []

while True:
    tarefa = input("Digite uma tarefa (ou 'sair' para finalizar): ")

    if tarefa.lower() == "sair":
        break

    tarefas.append(tarefa)

# Criando o arquivo e salvando as tarefas
with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
    for item in tarefas:
        arquivo.write(item + "\n")

print(f"\nArquivo salvo com {len(tarefas)} tarefas.")