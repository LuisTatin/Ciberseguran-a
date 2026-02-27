'''
Crie um programa que leia uma frase e mostre:
Quantas vezes aparece a letra “a”
Em que posição ela aparece a primeira vez
Em que posição ela aparece na última vez
'''

frase = input('Frase: ').strip().lower()

frase = frase.replace('á', 'a')
frase = frase.replace('à', 'a')
frase = frase.replace('â', 'a')
frase = frase.replace('ã', 'a')

print(f'Quantos As: {frase.count('a')}'
      f'\nPrimeiro A: {frase.find('a') + 1}'
      f'\nÚltimo A: {frase.rfind('a') + 1}')