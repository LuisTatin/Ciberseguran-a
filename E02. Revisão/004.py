'''
Crie um programa que leia o nome completo de uma pessoa e mostre:
O nome com todas as letras maiúsculas
O nome com todas minúsculas
Quantas letras ao todo (sem considerar os espaços)
Quantas letras tem o primeiro nome
'''

nome = input('Nome: ').strip()

#3.1
nome_sem_espaco = nome.replace(' ', '')
quantidade_letras_sem_espaco = len(nome_sem_espaco)

#3.2
quantidade_letras_total = len(nome)
quantidade_espacos = nome.count(' ')
quantidade_letras_sem_espaco_v2 = quantidade_letras_total - quantidade_espacos

#4.1
quantidade_letras_primeiro_nome = len(nome[:nome.find(' ')])

print(f'Maiúsculas: {nome.upper()}'
      f'\nMinúsculas: {nome.lower()}'
      f'\nQuantidade de letras sem espaço: {quantidade_letras_sem_espaco}'
      f'\nQuantidade de letras sem espaço: {quantidade_letras_sem_espaco_v2}'
      f'\nQuantidade de letras do 1 nome: {quantidade_letras_primeiro_nome}')
