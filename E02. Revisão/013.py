#Faça um programa que leia um número e retorne o fatorial !

n = int(input('N: '))

fat = 1

while n > 0:
    print(n)
    fat = fat * n
    n -= 1

print(f'O resultado é {fat}')