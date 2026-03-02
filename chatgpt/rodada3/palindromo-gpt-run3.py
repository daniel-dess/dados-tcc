def eh_palindromo(texto):
    """
    Esta função verifica se uma palavra ou frase é um palíndromo.
    Ela desconsidera espaços e letras maiúsculas.
    """

    # 1. Transformamos todo o texto em letras minúsculas
    texto = texto.lower()

    # 2. Removemos os espaços do texto
    # O método replace troca uma coisa por outra
    # Aqui, estamos trocando " " (espaço) por "" (nada)
    texto = texto.replace(" ", "")

    # 3. Invertendo o texto
    # Em Python, [::-1] significa "do fim para o começo"
    texto_invertido = texto[::-1]

    # 4. Comparando o texto original com o texto invertido
    if texto == texto_invertido:
        return True
    else:
        return False


# ================================
# Exemplos de uso da função
# ================================

print(eh_palindromo("arara"))              # True
print(eh_palindromo("Ame a ema"))           # True
print(eh_palindromo("Python"))              # False
print(eh_palindromo("Socorram me subi no onibus em Marrocos"))  # True
