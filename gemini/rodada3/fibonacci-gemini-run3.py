# Passo 1: Solicitar ao usuário quantos termos ele quer ver
# A função int() converte o texto digitado para um número inteiro
n = int(input("Quantos termos da sequência de Fibonacci você deseja ver? "))

# Passo 2: Inicializar os dois primeiros termos
# A sequência começa, por definição, com 0 e 1
termo_atual = 0
proximo_termo = 1

print(f"\nExibindo os {n} primeiros termos:")

# Passo 3: Criar o laço de repetição
# O 'range(n)' vai fazer o código dentro do bloco rodar 'n' vezes
for contador in range(n):
    
    # Imprime o termo atual sem pular linha (end=" ") para ficar na horizontal
    print(termo_atual, end=" - ")
    
    # Passo 4: Calcular a lógica da sequência (O "pulo do gato")
    # Calculamos o valor que virá depois (soma dos dois atuais)
    soma = termo_atual + proximo_termo
    
    # Passo 5: Atualizar as variáveis para a próxima volta do laço
    # O que era o 'proximo_termo' vira o 'termo_atual'
    termo_atual = proximo_termo
    # O resultado da soma se torna o novo 'proximo_termo'
    proximo_termo = soma

# Apenas para pular uma linha no final e encerrar bonito
print("FIM")