'''
Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar. No final mostre:

Qual é o total gasto na compra
Quantos produtos custam mais de R$1000,00
Qual é o produto mais barato
'''

total = 0
quantidade_maior_1000 = 0
preco_mais_barato = None
nome_produto_mais_barato = ''

while True:
    produto = input('Produto [sair para parar]: ')
    if produto == 'sair':
        break
    preco = float(input('Preço: '))

    total += preco

    if preco > 1000:
        quantidade_maior_1000 += 1

    if preco_mais_barato == None:
        preco_mais_barato = preco
        nome_produto_mais_barato = produto






    if preco < preco_mais_barato:
        preco_mais_barato = preco
        nome_produto_mais_barato = produto

print(f'A soma é {total}'
      f'\nA quantidade de produtos acima de 1000 é {quantidade_maior_1000}'
      f'\nO produto mais barato é {nome_produto_mais_barato}')















