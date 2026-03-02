# --- PROGRAMA: CONTADOR DE VOGAIS ---

# 1. ENTRADA DE DADOS
# Pedimos para o usuário digitar a frase e guardamos na variável 'frase_original'
frase_original = input("Digite uma frase para contar as vogais: ")

# 2. PREPARAÇÃO DOS DADOS
# Convertemos toda a frase para minúsculas.
# Por que? Para que o programa entenda que 'A' e 'a' são a mesma coisa.
# Sem isso, teríamos que testar "a", "A", "e", "E", etc.
frase_tratada = frase_original.lower()

# Inicializamos o contador. Ele começa com zero pois ainda não contamos nada.
quantidade_vogais = 0

# Definimos quais caracteres são considerados vogais
# (Nota: Para simplificar, não incluímos vogais com acentos aqui, como 'ã' ou 'é')
lista_de_vogais = "aeiou"

# 3. PROCESSAMENTO (O Loop)
# O comando 'for' vai pegar cada letra da frase, uma por uma.
print("\n--- Analisando ---") # Apenas para visualização

for letra_atual in frase_tratada:
    
    # Verificamos: A letra que estamos olhando agora ESTÁ DENTRO da nossa lista de vogais?
    if letra_atual in lista_de_vogais:
        # Se for verdade (True), aumentamos o nosso contador em 1
        quantidade_vogais = quantidade_vogais + 1
        
        # (Opcional) Mostra qual vogal encontrou, para o aluno visualizar o processo
        print(f"Encontrei uma vogal: '{letra_atual}'")

# 4. SAÍDA DE DADOS
# Mostramos o resultado final
print("------------------")
print(f"A frase '{frase_original}' possui {quantidade_vogais} vogais.")