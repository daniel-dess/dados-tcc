def calcular_fatorial(numero):
    """
    Calcula o fatorial de um número inteiro não negativo.
    Ex: 5! = 120
    """
    
    # 1. Validação: Fatorial não existe para números negativos
    if numero < 0:
        return "Erro: O número deve ser não negativo."
    
    # 2. Inicialização do Acumulador
    # Começamos com 1 porque 1 é o elemento neutro da multiplicação.
    # Se começássemos com 0, qualquer multiplicação resultaria em 0.
    resultado = 1
    
    # Criamos uma cópia do número para não perder o valor original se precisarmos depois,
    # e para usar como nosso contador no loop.
    contador = numero
    
    # 3. O Laço de Repetição (Loop)
    # Enquanto o contador for maior que 0, continuamos multiplicando.
    while contador > 0:
        # Multiplicamos o valor atual do resultado pelo contador
        resultado = resultado * contador
        
        # Diminuímos 1 do contador para ir para o próximo número da sequência
        # Ex: se estava em 5, agora vai para 4
        contador = contador - 1
        
    # 4. Retorno
    # Quando o loop acabar (contador chegar a 0), devolvemos o resultado final.
    return resultado

# --- Área de Testes ---

# Vamos testar com o exemplo do enunciado: 5
numero_teste = 5
fatorial = calcular_fatorial(numero_teste)

print(f"O fatorial de {numero_teste} é: {fatorial}")

# Teste com 0 (caso especial, por definição 0! = 1)
print(f"O fatorial de 0 é: {calcular_fatorial(0)}")