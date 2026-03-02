# Lê uma frase digitada pelo usuário
frase = input("Digite uma frase: ")

# Converte a frase para letras minúsculas
# Isso facilita a comparação, evitando problemas com letras maiúsculas
frase = frase.lower()

# Variável que vai contar quantas vogais existem na frase
contador_vogais = 0

# String contendo todas as vogais que queremos contar
vogais = "aeiou"

# Percorre cada letra da frase
for letra in frase:
    # Verifica se a letra atual é uma vogal
    if letra in vogais:
        # Se for vogal, aumenta o contador em 1
        contador_vogais += 1

# Mostra o resultado final
print("A frase possui", contador_vogais, "vogais.")
