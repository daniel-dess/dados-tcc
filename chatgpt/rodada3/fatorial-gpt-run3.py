def fatorial(n):
    """
    Esta função recebe um número inteiro não negativo n
    e retorna o seu fatorial.
    """

    # O fatorial de 0 é 1 por definição matemática
    if n == 0:
        return 1

    # Criamos uma variável para armazenar o resultado
    resultado = 1

    # Usamos um laço for para multiplicar os números de 1 até n
    for i in range(1, n + 1):
        resultado = resultado * i
        # A cada passo, resultado guarda a multiplicação acumulada

    # Ao final do laço, retornamos o valor do fatorial
    return resultado

print(fatorial(5))  # Saída: 120
print(fatorial(0))  # Saída: 1
print(fatorial(3))  # Saída: 6
