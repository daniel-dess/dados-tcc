# Lista com 10 números inteiros
numeros = [15, 3, 42, 8, 27, 5, 19, 33, 1, 24]

# Inicialmente, vamos assumir que o primeiro número da lista
# é tanto o maior quanto o menor valor
maior = numeros[0]
menor = numeros[0]

# Vamos percorrer a lista a partir do segundo elemento
# (pois o primeiro já foi usado para inicializar maior e menor)
for numero in numeros[1:]:
    
    # Se o número atual for maior que o valor guardado em 'maior',
    # atualizamos o maior valor
    if numero > maior:
        maior = numero
    
    # Se o número atual for menor que o valor guardado em 'menor',
    # atualizamos o menor valor
    if numero < menor:
        menor = numero

# Exibimos os resultados na tela
print("Lista de números:", numeros)
print("Maior valor da lista:", maior)
print("Menor valor da lista:", menor)
