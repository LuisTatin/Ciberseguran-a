#Escreva um programa que leia um número n inteiro qualquer e mostra na tela os n primeiros elementos de uma Sequência de Fibonacci

n = int(input('N: '))

i = 0
ant = 1
atual = 1
while i < n:
    if i == 0:
        print('0')
    elif i == 1:
        print('1')
    elif i == 2:
        print('1')
    else:
        p = ant + atual
        ant = atual
        atual = p
        print(p)

    i += 1







