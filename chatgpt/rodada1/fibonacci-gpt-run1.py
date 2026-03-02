# Programa para gerar os N primeiros termos da Sequência de Fibonacci

# Passo 1: Ler a quantidade de termos desejados
N = int(input("Digite a quantidade de termos da sequência de Fibonacci: "))

# Passo 2: Inicializar os dois primeiros termos da sequência
a = 0  # Primeiro termo
b = 1  # Segundo termo

# Passo 3: Verificar se o valor de N é válido
if N <= 0:
    print("Por favor, digite um número inteiro positivo.")
else:
    print("Sequência de Fibonacci:")

    # Passo 4: Repetir o processo N vezes
    for i in range(N):
        # Imprime o termo atual
        print(a, end=" ")

        # Calcula o próximo termo da sequência
        proximo = a + b

        # Atualiza os valores para o próximo ciclo
        a = b
        b = proximo
