# Programa para calcular a média de um aluno e mostrar sua situação final

# Passo 1: Ler as três notas do aluno
# Usamos float para permitir notas com casas decimais, como 7.5 ou 8.3
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Passo 2: Calcular a média aritmética
# Somamos as três notas e dividimos por 3
media = (nota1 + nota2 + nota3) / 3

# Passo 3: Mostrar a média calculada
print(f"Média do aluno: {media:.2f}")

# Passo 4: Verificar a situação do aluno usando uma estrutura condicional
# Se a média for maior ou igual a 7, o aluno está aprovado
if media >= 7:
    print("Aprovado")
else:
    # Caso contrário, o aluno está reprovado
    print("Reprovado")
