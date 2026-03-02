# Programa para verificar se um número é primo

# Solicita ao usuário que digite um número inteiro positivo
numero = int(input("Digite um número inteiro positivo: "))

# Um número primo precisa ser maior que 1
if numero <= 1:
    print("O número NÃO é primo.")
else:
    # Assumimos inicialmente que o número é primo
    eh_primo = True

    # Verificamos se existe algum divisor entre 2 e a raiz quadrada do número
    # int(numero ** 0.5) calcula a raiz quadrada do número
    for i in range(2, int(numero ** 0.5) + 1):
        # Se o número for divisível por i, então não é primo
        if numero % i == 0:
            eh_primo = False
            break  # Interrompe o laço, pois já sabemos que não é primo

    # Exibe o resultado final
    if eh_primo:
        print("O número É primo.")
    else:
        print("O número NÃO é primo.")
