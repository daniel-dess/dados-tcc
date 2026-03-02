# Programa para converter temperatura de Celsius para Fahrenheit
# Fórmula: F = (C * 9/5) + 32

# Passo 1: Pedir ao usuário para digitar a temperatura em Celsius
# A função input() lê um valor digitado pelo usuário
# Usamos float() para permitir números decimais, como 25.5
celsius = float(input("Digite a temperatura em graus Celsius: "))

# Passo 2: Aplicar a fórmula de conversão
# Multiplicamos a temperatura por 9/5 e depois somamos 32
fahrenheit = (celsius * 9 / 5) + 32

# Passo 3: Mostrar o resultado na tela
# Usamos print() para exibir a temperatura convertida
print("A temperatura em Fahrenheit é:", fahrenheit)
