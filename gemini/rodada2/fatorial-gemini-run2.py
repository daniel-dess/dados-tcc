def calcular_fatorial(numero):
    """
    Função que calcula o fatorial de um número inteiro não negativo.
    """
    
    # 1. Validação: O fatorial não é definido para números negativos.
    # É uma boa prática verificar se a entrada é válida.
    if numero < 0:
        return "Erro: O fatorial não existe para números negativos."
    
    # 2. Inicialização do Acumulador:
    # Criamos uma variável para guardar o resultado da multiplicação.
    # IMPORTANTE: Começamos com 1, e não com 0. 
    # Se começássemos com 0, qualquer multiplicação resultaria em 0.
    # Além disso, o fatorial de 0 é 1, então isso já cobre esse caso.
    resultado = 1
    
    # 3. O Loop (A Repetição):
    # Vamos percorrer de 1 até o número desejado.
    # A função range(start, stop) vai até o número anterior ao 'stop'.
    # Por isso usamos 'numero + 1' para incluir o próprio número no cálculo.
    for contador in range(1, numero + 1):
        
        # 4. O Cálculo (Acumulação):
        # Multiplicamos o valor atual de 'resultado' pelo número do 'contador'.
        # Exemplo na prática (para n=5):
        # 1ª volta: 1 * 1 = 1
        # 2ª volta: 1 * 2 = 2
        # 3ª volta: 2 * 3 = 6
        # 4ª volta: 6 * 4 = 24
        # 5ª volta: 24 * 5 = 120
        resultado = resultado * contador
        
        # Dica: Você também poderia escrever: resultado *= contador
    
    # 5. Retorno:
    # Devolvemos o valor final calculado para quem chamou a função.
    return resultado

# --- Área de Teste do Código ---

# Vamos pedir para o usuário digitar um número
entrada = int(input("Digite um número para calcular o fatorial: "))

# Chamamos a função e guardamos o valor na variável 'valor_final'
valor_final = calcular_fatorial(entrada)

# Exibimos o resultado
print(f"O fatorial de {entrada} é: {valor_final}")