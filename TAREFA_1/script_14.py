# Crie um algoritmo que leia um número inteiro e informe se ele é primo.

# Início

# A variável 'numero' é criada com um input pra coletar números inteiros

# com o if verifico que se houver qualquer número igual a 1 ou menos que ele
# imprima que ele não é um número primo

# No 'else'  crio uma variável chamada 'primo' e recebendo um verdadeiro caso ele seja maior que 1

# Com o 'for' crio uma variável 'i' e com ela uma sequência iniciando do 2, e finalizando se houver
# um número potêncializado por 0.5 adicionado mais 1

# Com o 'if' verifico se o número da sequência 'i' é divisivo, é nele der 0
# ele verifica que a variável 'primo' seja falsa

# E com o 'if' se o a variável 'primo' for verdadeira, le imprime 'o número é primo'

# Caso ele não seja, 'o número não é primo'

# Fim

numero = int(input('Digite um numero para saber se ele é primo: '))

if numero <= 1:
    print(f"{numero} não é primo.")
else:
    primo = True
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            primo = False
            break

    if primo:
        print(f"{numero} é primo.")
    else:
        print(f"{numero} não é primo.")
