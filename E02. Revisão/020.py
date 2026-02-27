#Crie um programa que tenha a função área(), que receba as dimensões de um muro retangular e mostra a área do terreno

def area(x, y):
    return x * y

def area_2():
    while True:
        try:
            n1 = int(input('X: '))
            n2 = int(input('Y: '))
            print(n1 * n2)
            break
        except ValueError:
            print('Valor incorreto')

while True:
    try:
        n1 = int(input('X: '))
        n2 = int(input('Y: '))
        print(area(n1, n2))
        break
    except ValueError:
        print('Valor incorreto')



