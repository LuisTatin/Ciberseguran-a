#Usando tuplas, leia um número de 0 a 15, e retorne esse número escrito por extenso
numeros_extenso = (
    "Zero", "Um", "Dois", "Três", "Quatro", "Cinco", "Seis", "Sete",
    "Oito", "Nove", "Dez", "Onze", "Doze", "Treze", "Quatorze", "Quinze"
)

while True:
    try:
        n = int(input('N: '))
        while n > 10 or n < 0:
            n = int(input('N: '))
        print(numeros_extenso[n])
        break
    except:
        print('Só recebemos números')
