#Escreva um programa que tenha uma função, maior(), que receba 5 parâmetros e retorne qual é o maior deles

def maior(a, b, c, d, e):
    if a > b and a > c and a > d and a > e:
        return a
    elif b > c and b > d and b > e:
        return b
    elif c > d and c > e:
        return c
    elif d > e:
        return d
    else:
        return e


print(maior(4,6,4,3,1))