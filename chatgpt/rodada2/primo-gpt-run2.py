# Programa para verificar se um número é primo

# Solicita ao usuário que digite um número inteiro positivo
numero = int(input("Digite um número inteiro positivo: "))

# Um número primo deve ser maior que 1
if numero <= 1:
    print("O número NÃO é primo.")
else:
    # Criamos uma variável para controlar se o número é primo
    eh_primo = True

    # Verificamos se o número é divisível por algum valor entre 2 e numero - 1
    for i in range(2, numero):
        # Se o resto da divisão for zero, o número não é primo
        if numero % i == 0:
            eh_primo = False
            break  # Interrompe o laço, pois já sabemos que não é primo

    # Após o laço, verificamos o valor da variável eh_primo
    if eh_primo:
        print("O número é PRIMO.")
    else:
        print("O número NÃO é primo.")
