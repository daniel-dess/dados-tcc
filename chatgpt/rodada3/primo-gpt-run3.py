# Solicita ao usuário que digite um número inteiro positivo
numero = int(input("Digite um número inteiro positivo: "))

# Verifica se o número é menor ou igual a 1
# Números menores ou iguais a 1 não são primos
if numero <= 1:
    print("O número NÃO é primo.")
else:
    # Criamos uma variável para assumir que o número é primo
    # Ela só mudará se encontrarmos um divisor
    eh_primo = True

    # Testamos todos os números de 2 até (numero - 1)
    for i in range(2, numero):
        # Se o número for divisível por i, então não é primo
        if numero % i == 0:
            eh_primo = False
            break  # Interrompe o laço, pois já sabemos que não é primo

    # Após o laço, verificamos o valor da variável eh_primo
    if eh_primo:
        print("O número é PRIMO.")
    else:
        print("O número NÃO é primo.")
