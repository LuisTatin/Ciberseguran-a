#Crie um programa para jogar par ou ímpar com o usuário, e só pare quando perder.
# Ao final deve mostrar a quantidade de vitórias

import random
from colorama import init, Fore, Back, Style

vitorias = 0

while True:
    print('----------------------------------------------')
    pc = random.randint(1, 10)
    j = int(input('Digite um número entre 1 e 10: '))

    escolha = input(f'par ou ímpar[P/I]: ').strip().upper()[0]

    if ((j + pc) % 2 == 0 and escolha == 'P') or ((j + pc) % 2 != 0 and escolha == 'I'):
        print(f'{Back.GREEN}Ganhou')
        vitorias += 1
    else:
        print(f'Perdeu \nCom {vitorias} vitórias')
        break




