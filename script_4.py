#Desenvolva um algoritmo que leia um número inteiro e exiba a sua tabuada de 1 a 10.

# Início

# Ler o Input

# Utilizando o 'for' para criar um variável e que faça uma contagem utilizando o 'range'
# iniciando do 0 e parando no 10

# Apoós a contagem ele me retorna o valor do número multiplicando com o número da contagem
# e me retornando o valor multiplicado me dando o resultado

# Fim

numero = int(input("Digite um número para saber a sua tabuada :"))

for i in range(0, 11):
    print(f"{numero} * {i} = {numero * i}")
