# ==============================================================================
# Programa: Conversor de Temperatura (Celsius -> Fahrenheit)
# Objetivo: Ensinar entrada de dados, conversão de tipos, operações e saída.
# ==============================================================================

# --- PASSO 1: ENTRADA DE DADOS ---
# A função input() lê o que o usuário digita, mas sempre devolve um texto (string).
# Como precisamos fazer contas, usamos float() para converter esse texto
# em um número decimal (número com ponto flutuante).
celsius = float(input("Digite a temperatura em graus Celsius (°C): "))

# --- PASSO 2: PROCESSAMENTO (CÁLCULO) ---
# Aqui aplicamos a lógica matemática.
# Em Python:
# '*' é usado para multiplicação
# '/' é usado para divisão
# '+' é usado para adição
# A ordem das operações matemática é respeitada automaticamente.
fahrenheit = (celsius * 9 / 5) + 32

# --- PASSO 3: SAÍDA DE DADOS ---
# Agora mostramos o resultado para o usuário.
# Usamos o 'f' antes das aspas (f-string) para poder colocar variáveis
# diretamente dentro do texto usando chaves {}.
# O :.1f indica que queremos formatar o número com apenas 1 casa decimal.
print(f"A temperatura de {celsius}°C corresponde a {fahrenheit:.1f}°F")