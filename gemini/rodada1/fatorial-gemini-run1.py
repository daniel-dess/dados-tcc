def calcular_fatorial(numero):
    """
    Função que recebe um número inteiro e retorna o seu fatorial.
    """
    
    # PASSO 1: Verificação de Segurança (Boas Práticas)
    # Fatorial não é definido para números negativos.
    if numero < 0:
        return None # Ou poderia retornar uma mensagem de erro
    
    # PASSO 2: O Acumulador
    # Criamos uma variável para guardar o resultado da multiplicação.
    # Inicializamos com 1 porque 1 é o "elemento neutro" da multiplicação.
    # (Se multiplicarmos qualquer coisa por 1, o valor não muda).
    resultado_fatorial = 1
    
    # PASSO 3: O Loop (A Lógica Principal)
    # Vamos contar de 1 até o número desejado.
    # A função range(1, numero + 1) cria uma sequência que vai de 1 até o numero.
    # O "+ 1" é necessário porque o Python exclui o último número do range.
    for contador in range(1, numero + 1):
        
        # Aqui a mágica acontece: pegamos o valor que já temos
        # e multiplicamos pelo número atual do contador.
        resultado_fatorial = resultado_fatorial * contador
        
        # Exemplo visual do que acontece aqui dentro se o numero for 5:
        # Volta 1: 1 * 1 = 1
        # Volta 2: 1 * 2 = 2
        # Volta 3: 2 * 3 = 6
        # Volta 4: 6 * 4 = 24
        # Volta 5: 24 * 5 = 120
        
    # PASSO 4: Retorno
    # Depois que o loop termina, devolvemos o resultado final.
    return resultado_fatorial

# --- Testando o nosso código ---

numero_escolhido = 5
resultado = calcular_fatorial(numero_escolhido)

print(f"O fatorial de {numero_escolhido} é: {resultado}")