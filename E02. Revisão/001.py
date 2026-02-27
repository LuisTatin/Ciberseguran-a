#Escreva um programa que leia, o nome, idade, e cidade de nascimento e retorne para o usuário

try:
    #Entrada de dados
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    cidade = input('Cidade de Nascimento: ')

    #Saída dos dados
    print(f'Meu nome é, {nome} tenho {idade} anos e nasci em {cidade}')

except ValueError:
    print('Só aceitamos números')