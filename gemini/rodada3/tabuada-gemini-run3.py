# --- PASSO 1: ENTRADA DE DADOS ---
# A função input() lê o que o usuário digita como texto (string).
# A função int() converte esse texto para um número inteiro, para podermos fazer contas.
numero = int(input("Digite um número para ver sua tabuada: "))

print("-" * 20)  # Apenas uma linha visual para separar a entrada do resultado
print(f"Tabuada do {numero}:")
print("-" * 20)

# --- PASSO 2: PROCESSAMENTO (LAÇO DE REPETIÇÃO) ---
# O comando 'for' cria um loop (uma repetição).
# A função range(1, 11) gera números de 1 até 10.
# ATENÇÃO: No Python, o último número do range NUNCA é incluído.
# Por isso usamos (1, 11) para ir de 1 até 10.

for multiplicador in range(1, 11):
    
    # Calculamos o resultado da multiplicação atual
    resultado = numero * multiplicador
    
    # --- PASSO 3: SAÍDA DE DADOS ---
    # Usamos o 'f-string' (o f antes das aspas) para misturar texto com variáveis.
    # O que está entre chaves {} é substituído pelo valor da variável.
    print(f"{numero} x {multiplicador} = {resultado}")

print("-" * 20)
print("Fim do programa!")