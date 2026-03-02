# Solicita ao usuário que digite um número inteiro
# A função input() sempre retorna um texto (string),
# por isso usamos int() para converter o valor para número inteiro
numero = int(input("Digite um número inteiro: "))

# Exibe um título para deixar a saída mais clara
print(f"\nTabuada do {numero}:\n")

# O laço for é usado quando queremos repetir algo várias vezes
# Aqui, ele vai variar a variável 'i' de 1 até 10
# O range(1, 11) gera os números de 1 a 10
for i in range(1, 11):
    
    # Calcula o resultado da multiplicação
    resultado = numero * i
    
    # Exibe a conta e o resultado
    # Exemplo: 5 x 3 = 15
    print(f"{numero} x {i} = {resultado}")
