'''
Escreva um programa que leia o raio de uma esfera, e calcule o seu volume e área.
V = (4/3) . π . r³
A = 4 . π . r²
'''

raio = float(input('Raio: '))

V = (4/3) * 3.141542 * raio ** 3
A = 4 * 3.141542 * raio ** 2

print(f'O Volume é V: {V:.2f}\nÁrea é {round(A, 2)}')