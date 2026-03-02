def eh_palindromo(texto):
    """
    Esta função verifica se uma palavra ou frase é um palíndromo.
    Ela ignora espaços e letras maiúsculas.
    """

    # 1. Transformar todo o texto em letras minúsculas
    texto = texto.lower()

    # 2. Remover os espaços do texto
    # O método replace troca " " (espaço) por "" (nada)
    texto = texto.replace(" ", "")

    # 3. Inverter o texto
    # texto[::-1] cria uma cópia do texto de trás para frente
    texto_invertido = texto[::-1]

    # 4. Comparar o texto original com o texto invertido
    if texto == texto_invertido:
        return True  # É um palíndromo
    else:
        return False  # Não é um palíndromo
