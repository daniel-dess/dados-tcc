def verificar_palindromo(texto):
    """
    Função que verifica se um texto é um palíndromo.
    Retorna True se for, e False se não for.
    """
    
    # PASSO 1: Normalizar o texto
    # Convertemos tudo para minúsculas para que 'A' seja igual a 'a'
    texto_minusculo = texto.lower()
    
    # PASSO 2: Limpar o texto
    # Removemos os espaços em branco substituindo " " (espaço) por "" (vazio)
    # Isso transforma "Ame o poema" em "ameopoema"
    texto_limpo = texto_minusculo.replace(" ", "")
    
    # PASSO 3: Inverter o texto
    # No Python, usamos a técnica de fatiamento (slicing) [inicio:fim:passo]
    # O passo -1 significa "ler de trás para frente"
    texto_invertido = texto_limpo[::-1]
    
    # PASSO 4: Comparar
    # Verificamos se o texto limpo é idêntico ao seu inverso
    if texto_limpo == texto_invertido:
        return True
    else:
        return False

# --- Área de Testes ---

# Vamos testar com a frase: "Ame o poema"
entrada_usuario = "Ame o poema"
resultado = verificar_palindromo(entrada_usuario)

if resultado:
    print(f"A frase '{entrada_usuario}' É um palíndromo!")
else:
    print(f"A frase '{entrada_usuario}' NÃO é um palíndromo.")