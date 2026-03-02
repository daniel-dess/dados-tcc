# Programa para converter temperatura de Celsius para Fahrenheit

# Passo 1: pedir ao usuário que digite a temperatura em Celsius
# A função input() sempre retorna um texto (string),
# por isso usamos float() para converter para número real
celsius = float(input("Digite a temperatura em graus Celsius: "))

# Passo 2: aplicar a fórmula de conversão
# Fórmula: F = (C * 9/5) + 32
fahrenheit = (celsius * 9 / 5) + 32

# Passo 3: mostrar o resultado na tela
# Usamos print() para exibir a temperatura convertida
print("A temperatura em Fahrenheit é:", fahrenheit)
