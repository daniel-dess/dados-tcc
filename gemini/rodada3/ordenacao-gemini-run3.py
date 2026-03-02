def bubble_sort(lista):
    # n recebe o tamanho total da lista (quantidade de elementos)
    n = len(lista)
    
    # PRIMEIRO LOOP (Externo): Controla as "passadas" pela lista.
    # Se temos N elementos, precisamos garantir que percorremos a lista
    # até que tudo esteja ordenado.
    for i in range(n):
        
        # SEGUNDO LOOP (Interno): Faz as comparações par a par.
        # O "n - 1 - i" serve para não verificarmos de novo os últimos elementos
        # que já foram ordenados nas passadas anteriores (otimização).
        for j in range(0, n - 1 - i):
            
            # Compara o elemento atual (j) com o seu vizinho da frente (j + 1)
            # Se o atual for MAIOR que o próximo, eles estão na ordem errada.
            if lista[j] > lista[j + 1]:
                
                # --- INÍCIO DA TROCA DE ELEMENTOS ---
                # 1. Guardamos o valor do atual em uma variável auxiliar
                auxiliar = lista[j]
                
                # 2. O atual recebe o valor do vizinho (o menor vem pra esquerda)
                lista[j] = lista[j + 1]
                
                # 3. O vizinho recebe o valor que estava guardado (o maior vai pra direita)
                lista[j + 1] = auxiliar
                # --- FIM DA TROCA ---
                
    return lista

# --- Testando o Algoritmo ---

# Criamos uma lista desordenada
numeros = [64, 34, 25, 12, 22, 11, 90]

print("Lista original:", numeros)

# Chamamos a função e guardamos o resultado
lista_ordenada = bubble_sort(numeros)

print("Lista ordenada:", lista_ordenada)