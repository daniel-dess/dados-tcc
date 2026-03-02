# Vamos criar uma função que calcula o fatorial de um número inteiro não negativo.
# Lembrete: o fatorial de um número n (representado por n!) é:
# n! = n × (n-1) × (n-2) × ... × 1
# Por definição, 0! = 1

def fatorial(n):
    """
    Esta função recebe um número inteiro não negativo (n)
    e retorna o valor do seu fatorial.
    """

    # Primeiro, verificamos se o número é válido
    # O fatorial só é definido para números inteiros não negativos
    if n < 0:
        # Se o número for negativo, informamos o erro
        return "Erro: o número deve ser inteiro e não negativo."

    # Caso especial: o fatorial de 0 é 1
    if n == 0:
        return 1

    # Criamos uma variável para armazenar o resultado do fatorial
    # Começamos com 1 porque o fatorial envolve multiplicações
    resultado = 1

    # Usamos um laço de repetição para multiplicar os números
    # O range(1, n + 1) gera os números de 1 até n
    for i in range(1, n + 1):
        # A cada passo, multiplicamos o valor atual de resultado por i
        resultado = resultado * i

        # (Opcional para estudo) Você pode imprimir o valor intermediário
        # print(f"Passo {i}: resultado = {resultado}")

    # Ao final do laço, 'resultado' contém o fatorial de n
    return resultado


# Exemplo de uso da função:
numero = 5
print(f"O fatorial de {numero} é {fatorial(numero)}")
