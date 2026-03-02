def eh_palindromo(texto):
    """
    Esta função verifica se uma palavra ou frase é um palíndromo.
    Ela desconsidera espaços e letras maiúsculas.
    """

    # 1. Colocamos todo o texto em letras minúsculas
    texto = texto.lower()

    # 2. Removemos os espaços do texto
    # replace(" ", "") substitui espaços por nada
    texto = texto.replace(" ", "")

    # 3. Invertimos o texto
    # texto[::-1] cria uma versão do texto de trás para frente
    texto_invertido = texto[::-1]

    # 4. Comparamos o texto original com o texto invertido
    if texto == texto_invertido:
        return True   # É palíndromo
    else:
        return False  # Não é palíndromo

frase = "A base do teto desaba"

if eh_palindromo(frase):
    print("É um palíndromo!")
else:
    print("Não é um palíndromo.")
