#Escreva um programa que crie uma lista com varios números lidos pelo usuário, em seguida, exiba apenas os números ímpares da lista.

lista = []

while True:
    try:
        n = int(input('N [999 para sair]:'))
        if n == 999:
            break
        lista.append(n)
    except ValueError:
        print('Só aceitamos números')

for i in lista:
    if i % 2 != 0:
        print(i)







