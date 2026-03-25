#Desenvolva um algoritmo que leia números até que o usuário digite 0 e,
# ao final, calcule a média dos valores digitados (desconsiderando o zero).

# Início

# crio uma variável média, sendo ela uma lista vazia

# com o while sendo verdadeiro

# crio uma variável 'numero' e um input para coletar números inteiros

# com o 'for' crio um looping que a medida que a variável número for coletando os valores
# ela adiciona o valor na lista

# E imprimi a lista

# quando o usuário digitar 0 a variável valor vai somar com (sum) a lista e dividir pela quantidade
# de números que tem dentro da lista usando o (len)

# E imprime a média dos valores na lista

# Fim

media = []

while True:
    numero = int(input('Digite um número ou digite 0 para sair: '))

    for i in range(numero):
        media.append(numero)
        print(media)
        break
    if numero == 0:
        valores = sum(media) / len(media)
        print(valores)
        break


