# Programa para exibir a tabuada de um número
# Autor: Introdução à Programação
# Objetivo: Ensinar laço de repetição e entrada de dados

# 1. Pedimos ao usuário que digite um número
# A função input() lê o valor digitado como texto (string),
# então usamos int() para converter para número inteiro
numero = int(input("Digite um número inteiro: "))

# 2. Exibimos um título para organizar a saída
print("\nTabuada do", numero)
print("-" * 20)

# 3. Usamos um laço 'for' para repetir de 1 até 10
# range(1, 11) gera os números: 1, 2, 3, ..., 10
for i in range(1, 11):
    
    # 4. Calculamos a multiplicação
    resultado = numero * i
    
    # 5. Exibimos o cálculo e o resultado
    # Exemplo: 5 x 3 = 15
    print(numero, "x", i, "=", resultado)
