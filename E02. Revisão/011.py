#Escreva um programa que leia o peso de 7 pessoas, e no final, mostre qual foi o maior e o menor peso lidos

maior = None
menor = None

for i in range(7):
    n = int(input('N: '))

    if menor == None and maior == None:
        menor = n
        maior = n

    if n > maior:
        maior = n

    if n < menor:
        menor = n

print(f'O maior é {maior}'
      f'\nO menor é {menor}')