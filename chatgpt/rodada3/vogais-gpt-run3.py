# Pedimos ao usuário que digite uma frase
frase = input("Digite uma frase: ")

# Criamos uma variável para contar as vogais
contador_vogais = 0

# Definimos quais letras são consideradas vogais
vogais = "aeiou"

# Transformamos a frase em letras minúsculas
# Isso facilita a comparação, pois evita problemas com letras maiúsculas
frase = frase.lower()

# Percorremos cada caractere (letra) da frase
for letra in frase:
    
    # Verificamos se a letra atual está dentro da string 'vogais'
    if letra in vogais:
        # Se for uma vogal, aumentamos o contador em 1
        contador_vogais += 1

# Após o loop, mostramos o total de vogais encontradas
print("A frase possui", contador_vogais, "vogais.")
