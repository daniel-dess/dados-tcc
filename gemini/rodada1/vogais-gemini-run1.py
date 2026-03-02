# 1. ENTRADA DE DADOS
# Pedimos para o usuário digitar a frase e guardamos na variável 'frase'
frase_usuario = input("Digite uma frase para contarmos as vogais: ")

# 2. PREPARAÇÃO (NORMALIZAÇÃO)
# Para facilitar, convertemos toda a frase para letras minúsculas.
# Assim, 'A' e 'a' serão tratados da mesma forma.
frase_minuscula = frase_usuario.lower()

# Definimos quais letras estamos procurando
vogais = "aeiou"

# Criamos uma variável para guardar a contagem. Ela começa zerada.
total_vogais = 0

# 3. PROCESSAMENTO (O LAÇO DE REPETIÇÃO)
# O comando 'for' vai passar por CADA letra da frase, uma por uma.
for letra in frase_minuscula:
    
    # Verificamos se a letra atual está dentro da nossa lista de 'vogais'
    if letra in vogais:
        # Se for verdade, aumentamos o contador em 1
        total_vogais = total_vogais + 1
        # Dica: poderíamos usar também 'total_vogais += 1'

# 4. SAÍDA DE DADOS
# Mostramos o resultado final para o usuário
print("-------------------------------")
print(f"A frase original: {frase_usuario}")
print(f"Total de vogais encontradas: {total_vogais}")