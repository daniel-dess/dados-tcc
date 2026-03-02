def bubble_sort_didatico(lista):
    # n é o tamanho da nossa lista (quantos números temos)
    n = len(lista)
    
    # PRIMEIRO LAÇO (Externo):
    # Este laço garante que passaremos pela lista várias vezes.
    # A cada passagem completa, o maior número "flutua" para o final.
    for i in range(n):
        
        # SEGUNDO LAÇO (Interno):
        # Este laço percorre a lista comparando os vizinhos.
        # Vai de 0 até o penúltimo elemento não ordenado.
        # O "-i" serve para não precisarmos verificar os últimos elementos
        # que já foram ordenados nas passagens anteriores.
        for j in range(0, n - i - 1):
            
            # Comparação: O vizinho da esquerda é maior que o da direita?
            if lista[j] > lista[j + 1]:
                
                # --- INÍCIO DA TROCA (SWAP) ---
                # Precisamos trocar os elementos de lugar.
                
                # 1. Guardamos o valor da esquerda numa variável temporária (copo vazio)
                temp = lista[j]
                
                # 2. Colocamos o valor da direita na posição da esquerda
                lista[j] = lista[j + 1]
                
                # 3. Colocamos o valor guardado (temp) na posição da direita
                lista[j + 1] = temp
                
                # --- FIM DA TROCA ---
                
    return lista

# --- Testando nosso código ---

# Criamos uma lista desordenada
numeros = [64, 34, 25, 12, 22, 11, 90]

print(f"Lista original: {numeros}")

# Chamamos a função e guardamos o resultado
lista_ordenada = bubble_sort_didatico(numeros)

print(f"Lista ordenada: {lista_ordenada}")