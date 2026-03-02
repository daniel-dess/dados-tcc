# PASSO 1: Entrada de dados
# A função input() escreve uma mensagem na tela e espera o usuário digitar.
frase_original = input("Digite uma frase para contarmos as vogais: ")

# PASSO 2: Tratamento de dados (Normalização)
# O computador considera 'A' diferente de 'a'.
# Para facilitar, transformamos tudo para minúsculas usando o método .lower()
frase_minuscula = frase_original.lower()

# PASSO 3: Inicialização
# Criamos uma variável para contar. Ela precisa começar com 0.
contador_vogais = 0

# Definimos quais caracteres estamos procurando
lista_vogais = "aeiou"

# PASSO 4: O Loop (Laço de Repetição)
# O comando 'for' vai pegar cada 'letra' dentro da 'frase_minuscula', uma por vez.
for letra in frase_minuscula:
    
    # Verificação: Se a letra atual está dentro da nossa lista de vogais
    if letra in lista_vogais:
        # Se for verdade, aumentamos o contador em 1
        contador_vogais = contador_vogais + 1
        # Dica: Em Python, também poderíamos escrever: contador_vogais += 1

# PASSO 5: Saída de dados
# O 'f' antes das aspas nos permite colocar variáveis dentro do texto usando { }
print(f"A frase digitada possui {contador_vogais} vogais.")