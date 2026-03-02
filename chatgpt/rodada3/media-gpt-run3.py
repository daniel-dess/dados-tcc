# Programa para calcular a média de um aluno
# e mostrar se ele está aprovado ou reprovado

# 1. Leitura das três notas
# Usamos float porque as notas podem ter casas decimais
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# 2. Cálculo da média aritmética
# Somamos as três notas e dividimos por 3
media = (nota1 + nota2 + nota3) / 3

# 3. Mostramos a média calculada
print("Média do aluno:", media)

# 4. Verificação da situação do aluno
# Se a média for maior ou igual a 7, o aluno está aprovado
if media >= 7:
    print("Aprovado")
else:
    # Caso contrário, o aluno está reprovado
    print("Reprovado")
