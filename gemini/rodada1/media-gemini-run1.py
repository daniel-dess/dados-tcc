# PASSO 1: ENTRADA DE DADOS
# Usamos 'input' para pedir o valor ao usuário.
# Usamos 'float' para converter o texto digitado em um número decimal (ex: 7.5).

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# PASSO 2: PROCESSAMENTO
# Calculamos a média somando as notas e dividindo por 3.
# ATENÇÃO: Os parênteses () são obrigatórios para garantir que a soma aconteça antes da divisão.

media = (nota1 + nota2 + nota3) / 3

# Vamos mostrar a média calculada para o aluno saber quanto tirou
# O :.2f serve para formatar o número com apenas 2 casas decimais
print(f"Sua média foi: {media:.2f}")

# PASSO 3: TOMADA DE DECISÃO E SAÍDA
# Aqui usamos a estrutura condicional 'if' (se) e 'else' (senão).

if media >= 7.0:
    # Este bloco só é executado se a média for maior ou igual a 7
    print("Situação: Aprovado! Parabéns.")
else:
    # Este bloco só é executado se a condição acima for FALSA (média menor que 7)
    print("Situação: Reprovado.")