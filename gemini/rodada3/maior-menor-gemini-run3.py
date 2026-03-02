# 1. Criação da lista de dados (10 números inteiros)
# Você pode alterar estes valores para testar
lista_numeros = [45, 12, 88, 3, -5, 20, 101, 7, 33, 0]

# 2. Inicialização das variáveis de referência
# DICA DE OURO: Nunca inicie o 'maior' com zero se você não sabe se haverá
# números negativos na lista. A prática mais segura é assumir que o 
# PRIMEIRO número da lista é o maior e o menor temporariamente.
maior_valor = lista_numeros[0]
menor_valor = lista_numeros[0]

# 3. O Laço de Repetição (Loop)
# Vamos percorrer cada número dentro da nossa lista, um por um.
# A variável 'numero_atual' vai assumir o valor de cada item da lista a cada volta.
for numero_atual in lista_numeros:
    
    # 4. Verificação do Maior
    # Se o número que estou olhando agora for maior que o meu recorde atual...
    if numero_atual > maior_valor:
        maior_valor = numero_atual  # ...então atualizo meu recorde de maior.
        
    # 5. Verificação do Menor
    # Se o número que estou olhando agora for menor que o meu recorde atual...
    if numero_atual < menor_valor:
        menor_valor = numero_atual  # ...então atualizo meu recorde de menor.

# 6. Exibição dos resultados
print("Análise concluída!")
print(f"A lista completa é: {lista_numeros}")
print("-------------------------------------------------")
print(f"O MAIOR valor encontrado foi: {maior_valor}")
print(f"O MENOR valor encontrado foi: {menor_valor}")