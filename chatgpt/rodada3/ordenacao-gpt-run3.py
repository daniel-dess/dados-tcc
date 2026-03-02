# Implementação do algoritmo Bubble Sort
# Este código é didático e voltado para iniciantes

def bubble_sort(lista):
    # Pegamos o tamanho da lista
    n = len(lista)

    # Laço externo: controla quantas vezes vamos percorrer a lista
    for i in range(n):
        
        # Laço interno: compara os elementos vizinhos
        # O "- i - 1" evita comparar posições que já estão ordenadas
        for j in range(0, n - i - 1):
            
            # Compara o elemento atual com o próximo
            if lista[j] > lista[j + 1]:
                
                # Se o atual for maior que o próximo, fazemos a troca
                # Isso coloca o maior valor mais à direita
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    # Retorna a lista ordenada
    return lista


# Exemplo de uso do algoritmo
numeros = [5, 3, 8, 4, 2]

print("Lista original:", numeros)

# Chamamos a função bubble_sort
lista_ordenada = bubble_sort(numeros)

print("Lista ordenada:", lista_ordenada)
