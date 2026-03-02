def verificar_palindromo(frase):
    """
    Função que verifica se uma string é um palíndromo.
    Retorna True se for, e False se não for.
    """
    
    # PASSO 1: Tratamento dos dados (Limpeza)
    # Primeiro, vamos tirar os espaços em branco da frase original.
    # O método .replace("antigo", "novo") troca espaços por "nada" (vazio).
    frase_sem_espacos = frase.replace(" ", "")
    
    # Agora, transformamos tudo para letras minúsculas.
    # Isso garante que 'Ovo' seja igual a 'ovo'.
    frase_formatada = frase_sem_espacos.lower()
    
    # PASSO 2: Inversão da string
    # No Python, usamos o fatiamento (slicing) para inverter.
    # A sintaxe [::-1] significa: pegar do início ao fim, andando -1 (de trás pra frente).
    frase_invertida = frase_formatada[::-1]
    
    # PASSO 3: Comparação e Resposta
    # Agora comparamos a frase limpa com a sua versão invertida.
    if frase_formatada == frase_invertida:
        return True  # É um palíndromo
    else:
        return False # Não é um palíndromo

# --- Testando o nosso código ---

entrada_usuario = "Anotaram a data da maratona"

if verificar_palindromo(entrada_usuario):
    print(f"A frase '{entrada_usuario}' É um palíndromo!")
else:
    print(f"A frase '{entrada_usuario}' NÃO é um palíndromo.")