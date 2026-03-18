# Crie um algoritmo que leia cinco números e informe qual é o maior deles.

# Início

# A variável recebe uma lista vazia

# Utilizo um 'try' para fazer um tratamento no código, caso o usuário digite errado

# Utilizo o 'while' sendo verdadeiro com o 'True'

# Enquanto for verdadeiro utilizo um 'for' e uma variável qualquer que seria o 'j' e um 'range'
# para criar uma sequência

# crio uma variável para coletar um número inteiro e um 'input' para coletar os valores

# com o nome da lista e o 'append' ele adiciona todo o valor dito na variavel 'i' e adiciona no
# na lista 'numero'

# após a sequência estabelecida pelo range ele para e imprime os valores coletados na lista

# E adciono mais uma impressão que me volta apenas o valor máximo na lista.

# Fim


numero = []

try:
    while True:
        for j in range(0,5):
            i = int(input("Digite um número: "))

            numero.append(i)
            print(numero)
        break
    print(max(numero))

except:
    print('Não compreendo')