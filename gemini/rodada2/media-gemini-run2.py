# --- PASSO 1: ENTRADA DE DADOS ---
# O comando 'input' lê o que o usuário digita no teclado.
# O comando 'float' converte o texto digitado para número decimal (ex: 7.5),
# pois o Python lê tudo como texto por padrão.

print("--- Calculadora de Média ---")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# --- PASSO 2: PROCESSAMENTO (CÁLCULO) ---
# Somamos as três notas e dividimos por 3.
# ATENÇÃO: Os parênteses são obrigatórios para garantir que a soma
# seja feita ANTES da divisão.

media = (nota1 + nota2 + nota3) / 3

# --- PASSO 3: SAÍDA E ESTRUTURA CONDICIONAL (LÓGICA) ---
# Primeiro, mostramos qual foi a média calculada.
# O "f" antes das aspas permite colocar variáveis dentro do texto usando { }.
# O :.2f serve apenas para formatar o número com 2 casas decimais.

print(f"A média do aluno foi: {media:.2f}")

# Agora, o computador toma uma decisão baseada no valor da média.
# SE (if) a média for maior ou igual a 7: Aprovado.
# SENÃO (else): Reprovado.

if media >= 7:
    print("Situação: Aprovado! Parabéns.")
else:
    print("Situação: Reprovado. Estude mais um pouco.")