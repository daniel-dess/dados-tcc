# Programa para calcular a média de um aluno
# e mostrar se ele foi aprovado ou reprovado

# Entrada de dados:
# Pedimos ao usuário que digite três notas
# Usamos float para permitir notas com casas decimais
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Processamento:
# Calculamos a média aritmética somando as três notas
# e dividindo o resultado por 3
media = (nota1 + nota2 + nota3) / 3

# Saída de dados:
# Mostramos a média do aluno
print(f"Média do aluno: {media:.2f}")

# Estrutura de decisão:
# Verificamos se a média é maior ou igual a 7
if media >= 7:
    print("Aprovado")
else:
    print("Reprovado")
