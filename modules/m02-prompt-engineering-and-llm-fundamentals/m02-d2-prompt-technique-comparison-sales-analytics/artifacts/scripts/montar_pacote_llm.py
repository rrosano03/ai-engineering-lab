"""
Monta o PACOTE DE DADOS enviado ao LLM (dados/pacote_dados_llm.md).

Por que agregar? 11 mil linhas (~1 milhão de caracteres) não cabem de forma útil
na janela de contexto e o LLM não é uma ferramenta confiável para somar milhares
de linhas. A prática correta é: código faz a agregação (determinística), o LLM
faz a interpretação. As mesmas tabelas são usadas em TODOS os prompts, para que
a única variável do experimento seja a técnica de prompt.

Nenhuma tabela foi desenhada para "apontar" os padrões plantados: são os cortes
padrão que qualquer analista de varejo pediria (tempo x categoria, região, loja,
pagamento, preço).
"""
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "dados" / "vendas_2025.csv", parse_dates=["data_hora"])
df["mes"] = df.data_hora.dt.month
MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
CATS = ["Smartphone", "TV", "Geladeira", "Lava-roupas", "Micro-ondas", "Notebook",
        "Ar-condicionado", "Ventilador", "Aquecedor"]
REGS = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]


def md(tab: pd.DataFrame, index_name: str) -> str:
    tab = tab.copy()
    tab.index.name = index_name
    return tab.to_markdown()


out = []
out.append("# Pacote de dados — Rede EletroLar (vendas 2025)\n")
out.append(f"- Período: 01/01/2025 a 31/12/2025\n- Transações: {len(df):,}\n"
           f"- Receita total: R$ {df.valor_total.sum():,.0f}\n- Lojas: 15 em 5 regiões\n"
           "- Campos do dataset bruto: id_transacao, data_hora, loja_id, cidade, regiao, categoria, "
           "produto, quantidade, preco_unitario, metodo_pagamento, valor_total\n")

# T1 receita mensal por categoria (R$ mil)
t1 = (df.pivot_table(index="categoria", columns="mes", values="valor_total", aggfunc="sum") / 1000).round(0)
t1 = t1.reindex(CATS); t1.columns = MESES
t1["Total"] = t1.sum(axis=1)
out.append("## Tabela 1 — Receita mensal por categoria (R$ mil)\n\n" + md(t1.astype(int), "Categoria"))

# T2 unidades mensais por categoria
t2 = df.pivot_table(index="categoria", columns="mes", values="quantidade", aggfunc="sum").reindex(CATS)
t2.columns = MESES; t2["Total"] = t2.sum(axis=1)
out.append("## Tabela 2 — Unidades vendidas por mês e categoria\n\n" + md(t2.astype(int), "Categoria"))

# T3 preço médio unitário por categoria/mês
t3 = (df.groupby(["categoria", "mes"]).apply(lambda g: g.valor_total.sum() / g.quantidade.sum(), include_groups=False)
      .unstack().reindex(CATS).round(0))
t3.columns = MESES
out.append("## Tabela 3 — Preço médio unitário por categoria e mês (R$)\n\n" + md(t3.astype(int), "Categoria"))

# T4 receita mensal por região (R$ mil)
t4 = (df.pivot_table(index="regiao", columns="mes", values="valor_total", aggfunc="sum") / 1000).round(0).reindex(REGS)
t4.columns = MESES; t4["Total"] = t4.sum(axis=1)
out.append("## Tabela 4 — Receita mensal por região (R$ mil)\n\n" + md(t4.astype(int), "Região"))

# T5 unidades por região x categoria (ano)
t5 = df.pivot_table(index="regiao", columns="categoria", values="quantidade", aggfunc="sum").reindex(REGS)[CATS]
out.append("## Tabela 5 — Unidades vendidas por região e categoria (ano)\n\n" + md(t5.astype(int), "Região"))

# T6 desempenho por loja
df["semestre"] = (df.mes > 6).map({False: "1S", True: "2S"})
g = df.groupby(["loja_id", "cidade", "regiao"])
t6 = pd.DataFrame({
    "Transações": g.size(),
    "Receita 1º sem (R$ mil)": (df[df.semestre == "1S"].groupby(["loja_id", "cidade", "regiao"]).valor_total.sum() / 1000).round(0),
    "Receita 2º sem (R$ mil)": (df[df.semestre == "2S"].groupby(["loja_id", "cidade", "regiao"]).valor_total.sum() / 1000).round(0),
    "Receita ano (R$ mil)": (g.valor_total.sum() / 1000).round(0),
}).reset_index().set_index("loja_id")
t6 = t6.rename(columns={"cidade": "Cidade", "regiao": "Região"})
for c in t6.columns[3:]:
    t6[c] = t6[c].astype(int)
out.append("## Tabela 6 — Desempenho por loja\n\n" + md(t6, "Loja"))

# T7 mix de pagamento por mês (% das transações)
t7 = (pd.crosstab(df.metodo_pagamento, df.mes, normalize="columns") * 100).round(1)
t7 = t7.reindex(["Pix", "Cartão de crédito", "Cartão de débito", "Dinheiro"]); t7.columns = MESES
out.append("## Tabela 7 — Mix de métodos de pagamento por mês (% das transações)\n\n" + md(t7, "Método"))

# T8 amostra de registros brutos
amostra = df.sample(12, random_state=7).sort_values("data_hora")[
    ["id_transacao", "data_hora", "loja_id", "categoria", "produto", "quantidade", "preco_unitario", "metodo_pagamento", "valor_total"]]
out.append("## Tabela 8 — Amostra de 12 registros brutos (ilustrativa)\n\n" + amostra.to_markdown(index=False))

texto = "\n\n".join(out) + "\n"
(ROOT / "dados" / "pacote_dados_llm.md").write_text(texto, encoding="utf-8")
print(f"pacote: {len(texto):,} caracteres (~{len(texto)//4:,} tokens estimados)")
