# Função que implementa o algoritmo Bubble Sort
def bubble_sort(lista):
    # Descobrimos o tamanho da lista
    n = len(lista)

    # Loop externo: controla o número de passagens pela lista
    # A cada passagem, o maior elemento "vai para o final"
    for i in range(n - 1):
        
        # Loop interno: compara os elementos vizinhos
        # O "- i - 1" evita comparar posições que já estão ordenadas
        for j in range(n - i - 1):
            
            # Comparamos o elemento atual com o próximo
            if lista[j] > lista[j + 1]:
                # Se estiverem fora de ordem, fazemos a troca
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    # Retornamos a lista ordenada
    return lista


# -------------------------------
# Exemplo de uso do algoritmo
# -------------------------------

numeros = [5, 3, 8, 4, 2]

print("Lista original:", numeros)

lista_ordenada = bubble_sort(numeros)

print("Lista ordenada:", lista_ordenada)
