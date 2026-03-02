# Programa para exibir a tabuada de um número de 1 a 10

# 1. Pedimos ao usuário que digite um número
# A função input() lê o valor como texto (string),
# por isso usamos int() para convertê-lo em número inteiro
numero = int(input("Digite um número inteiro: "))

# 2. Mostramos uma mensagem inicial
print(f"\nTabuada do {numero}:\n")

# 3. Usamos um laço de repetição para variar de 1 até 10
# range(1, 11) começa em 1 e vai até 10
for i in range(1, 11):
    
    # 4. Calculamos a multiplicação
    resultado = numero * i
    
    # 5. Exibimos o resultado no formato de tabuada
    print(f"{numero} x {i} = {resultado}")
