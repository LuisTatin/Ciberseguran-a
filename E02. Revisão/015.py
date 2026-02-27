'''
Crie uma calculadora que após ler 3 valores, mostre e opere de acordo com as opções:

1.	Somar
2.	Multiplicar
3.	Maior
4.	Novos números
5.	Sair do programa
'''

n1 = int(input('N1: '))
n2 = int(input('N2: '))
n3 = int(input('N3: '))

while True:
    n = int(input('1. Somar'
                  '\n2. Multiplicar'
                  '\n3. Maior'
                  '\n4. Novos números'
                  '\n5. Sair ---> '))

    if n == 1:
        print(f'A soma é {n1 + n2 + n3}')
    elif n == 2:
        print(f'A multiplicação é {n1 * n2 * n3}')
    elif n == 3:
        if n1 > n2 and n1 > n3:
            print(f'O {n1} é o maior')
        elif n2 > n3:
            print(f'O {n2} é o maior')
        else:
            print(f'O {n3} é o maior')




    elif n == 4:
        n1 = int(input('N1: '))
        n2 = int(input('N2: '))
        n3 = int(input('N3: '))
    elif n == 5:
        break
    else:
        print('Opção Incorreta')
