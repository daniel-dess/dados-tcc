# Passo 1: Solicitar o número ao usuário
# A função input() recebe texto, então usamos int() para converter para inteiro
numero = int(input("Digite um número inteiro positivo para verificar: "))

# Passo 2: Tratar casos especiais (0 e 1 não são primos)
if numero <= 1:
    print(f"O número {numero} NÃO é primo.")

else:
    # Passo 3: Criar uma "bandeira" (flag)
    # Assumimos inicialmente que o número É primo (True).
    # Vamos tentar provar o contrário dentro do loop.
    eh_primo = True

    # Passo 4: Estrutura de repetição (Loop)
    # O range(2, numero) gera números de 2 até (numero - 1).
    # Exemplo: Se numero for 5, testaremos divisores: 2, 3, 4.
    for divisor in range(2, numero):
        
        # O operador % calcula o resto da divisão.
        # Se (numero % divisor == 0), significa que a divisão é exata.
        if numero % divisor == 0:
            eh_primo = False # Descobrimos que não é primo!
            break # O comando break para o loop imediatamente (não precisamos testar mais)

    # Passo 5: Exibir o resultado final baseado na nossa "bandeira"
    if eh_primo:
        print(f"O número {numero} É PRIMO!")
    else:
        print(f"O número {numero} NÃO é primo (ele é divisível por {divisor}).")