# ==============================================================================
# Programa: Conversor de Celsius para Fahrenheit
# Objetivo: Ensinar entrada de dados, operações aritméticas e saída formatada.
# ==============================================================================

# PASSO 1: ENTRADA DE DADOS (INPUT)
# A função input() captura o que o usuário digita como texto (string).
# A função float() converte esse texto para um número decimal (ex: 25.5),
# pois temperaturas nem sempre são números inteiros.
celsius = float(input("Digite a temperatura em graus Celsius: "))

# PASSO 2: PROCESSAMENTO (CÁLCULO)
# Aqui realizamos a conversão matemática.
# O Python segue a ordem padrão das operações matemáticas.
# O símbolo '*' é usado para multiplicação e '/' para divisão.
fahrenheit = (celsius * 9 / 5) + 32

# PASSO 3: SAÍDA DE DADOS (OUTPUT)
# A função print() escreve o resultado na tela.
# O 'f' antes das aspas permite colocar variáveis dentro do texto usando { chaves }.
# O :.1f diz ao Python para mostrar apenas 1 casa decimal.
print(f"A temperatura convertida é: {fahrenheit:.1f}°F")