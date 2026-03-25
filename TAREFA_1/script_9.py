# Elabore um algoritmo que converta uma temperatura de graus Celsius para Fahrenheit.

# Início

# Crio um variável 'temperatura' e adiciono um FLOAT com input para coletar um valor

# COm a variável 'convercao', crio a fórmula de converção de Celsius para Fahrenheit com o valor coletado pelo input
#da variável 'temperatura'

# E imprimo o resultado da variável 'convercao'

# Fim

try:
    temperatura = float(input("Digite a temperatura de Celsius para converter a Fahrenheit: "))

    convercao = (temperatura * 1.8) + 32

    print(convercao)

except:
 print('Não entendi')
