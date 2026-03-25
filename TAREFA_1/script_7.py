# Desenvolva um algoritmo que leia um número inteiro positivo e calcule o seu fatorial.

# Início

# Crio a variável 'numero' e nele vai receber um input vai coletar o valor de um número inteiro

# A variável 'fatorial' vai receber o valor de 1, porque vai ser o valor final do fatorial.

# Com o "IF" ele vai criar um filtro para receber apenas valores positivos, sendo maiores que zero

#Sim                                    ou                                                                            Não

# Com o 'for' vou criar uma variável para 'i' para criar uma sequência.                                           Imprimi que não foi entendido
# Iniciando da variável 'numero'(início),
#
# 'fatorial'(fim), e o (-1) para pular a sequência de forma inversa.

# Crio uma incrementação na variável 'fatorial', porém vai receber uma incrementação sendo multiplicada.

# E ele me imprime o fatorial do número coletado pelo input.

# FIM


numero  = int(input('Digite um número para saber seu valor fatorial: '))
fatorial = 1

if numero > 0:
    for i in range(numero,fatorial,-1):
        fatorial *= i
        print(f'O fatorial do {numero} é:{i} = {fatorial}')
else:
    print("Não entendido")


