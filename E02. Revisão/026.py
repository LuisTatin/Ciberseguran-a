#Escreva um programa que crie uma lista vazia e permita que o usuário insira números nessa lista até que ele digite um número negativo. Em seguida, exiba a lista na tela.


lista = []

while True:
    try:
        n = int(input('N [Negativo parar parar]: '))
        if n < 0:
            print(lista)
            break
        lista.append(n)

    except ValueError:
        print('Só aceitamos números')