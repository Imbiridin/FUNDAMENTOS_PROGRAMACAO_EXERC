#Desenvolva um algoritmo que leia um número inteiro e exiba a sua tabuada de 1 a 10.

# Início

# Ler o Input

# Utilizando o 'for' para criar um variável e que faça uma contagem utilizando o 'range'
# iniciando do 0 e parando no 10

# Apoós a contagem ele me retorna o valor do número multiplicando com o número da contagem
# e me retornando o valor multiplicado me dando o resultado

# Fim
#
numero = int(input("Digite um número para saber a sua tabuada :"))

for i in range(0, 11):
    print(f"{numero} * {i} = {numero * i}")

# try:
#     numero = int(input("Digite um número e 1 à 10: "))
#
#     if numero == 1:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 2:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 3:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 4:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 5:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 6:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 7:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 8:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 9:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
#
#     elif numero == 10:
#         print(numero * 1)
#         print(numero * 2)
#         print(numero * 3)
#         print(numero * 4)
#         print(numero * 5)
#         print(numero * 6)
#         print(numero * 7)
#         print(numero * 8)
#         print(numero * 9)
#         print(numero * 10)
# except:
#     print("Não entendi nada :(")