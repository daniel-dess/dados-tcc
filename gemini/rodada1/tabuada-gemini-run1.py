# Passo 1: Entrada de Dados
# Utilizamos a função input() para ler o que o usuário digita.
# Como o input lê texto (string), usamos int() para converter para número inteiro.
numero = int(input("Digite um número para ver a sua tabuada: "))

print("-" * 20)  # Apenas um efeito visual para separar a entrada da tabuada
print(f"Tabuada do {numero}:")
print("-" * 20)

# Passo 2: Estrutura de Repetição (Loop)
# O 'for' serve para repetir um bloco de código.
# A função range(1, 11) gera números de 1 até 10.
# IMPORTANTE: No Python, o último número do range não é incluído,
# por isso colocamos 11 para que ele vá até o 10.
for i in range(1, 11):

    # Passo 3: Processamento
    # A cada "volta" do loop, a variável 'i' assume um valor (1, depois 2, depois 3...)
    resultado = numero * i

    # Passo 4: Saída de Dados
    # Usamos o 'f' antes das aspas (f-string) para misturar texto com variáveis.
    # O que está entre chaves {} é substituído pelo valor da variável.
    print(f"{numero} x {i} = {resultado}")

print("-" * 20)
print("Fim do programa!")