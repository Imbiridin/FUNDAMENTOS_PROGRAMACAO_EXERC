#Leia três notas de um aluno, calcule a média e informe se ele está aprovado (média ≥ 7),
# em recuperação (média entre 5 e 6,9)
# ou reprovado (média < 5).

# Início

# Programa ler os 3 prompts

# E recebendo os valores dos prompts

# A variável "média" coleta os 3 valores e divide por 3

# Com o valor da variável média ele entra no IF

# Tem uma média igual ou maior que 7?

# SIM                                   ou                              NÃO

# print("Aprovado")                                                  A média está entre 5 e 6,9 ?

#                                                                  SIM                ou              NÃO

#                                                            print("Recuperação")                  print("Reprovado")



nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))
nota_3 = float(input("Digite a terceira nota: "))

media = (nota_1 + nota_2 + nota_3) / 3

print(f"A média do aluno é {media:.2f}")

if media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")

