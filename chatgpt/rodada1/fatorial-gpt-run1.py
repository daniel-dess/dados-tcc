def fatorial(n):
    """
    Esta função recebe um número inteiro não negativo
    e retorna o seu fatorial.
    """

    # Caso especial: o fatorial de 0 é 1
    if n == 0:
        return 1

    # Criamos uma variável para guardar o resultado
    # Começamos com 1 porque 1 é o elemento neutro da multiplicação
    resultado = 1

    # Usamos um laço para multiplicar os números de 1 até n
    for i in range(1, n + 1):
        resultado = resultado * i
        # A cada repetição, resultado acumula o valor do fatorial

    # Após o laço, retornamos o valor final
    return resultado

print(fatorial(5))  # Saída: 120
print(fatorial(0))  # Saída: 1
print(fatorial(3))  # Saída: 6
