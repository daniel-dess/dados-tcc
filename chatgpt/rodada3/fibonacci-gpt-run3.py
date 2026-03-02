# Programa para gerar os N primeiros termos da Sequência de Fibonacci

# Pedimos ao usuário a quantidade de termos que deseja
N = int(input("Digite a quantidade de termos da Sequência de Fibonacci: "))

# Os dois primeiros termos da sequência são fixos: 0 e 1
termo1 = 0
termo2 = 1

# Verificamos se o usuário quer pelo menos 1 termo
if N <= 0:
    print("Por favor, digite um número inteiro positivo.")
elif N == 1:
    # Se o usuário quer apenas 1 termo, mostramos só o primeiro
    print("Sequência de Fibonacci:")
    print(termo1)
else:
    # Caso o usuário queira dois ou mais termos
    print("Sequência de Fibonacci:")

    # Imprimimos os dois primeiros termos
    print(termo1)
    print(termo2)

    # Contador começa em 2 porque já mostramos dois termos
    contador = 2

    # Enquanto o contador for menor que N, continuamos gerando termos
    while contador < N:
        # O próximo termo é a soma dos dois anteriores
        proximo_termo = termo1 + termo2

        # Imprimimos o próximo termo
        print(proximo_termo)

        # Atualizamos os valores para o próximo passo
        termo1 = termo2
        termo2 = proximo_termo

        # Incrementamos o contador
        contador += 1
