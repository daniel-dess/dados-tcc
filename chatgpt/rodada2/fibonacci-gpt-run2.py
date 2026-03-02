# Programa para gerar os N primeiros termos da Sequência de Fibonacci
# Autor: Introdução à Programação

# Solicita ao usuário a quantidade de termos da sequência
N = int(input("Digite a quantidade de termos da sequência de Fibonacci: "))

# Inicializa os dois primeiros termos da sequência
a = 0  # primeiro termo
b = 1  # segundo termo

# Verifica se o usuário pediu pelo menos um termo
if N <= 0:
    print("Por favor, digite um número maior que zero.")
else:
    print("Sequência de Fibonacci:")

    # Laço de repetição para gerar os N termos
    for i in range(N):
        # Imprime o termo atual
        print(a)

        # Calcula o próximo termo da sequência
        proximo = a + b

        # Atualiza os valores:
        # 'a' recebe o valor de 'b'
        # 'b' recebe o valor do próximo termo
        a = b
        b = proximo
