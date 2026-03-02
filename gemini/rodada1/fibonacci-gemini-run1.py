# =================================================================
# AULA: Gerando a Sequência de Fibonacci
# =================================================================

# PASSO 1: Entrada de dados
# Perguntamos ao usuário quantos números (termos) ele quer ver.
# A função int() garante que o computador entenda que é um número inteiro.
n_termos = int(input("Quantos termos você deseja exibir? "))

# PASSO 2: Definindo as condições iniciais
# A sequência sempre começa com 0 e 1, conforme a regra.
t1 = 0
t2 = 1

# PASSO 3: Controle do Loop
# Precisamos de um contador para saber quando parar.
contador = 0

print(f"Gerando os primeiros {n_termos} termos da sequência:")

# PASSO 4: O Loop (Repetição)
# "Enquanto o contador for menor que o número de termos que pedimos..."
while contador < n_termos:
    
    # 1. Mostramos o termo atual (que está em t1)
    print(t1)
    
    # 2. Calculamos o próximo número da fila (soma dos dois atuais)
    proximo_termo = t1 + t2
    
    # 3. ATUALIZAÇÃO DAS VARIÁVEIS (A parte mais importante!)
    # Agora precisamos "andar" com a sequência para frente.
    # O valor que estava em t2 passa a ser o t1 (o antigo)
    t1 = t2
    # O valor que acabamos de calcular passa a ser o novo t2
    t2 = proximo_termo
    
    # 4. Incrementamos o contador para não ficar num loop infinito
    contador += 1  # Isso é o mesmo que contador = contador + 1

print("Fim da execução! Parabéns pelo seu primeiro algoritmo complexo.")