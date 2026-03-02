# Função que implementa o Bubble Sort
def bubble_sort(lista):
    # Descobrimos o tamanho da lista
    n = len(lista)
    
    # Laço externo: controla o número de passadas pela lista
    for i in range(n):
        
        # Laço interno: compara elementos vizinhos
        # A cada passada, o maior elemento "vai para o final"
        for j in range(0, n - i - 1):
            
            # Compara o elemento atual com o próximo
            if lista[j] > lista[j + 1]:
                
                # Se estiverem fora de ordem, fazemos a troca
                # Em Python, a troca é simples e direta
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    
    # Retorna a lista ordenada
    return lista


# Exemplo de uso do algoritmo
numeros = [5, 3, 8, 4, 2]

print("Lista original:", numeros)

# Chamando a função de ordenação
numeros_ordenados = bubble_sort(numeros)

print("Lista ordenada:", numeros_ordenados)
