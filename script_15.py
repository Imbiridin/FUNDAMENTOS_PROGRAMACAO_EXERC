#Desenvolva um algoritmo que leia um número inteiro N e exiba
# os N primeiros termos da sequência de Fibonacci.

# Início

# Crio uma variável chamada 'fibonacci' e nela utilizo um input para receber número inteiros

#Crio mais 2 variáveis 'num_1' e 'num_2', uma recebendo o valor 0 e a outra recebendo valor 1

# Com o 'for' crio uma variável que faça uma sequência iniciando pela variável 'fibonacci'

# nela adiciono as variáveis 'num_1' e 'num_2' recebendo 'num_2', e 'num_1' + 'num_2'

# E imprimo a variável 'num_1' que é de onde eu início a contagem

# Fim


fibonacci = int(input('Digite um número: '))

num_1 = 0
num_2 = 1

for i in range(fibonacci):
    num_1, num_2 = num_2, num_1 + num_2
    print(num_1, end = " ")