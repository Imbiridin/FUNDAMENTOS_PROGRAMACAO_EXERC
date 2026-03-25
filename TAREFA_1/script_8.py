# Crie um algoritmo que leia um número e informe se ele é positivo, negativo ou zero.
#

#Início

# variável 'numero' recebe input para coletar um número inteiro.

# Com a variável recebendo o valor coletado, ela segue o seguinte caminho

# Se ela for 0

#    Sim                ou              Não

#  imprime('Zero')                 verifica se é um número positivo ou negativo

# Se o número for POSITIVO

# Sim                               ou                      Não

# Ele imprime ('Positivo')                           Imprime ('Negativo')

# Fim

numero = int(input("Digite um número: "))

if numero == 0:
    print("Zero")
elif numero > 0:
    print("Postivo")
else:
    print("Negativo")

