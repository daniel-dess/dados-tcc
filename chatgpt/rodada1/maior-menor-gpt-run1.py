# Lista com 10 números inteiros
numeros = [15, 3, 22, 7, 9, 1, 18, 30, 4, 12]

# Inicializamos o menor e o maior valor
# Começamos assumindo que o primeiro elemento é o menor e o maior
menor = numeros[0]
maior = numeros[0]

# Percorremos a lista a partir do segundo elemento
for numero in numeros:
    
    # Verifica se o número atual é menor que o menor encontrado até agora
    if numero < menor:
        menor = numero  # Atualiza o menor valor
    
    # Verifica se o número atual é maior que o maior encontrado até agora
    if numero > maior:
        maior = numero  # Atualiza o maior valor

# Exibe os resultados
print("Menor valor da lista:", menor)
print("Maior valor da lista:", maior)
