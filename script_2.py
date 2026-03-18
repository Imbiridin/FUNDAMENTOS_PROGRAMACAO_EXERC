#Fluxograma

#Início

# Ler os 2 inputs

# if numero_1 > numero_2:

# Sim                                                ou                                          Não

#Exibir                                                                                       Exibir


#print(f"O número {numero_1} é maior que número {numero_2}!")                       print(f"O número {numero_2} é maior que número {numero_1}!")

#Caso os dois números sejam iguais

#Exibir

#print("Os número são iguais!")


#Fim






numero_1 = int(input("Digite o primeiro número: "))
numero_2 = int(input("Digite o segundo número: "))

if numero_1 > numero_2:
    print(f"O número {numero_1} é maior que número {numero_2}!")
elif numero_1 < numero_2:
    print(f"O número {numero_2} é maior que número {numero_1}!")
else:
    print("Os número são iguais!")
