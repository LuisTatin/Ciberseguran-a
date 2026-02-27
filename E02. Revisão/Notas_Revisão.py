#Operações Matemáticas e print com texto

print('Bem vindo ao senai')
print("Bem vindo ao senai")
print(1 + 2)
print(4 - 6)
print(10 * 5)
print(67 / 4)
print(80 // 4)
print(4 % 2)
print(2 ** 2)

#Variáveis
nome = 'Luis Tatin'
idade = 45
print(f'Seu nome é {nome}, \ncom {idade} anos')

#Entrada de dados
nome = input('Digite seu nome: ')
print(nome)


idade_1 = int(input('Digite a sua idade: '))
idade_2 = int(input('Digite a sua idade: '))

Soma = idade_1 + idade_2

print(f'A soma de idades é {Soma}')


#Strings
senai = 'Luis Eulálio'
print(senai[0])
print(senai[3:7])
print(senai[-4:])
print(senai[3:])
print(senai[:8])

#Análise
print(len(senai)) # Quantas letras tem
print(senai.count('l')) # Qual a frequencia de determinado carc
print(senai.find('l'))
print(senai.rfind('l'))

#Transformação
print(senai.upper())
print(senai.lower())
print(senai.replace('l', 'p'))

nome = input('Nome: ').strip()
print(nome)

#IF


#1
altura = float(input('Altura: '))

if altura > 1.2:
    print('Pode andar no brinquedo!')
else:
    print('Não pode andar no brinquedo!')

#2
altura = float(input('Altura: '))
peso = float(input('Digite o seu peso: '))

if altura > 1.2 and peso < 200:
    print('Pode andar no brinquedo!')
else:
    print('Não pode andar')

import random

pc = random.randint(1, 10)
print(pc)


#for
import time

#1
for i in range(1, 11):
    print('*')

#2
for i in range(1, 11):
    print(i)

#3
for i in range(10, 0, -1):
    print(i)

#4
soma = 0
for i in range(10):
    n = int(input('N: '))
    soma = soma + n

print(f'a soma é {soma}')


#while
#1
i = 0

while i < 5:
    print('OI')
    i += 1

#2
resposta = 's'

while resposta != 'N':
    print('OI')
    resposta = input('Digite a sua resposta [S/N]: ').strip().upper()[0]

#while True

while True:
    n = input('Deseja continuar[S/N]: ').strip().upper()[0]

    if n == 'N':
        break


while True:
    n = input('1.Irashaimase'
              '\n2.Bem vindo'
              '\n3.Olá'
              '\n4.Oi'
              '\n5.Sair: ').strip().upper()[0]

    if n == '1':
       print('irashaimase')
    elif n == '2':
        print('Bem vindo')
    elif n == '5':
        break



try:
    x = 10 / 0
except ZeroDivisionError:
    print('Erro por dividir por 0')



while True:
    try:
        n = int(input('n: '))
    except ValueError:
        print('Digite apenas números')


#Funções

def quebralinha():
    print('-%-' * 20)

def mensagem(x):
    quebralinha()
    print(x)
    quebralinha()

def area(x,y):
    A = x * y
    return A

#quebralinha()
#mensagem('Bem vindo ao Senai')
#mensagem('Bem vindo ao Curso de Python')

#area_do_terreno = area(x = 5, y = 7)
#print(area_do_terreno)

# Tuplas

carro = ('Ferrari', 'Vermelha', 2025)

#Fatiamento

print(carro)
print(carro[0])
print(carro[0:2])
print(carro[-1])

# Iteração
for i in carro:
    print(i)

for i in range(0, len(carro)):
    print(carro[i])

for pos, carac in enumerate(carro):
    print(f'{pos} - {carac}')

idades = (8, 9, 50, 21, 32, 66, 77, 100, 2)

print(max(idades))
print(min(idades))
print(sum(idades))
print(len(idades))
print(sum(idades) / len(idades))
print(sorted(idades))
print(sorted(idades, reverse = True))

#Listas

carro = ['Ferrari', 'Vermelha', '2023']

print(carro)
carro[1] = 'Amarelo'
print(carro)
carro.append('Gasolina')
print(carro)
carro.insert(1, '979CV')
print(carro)
carro.pop(-1)
print(carro)
carro.remove('979CV')
print(carro)

#Operações
a = [1,2,3]
b = [3,2,1]

print(a + b)
print(a * 2)

#Cópia de Listas
a = [1, 2, 3]
b = a[:]

b.append(1)

print(f'{a}\n{b}')


#Listas Aninhadas

Alunos = []
dados = []

for i in range(3):
    dados.append(input('Nome: '))
    dados.append(int(input('Idade: ')))
    Alunos.append(dados[:])
    dados.clear()
    print(Alunos)

lista = [['João', 56], ['Maria', 74], ['Thiago', 5]]

print(lista[0][0])

for i in lista:
    print(i[1])




#Colunas

nomes = []
idades = []
sexos = []
Alunos = []

for i in range(3):
    nomes.append(input('Nome: '))
    idades.append(int(input('Idade:')))
    sexos.append(input('Sexo[M/F]: ').strip().upper()[0])

Alunos.append(nomes)
Alunos.append(idades)
Alunos.append(sexos)
print(nomes)
print(idades)
print(sexos)

print(f'A lista final é {Alunos}')





Alunos = [[], [], []]

for i in range(3):
    Alunos[0].append(input('Nome: '))
    Alunos[1].append(int(input('Idade:')))
    Alunos[2].append(input('Sexo[M/F]: ').strip().upper()[0])
    print(Alunos)

#print(f'A lista final é {Alunos}')
print(f'O Aluno mais velho é '
      f'\n{Alunos[0][Alunos[1].index(max(Alunos[1]))]}')
'''
#Dicionários
df = {'Nome': 'Luis Tatin', 'Idade': 56}
print(df['Nome'])
df['Sexo'] = 'M'
#del df['Idade']
print(df)
print(df.values())
print(df.keys())
print(df.items())

df = [{'Marca': 'A', 'Modelo': 'X', 'Ano': 2000},
      {'Marca': 'B', 'Modelo': 'Y', 'Ano': 2001},
      {'Marca': 'C', 'Modelo': 'Z', 'Ano': 2002}]
#print(df[1]['Marca'])
carro = {}
df = []
for i in range(3):
      carro['Marca'] = input('Marca: ')
      carro['Modelo'] = input('Modelo: ')
      carro['Ano'] = int(input('Ano: '))
      df.append(carro.copy())
print(df)



#2

df = { 'Marca' : ['A', 'B', 'C'],
       'Modelo': ['X', 'Y', 'Z'],
       'Ano'   : [2000, 2001, 2002]}

#print(df['Modelo'][1])

Marca = []
Modelo = []
Ano = []
df = {}
for i in range(3):
       Marca.append(input('Marca: '))
       Modelo.append(input('Modelo: '))
       Ano.append(int(input('Ano: ')))

df['Marca'] = Marca[:]
df['Modelo'] = Modelo[:]
df['Ano'] = Ano[:]
print(df)
'''