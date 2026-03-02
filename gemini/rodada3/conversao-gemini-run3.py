# --- PROGRAMA DE CONVERSÃO: CELSIUS PARA FAHRENHEIT ---

# PASSO 1: ENTRADA DE DADOS (Input)
# O computador precisa saber qual valor você quer converter.
# Usamos a função input() para capturar o que o usuário digita.
# Usamos a função float() para garantir que o computador entenda que é um número decimal (ex: 25.5), e não um texto.
celsius = float(input("Digite a temperatura em graus Celsius (°C): "))

# PASSO 2: PROCESSAMENTO (Cálculo)
# Aqui é onde a "mágica" acontece. Traduzimos a fórmula matemática para a linguagem Python.
# O símbolo '*' é usado para multiplicação e '/' para divisão.
fahrenheit = (celsius * 9 / 5) + 32

# PASSO 3: SAÍDA DE DADOS (Output)
# Agora precisamos mostrar o resultado para o usuário.
# O 'f' antes das aspas permite inserir variáveis diretamente no texto usando chaves { }.
print(f"A temperatura em Fahrenheit é: {fahrenheit} °F")