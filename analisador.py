import os
import ast
import pandas as pd
from radon.complexity import cc_visit
from radon.metrics import mi_visit

# -----------------------------
# FUNÇÕES AUXILIARES
# -----------------------------

def contar_linhas(codigo):
    linhas = codigo.splitlines()

    loc_total = 0
    loc_codigo = 0
    loc_comentarios = 0
    loc_branco = 0

    dentro_docstring = False

    for linha in linhas:
        strip = linha.strip()

        # Linha em branco
        if strip == "":
            loc_branco += 1
            continue

        loc_total += 1

        # Detectar docstrings """ ou '''
        if strip.startswith('"""') or strip.startswith("'''"):
            loc_comentarios += 1
            dentro_docstring = not dentro_docstring
            continue

        if dentro_docstring:
            loc_comentarios += 1
            continue

        # Comentário #
        if strip.startswith("#"):
            loc_comentarios += 1
        else:
            loc_codigo += 1

    return loc_total, loc_codigo, loc_comentarios, loc_branco


def extrair_estrutura_ast(codigo):
    try:
        arvore = ast.parse(codigo)
    except:
        return 0, 0

    num_funcoes = 0
    max_aninhamento = 0

    def visitar(node, nivel=0):
        nonlocal num_funcoes, max_aninhamento
        max_aninhamento = max(max_aninhamento, nivel)

        if isinstance(node, ast.FunctionDef):
            num_funcoes += 1

        for filho in ast.iter_child_nodes(node):
            visitar(filho, nivel + 1)

    visitar(arvore)
    return num_funcoes, max_aninhamento


# -----------------------------
# FUNÇÃO PRINCIPAL
# -----------------------------

def analisar_codigo(diretorio_raiz):
    dados = []

    for root, dirs, files in os.walk(diretorio_raiz):
        for file in files:
            if file.endswith(".py") and file != "analisador.py":

                caminho_completo = os.path.join(root, file)

                partes = caminho_completo.split(os.sep)
                ia = partes[-3]
                rodada = partes[-2]
                problema = file.replace(".py", "")

                try:
                    with open(caminho_completo, "r", encoding="utf-8") as f:
                        codigo = f.read()

                    # -------- LINHAS --------
                    loc_total, loc_codigo, loc_comentarios, loc_branco = contar_linhas(codigo)

                    # -------- COMPLEXIDADE --------
                    blocos = cc_visit(codigo)
                    cc_total = sum([b.complexity for b in blocos]) if blocos else 0

                    # -------- MI --------
                    mi = mi_visit(codigo, True)

                    # -------- AST --------
                    num_funcoes, max_aninhamento = extrair_estrutura_ast(codigo)

                    dados.append({
                        "IA": ia,
                        "Rodada": rodada,
                        "Problema": problema,
                        "LOC_total": loc_total,
                        "LOC_codigo": loc_codigo,
                        "LOC_comentarios": loc_comentarios,
                        "LOC_branco": loc_branco,
                        "CC_total": cc_total,
                        "MI": mi,
                        "Num_funcoes": num_funcoes,
                        "Max_aninhamento": max_aninhamento
                    })

                except Exception as e:
                    print(f"Erro ao ler {file}: {e}")

    df = pd.DataFrame(dados)

    # Ordenar dataset para facilitar análise posterior
    df = df.sort_values(by=["IA", "Problema", "Rodada"])

    # Salvar CSV final
    df.to_csv("dataset_final.csv", index=False)
    print("Dataset final gerado: dataset_final.csv")


# EXECUÇÃO
analisar_codigo(".")
