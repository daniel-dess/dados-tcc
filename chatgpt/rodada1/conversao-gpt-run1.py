# Programa para converter temperatura de Celsius para Fahrenheit

# 1. Pedimos ao usuário que digite a temperatura em graus Celsius.
# A função input() sempre retorna um texto (string),
# por isso usamos float() para converter para um número decimal.
celsius = float(input("Digite a temperatura em graus Celsius: "))

# 2. Aplicamos a fórmula de conversão:
# Fahrenheit = (Celsius * 9/5) + 32
fahrenheit = (celsius * 9/5) + 32

# 3. Exibimos o resultado na tela.
# Usamos print() para mostrar a temperatura convertida.
print("A temperatura em Fahrenheit é:", fahrenheit)
