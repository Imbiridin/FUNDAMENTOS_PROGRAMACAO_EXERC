# Elabore um algoritmo que leia 10 números e informe quantos deles são positivos.

# Início

# Crio uma variável com uma lista vazia

# Utilizo um try para tratar o código caso o usuário digite algo que não deve

# Com o 'while' sendo verdadeiro utilizo um 'for' para seguir uma sequência de 10x

# crio uma variável 'pergunta' e nela utilizo um input que recebe números inteiros

# a cada dado coletado pelo input na variável 'pergunta utilizo um 'append' para adicionar a lista 'numero'

# e ela me imprime os dados coletados

# dentro da lista 'numero', 'n' representa os números que eu quero, o 'for é para fazer um loop na lista
# e o if para verificar se durante os números que tem na lista(n) são positivos.

# por fim ele me imprime a quantidade de números positivos que tem dentro da lista com o "len".

# Fim



numero = []

try:
    while True:
        for i in range(10):
            pergunta = int(input("Digite um número: "))

            numero.append(pergunta)

        print(numero)

        break

    numero = [n for n in numero if n >= 0]

    print(f' Só existe apenas {len(numero)} números positivos')


except:
    print('Não entendi nada!')