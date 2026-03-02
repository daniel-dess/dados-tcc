# 1. ENTRADA DE DADOS
# A função input() lê o que o usuário digita.
# A função int() converte esse texto para um número inteiro.
numero = int(input("Digite um número inteiro para ver sua tabuada: "))

print("-" * 20)  # Apenas uma linha decorativa para separar visualmente
print(f"Tabuada do {numero}:")
print("-" * 20)

# 2. PROCESSAMENTO (O Laço de Repetição)
# Usamos o 'for' para contar de 1 até 10.
# O comando range(1, 11) gera números de 1 até 10 (o 11 não é incluído).
for contador in range(1, 11):
    
    # Calculamos o resultado da multiplicação atual
    resultado = numero * contador
    
    # 3. SAÍDA DE DADOS
    # Usamos o 'f' antes das aspas (f-string) para misturar texto com variáveis.
    # O que está dentro de {} é substituído pelo valor da variável.
    print(f"{numero} x {contador} = {resultado}")

print("-" * 20)
print("Fim do programa!")