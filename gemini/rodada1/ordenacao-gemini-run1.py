def bubble_sort(lista):
    """
    Função que ordena uma lista usando o algoritmo Bubble Sort.
    Recebe: uma lista de números desordenados.
    Retorna: a lista ordenada.
    """
    
    # 1. Descobrimos o tamanho da lista para saber quantas vezes repetir
    tamanho = len(lista)
    
    # 2. Loop EXTERNO: Controla as passadas pela lista.
    # Se a lista tem 5 números, precisamos garantir que passamos por ela o suficiente.
    for i in range(tamanho):
        
        # Variável de controle (opcional) para ver se houve troca nesta rodada
        trocou = False
        
        # 3. Loop INTERNO: Compara os vizinhos um a um.
        # O "-i" serve para otimizar: a cada passada, os últimos 'i' elementos 
        # já estão ordenados no final, então não precisamos verificá-los novamente.
        for j in range(0, tamanho - i - 1):
            
            # 4. A COMPARAÇÃO:
            # Se o elemento atual for MAIOR que o próximo elemento...
            if lista[j] > lista[j+1]:
                
                # ...então realizamos a TROCA (Swap)
                
                # Passo A: Guardamos o valor atual numa variável temporária
                auxiliar = lista[j]
                
                # Passo B: O vizinho da frente vem para a posição atual
                lista[j] = lista[j+1]
                
                # Passo C: Recuperamos o valor antigo da variável temporária
                lista[j+1] = auxiliar
                
                # Marcamos que houve uma troca
                trocou = True
                
        # Dica didática: Se rodamos a lista inteira e não houve nenhuma troca,
        # significa que ela já está ordenada! Podemos parar antes.
        if not trocou:
            break
            
    return lista

# --- Testando o nosso código ---

# Criamos uma lista desordenada
numeros = [64, 34, 25, 12, 22, 11, 90]

print(f"Lista original: {numeros}")

# Chamamos a função
lista_ordenada = bubble_sort(numeros)

print(f"Lista ordenada: {lista_ordenada}")