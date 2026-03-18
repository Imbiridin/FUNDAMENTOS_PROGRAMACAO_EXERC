# Desenvolva um algoritmo que leia vários números inteiros até que o usuário digite 0.
# Ao final, mostre a soma dos valores digitados.

# Início

# Crio uma variável chamada 'soma' com o valor 0, para receber uma inrementação.

# com o 'while', eu crio um looping

# crio uma variável 'numero' com um input para coletar os valores digitados pelo usuário.

# com 'if', certifico que se o número for 0 o looping é encerrado com o 'break'

# crio um incrementação com a variável soma e os valores coletados pelo input

# e imprimo o valor que foi sendo incrementado pelos valores coletados pelo input

# e quando o usuário digitar 0, também irá imprimir o valor final incrementado pela variável soma.

# Fim

soma = 0

while True:
    numero = int(input("Digite um número sem ser zero: "))
    if numero == 0:
        break

    soma += numero
    print(soma)
print(soma)