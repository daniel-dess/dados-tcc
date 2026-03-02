# 1. Criação da lista com 10 números inteiros (pode alterar os valores para testar)
lista_numeros = [45, 12, 89, 3, 22, 10, 7, 99, 1, 56]

# 2. Inicialização das variáveis de controle
# TRUQUE IMPORTANTE: Assumimos que o primeiro número da lista é,
# temporariamente, tanto o maior quanto o menor.
# Isso evita erros caso a lista tenha apenas números negativos.
maior_valor = lista_numeros[0]
menor_valor = lista_numeros[0]

# 3. Percorrendo a lista (Iteração)
# O laço 'for' vai passar por CADA número dentro da lista, um por um.
for numero_atual in lista_numeros:
    
    # Exibindo o processo para fins didáticos (opcional)
    # print(f"Comparando {numero_atual} com o atual maior ({maior_valor}) e menor ({menor_valor})")

    # 4. Verificação do Maior
    # Se o número que estamos olhando agora for MAIOR que o nosso "campeão" atual:
    if numero_atual > maior_valor:
        maior_valor = numero_atual  # Atualizamos o campeão (o número atual assume o posto)

    # 5. Verificação do Menor
    # Se o número que estamos olhando agora for MENOR que o nosso "recordista" atual:
    if numero_atual < menor_valor:
        menor_valor = numero_atual  # Atualizamos o recordista

# 6. Exibição dos resultados finais
print("-" * 30)
print(f"Lista completa: {lista_numeros}")
print(f"O MAIOR valor encontrado foi: {maior_valor}")
print(f"O MENOR valor encontrado foi: {menor_valor}")
print("-" * 30)