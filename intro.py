# Algoritimo para determinar
# Se é adulto

print("INÍCIO DO PROGRAMA")
idade = int(input("Digite sua idade: "))

if idade >= 18:                                                 #Condicional
    print(f"Você tem {idade} - Você é adulto ")                 #Fução para exibir no console
else:                                                           #Condicional "SE NÃO"
    print(f"Você tem {idade} - Você é de menor")                # Função para exibir no console
    print(f"Está no estatuto da criança / adolecente")

print("FIM DO PROGRAMA")