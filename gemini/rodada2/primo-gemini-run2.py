# --- Entrada de Dados ---
# Solicitamos que o usuário digite um número inteiro
# A função int() garante que o computador entenda que é um número, não um texto
numero = int(input("Digite um número inteiro positivo para verificar se é primo: "))

# --- Lógica de Verificação ---

# PASSO 1: Tratamento de casos especiais
# Por definição matemática, números menores ou iguais a 1 não são primos.
if numero <= 1:
    print(f"O número {numero} NÃO é primo.")

else:
    # PASSO 2: Assumimos inicialmente que o número É primo (estratégia da "presunção de inocência")
    # Usamos uma variável "booleana" (True/False) para controlar o estado do número.
    eh_primo = True

    # PASSO 3: O laço de repetição (Loop)
    # Vamos testar todos os números (i) começando do 2 até o número anterior ao que foi digitado.
    # Exemplo: Se digitou 5, vamos testar dividir por 2, 3 e 4.
    # A função range(2, numero) cria essa sequência.
    for i in range(2, numero):
        
        # O operador % (módulo) calcula o RESTO da divisão.
        # Se o resto for 0, significa que a divisão é exata.
        if numero % i == 0:
            # Se a divisão for exata, encontramos um divisor "intruso"!
            # Logo, não é primo.
            eh_primo = False
            
            # O comando 'break' serve para PARAR o loop imediatamente.
            # Não precisamos continuar testando se já descobrimos que não é primo.
            break 

    # --- Saída de Dados ---
    
    # PASSO 4: Verificar a "bandeira" (flag) final
    if eh_primo == True:
        print(f"O número {numero} É PRIMO.")
    else:
        print(f"O número {numero} NÃO é primo (ele é divisível por {i}).")