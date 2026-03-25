# Crie um algoritmo que leia um número inteiro positivo e exiba uma contagem regressiva até zero.

# Início

# O input é lido

# Logo em seguida imprime o que você digitou até zero

# Através do 'for' ele recebe um variável em que a partir do numero que foi coletado pelo input
# e ele é subtraído até o zero utilizando o 'range' com ínicio no número, fim no 0 e subtraindo menos 1.

# e ele me imprimi em sequência o resultado do número coletado pelo input.

# Fim


numero = int(input("Digite um número: "))

print(f"O numero que você digitou é: {numero}")

for pamonha in range(numero,-1,-1):
    print(f"{pamonha}")