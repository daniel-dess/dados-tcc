# 1. Criação da lista com 10 números inteiros (misturando positivos e negativos)
numeros = [15, 8, -5, 42, 0, 10, -20, 33, 7, 12]

# --- INÍCIO DA LÓGICA ---

# 2. Inicialização das variáveis de referência.
# DICA DE OURO: Nunca comece com 'maior = 0' ou 'menor = 0'.
# Se a lista tiver apenas números negativos (ex: -5, -10), o 0 seria um resultado falso.
# A forma segura é assumir que o PRIMEIRO número da lista (índice 0) é o recordista atual.
maior_valor = numeros[0]
menor_valor = numeros[0]

# 3. O Loop (Laço de Repetição)
# Vamos percorrer cada número dentro da lista 'numeros'.
# A variável 'numero_atual' vai assumir o valor de cada item da lista, um por vez.
for numero_atual in numeros:
    
    # 4. Verificação do Maior
    # Se o número que estamos olhando agora for MAIOR que o nosso recorde atual...
    if numero_atual > maior_valor:
        maior_valor = numero_atual  # ...atualizamos o recorde!

    # 5. Verificação do Menor
    # Se o número que estamos olhando agora for MENOR que o nosso recorde atual...
    if numero_atual < menor_valor:
        menor_valor = numero_atual  # ...atualizamos o recorde!

# --- FIM DA LÓGICA ---

# 6. Exibição dos resultados
print("Análise da lista completa.")
print(f"A lista original é: {numeros}")
print("------------------------------------------------")
print(f"O MAIOR valor encontrado foi: {maior_valor}")
print(f"O MENOR valor encontrado foi: {menor_valor}")