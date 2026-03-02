# =================================================================
# PROBLEMA: Gerar os N primeiros termos da sequência de Fibonacci
# LÓGICA: Atualizar as variáveis 'anterior' e 'proximo' em cada passo
# =================================================================

def fibonacci_didatico():
    print("--- Gerador de Fibonacci ---")
    
    # 1. ENTRADA DE DADOS
    # Solicitamos ao usuário quantos números ele quer ver
    n_termos = int(input("Quantos termos você deseja exibir? "))

    # 2. DEFINIÇÃO DAS VARIÁVEIS INICIAIS
    # A sequência começa sempre com 0 e 1 (por definição neste exercício)
    termo1 = 0
    termo2 = 1
    
    # Variável para contar quantos números já imprimimos
    contador = 0

    # 3. VERIFICAÇÃO DE SEGURANÇA (Validação)
    if n_termos <= 0:
        print("Por favor, digite um número maior que zero.")
    elif n_termos == 1:
        print(f"Sequência: {termo1}")
    else:
        print("Sequência de Fibonacci:")
        
        # 4. LAÇO DE REPETIÇÃO (LOOP)
        # Enquanto não tivermos mostrado a quantidade desejada (n_termos), continue.
        while contador < n_termos:
            
            # Passo A: Mostra o termo atual (termo1 é sempre o número "da vez")
            print(termo1)
            
            # Passo B: Calcula qual será o próximo número da fila
            proximo_numero = termo1 + termo2
            
            # Passo C: O "Pulo do Gato" (Atualização das variáveis para a próxima volta)
            # O termo1 avança para onde estava o termo2
            termo1 = termo2
            # O termo2 avança para o valor que acabamos de calcular (a soma)
            termo2 = proximo_numero
            
            # Passo D: Conta que já imprimimos mais um número
            contador += 1

# Executa a função
fibonacci_didatico()