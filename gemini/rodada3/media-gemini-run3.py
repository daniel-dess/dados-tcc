# ---------------------------------------------------------
# ETAPA 1: ENTRADA DE DADOS
# O comando 'input' lê o que o usuário digita no teclado.
# O comando 'float' converte o texto digitado em um número decimal (ex: 7.5).
# ---------------------------------------------------------

print("--- Calculadora de Média Escolar ---")

# Criamos variáveis (caixinhas na memória) para guardar cada nota
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# ---------------------------------------------------------
# ETAPA 2: PROCESSAMENTO
# Calculamos a média aritmética.
# ---------------------------------------------------------

# ATENÇÃO: Os parênteses são obrigatórios aqui!
# Eles garantem que a soma seja feita ANTES da divisão por 3.
media = (nota1 + nota2 + nota3) / 3

# Vamos mostrar a média calculada apenas para conferência (opcional)
# O ':.1f' serve para formatar o número com apenas uma casa decimal.
print(f"A média do aluno foi: {media:.1f}")

# ---------------------------------------------------------
# ETAPA 3: SAÍDA E LÓGICA DE DECISÃO (CONDICIONAL)
# Agora o computador precisa decidir se aprova ou reprova.
# Usamos a estrutura if (se) e else (senão).
# ---------------------------------------------------------

if media >= 7:
    # Este bloco só é executado se a condição acima for VERDADEIRA
    # Note o recuo (indentação) no início da linha, é obrigatório no Python!
    print("Situação: Aprovado")
else:
    # Este bloco é executado se a condição for FALSA (média menor que 7)
    print("Situação: Reprovado")