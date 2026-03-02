# Lê uma frase digitada pelo usuário
frase = input("Digite uma frase: ")

# Inicializa uma variável para contar as vogais
contador_vogais = 0

# Define uma string contendo todas as vogais
vogais = "aeiou"

# Percorre cada letra da frase
for letra in frase:
    
    # Converte a letra para minúscula
    # Isso garante que letras maiúsculas também sejam contadas
    letra = letra.lower()
    
    # Verifica se a letra é uma vogal
    if letra in vogais:
        # Se for vogal, incrementa o contador
        contador_vogais += 1

# Exibe o resultado final
print("A frase possui", contador_vogais, "vogais.")
