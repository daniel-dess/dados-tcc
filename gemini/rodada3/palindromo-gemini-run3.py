def verificar_palindromo(texto):
    """
    Função que verifica se um texto é um palíndromo.
    Retorna True se for, e False se não for.
    """
    
    # PASSO 1: Padronizar o texto (Caixa Baixa)
    # O método .lower() transforma tudo em minúsculas.
    # Ex: "Arara" vira "arara"
    texto_minusculo = texto.lower()
    
    # PASSO 2: Limpar o texto (Remover Espaços)
    # O método .replace("antigo", "novo") substitui caracteres.
    # Aqui, trocamos espaço " " por vazio "" (removemos o espaço).
    # Ex: "a grama" vira "agrama"
    texto_limpo = texto_minusculo.replace(" ", "")
    
    # PASSO 3: Inverter o texto
    # No Python, usamos o fatiamento (slicing) para isso.
    # A sintaxe [::-1] significa: leia do início ao fim, dando passos de -1 (voltando).
    texto_invertido = texto_limpo[::-1]
    
    # PASSO 4: Comparar e Retornar o resultado
    # Se forem iguais, retorna True. Se diferentes, retorna False.
    if texto_limpo == texto_invertido:
        return True
    else:
        return False

# --- ÁREA DE TESTES ---
# Vamos testar nossa função com alguns exemplos clássicos

entrada_usuario = "A base do teto desaba" # Frase palíndroma famosa

if verificar_palindromo(entrada_usuario):
    print(f"A frase '{entrada_usuario}' É um palíndromo!")
else:
    print(f"A frase '{entrada_usuario}' NÃO é um palíndromo.")