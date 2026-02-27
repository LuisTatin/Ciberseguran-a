#Crie um programa para jogar JOKEMPO, usando a função random.randint

import random
import time

pc = random.randint(1, 3)
j = int(input('1. Pedra'
              '\n2. Papel'
              '\n3. Tesoura ----: '))

print('JO')
time.sleep(1)
print('KEM')
time.sleep(1)
print('PO')
time.sleep(1)

if pc == j:
    print('Empate')
elif (pc == 1 and j == 2) or (pc == 2 and j == 3) or (pc == 3 and j == 1):
    print('Vitória!')
else:
    print('Derrota!')