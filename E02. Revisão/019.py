'''
Crie um programa que pede ao usuário para digitar dois números e, em seguida, divide o primeiro número pelo segundo número. No entanto, o programa deve ser capaz de lidar com a possibilidade de o usuário digitar um valor inválido, como uma string ou o número zero.

ZeroDivisionError ; ValueError
'''


while True:
    try:
        n1 = int(input('Número: '))
        n2 = int(input('Número: '))
        print(n1 / n2)
        break
    except ValueError:
        print('Só aceitamos números')
    except ZeroDivisionError:
        print('Não dividimos por 0')
