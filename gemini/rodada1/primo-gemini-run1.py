# Passo 1: Entrada de dados
# O 'int' converte o texto digitado para um Número Inteiro
numero = int(input("Digite um número inteiro positivo para verificar se é primo: "))

# Variável para contar quantas vezes a divisão foi exata
total_divisores = 0

# Passo 2: O Laço de Repetição (Loop)
# Vamos percorrer de 1 até o próprio número.
# Nota: no range(inicio, fim), o Python para um número antes do fim.
# Por isso usamos 'numero + 1' para garantir que ele teste o próprio número.
for contador in range(1, numero + 1):
    
    # Passo 3: O Teste de Divisão
    # O operador % (módulo) calcula o RESTO da divisão.
    # Se o resto for 0, significa que é divisível.
    if numero % contador == 0:
        total_divisores += 1 # Aumentamos a contagem de divisores

# Passo 4: Verificação Final
# Para ser primo, deve ter EXATAMENTE 2 divisores (1 e ele mesmo)
if total_divisores == 2:
    print(f"O número {numero} É PRIMO!")
else:
    print(f"O número {numero} NÃO É PRIMO (ele tem {total_divisores} divisores).")