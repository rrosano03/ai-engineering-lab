"""Gráficos que documentam os padrões do dataset (graficos/01..05)."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from estilo_graficos import aplicar_estilo, C, finalizar

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "graficos"
aplicar_estilo()
df = pd.read_csv(ROOT / "dados" / "vendas_2025.csv", parse_dates=["data_hora"])
df["mes"] = df.data_hora.dt.month
M = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
x = range(12)

# 01 — sazonalidade de categorias
u = df.pivot_table(index="mes", columns="categoria", values="quantidade", aggfunc="sum")
fig, ax = plt.subplots(figsize=(8, 4))
for i, (cat, lab) in enumerate([("Ar-condicionado", "Ar-condicionado"), ("Notebook", "Notebook"), ("Aquecedor", "Aquecedor")]):
    ax.plot(x, u[cat].values, color=C[i], lw=2, marker="o", ms=4)
    ax.annotate(lab, (11, u[cat].values[-1]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=9, color="#52514e")
ax.set_xticks(list(x), M); ax.set_ylabel("Unidades vendidas")
finalizar(fig, ax, OUT / "01_sazonalidade_categorias.png",
          "P1, P2, P6 — Sazonalidade: ar-condicionado no verão, aquecedor no inverno, notebook na volta às aulas")

# 02 — receita total vs por loja
rec = df.groupby("regiao").valor_total.sum() / 1e6
lojas = df.groupby("regiao").loja_id.nunique()
pl = rec / lojas
ordem = pl.sort_values(ascending=False).index
fig, axs = plt.subplots(1, 2, figsize=(9, 3.6))
for ax, serie, tit in [(axs[0], rec[ordem], "Receita total (R$ milhões)"), (axs[1], pl[ordem], "Receita por loja (R$ milhões)")]:
    cores = [C[1] if r == "Sudeste" else "#a8a7a1" for r in ordem]
    b = ax.bar(range(5), serie.values, color=cores, width=0.62)
    ax.set_xticks(range(5), [f"{r}\n({lojas[r]} lojas)" for r in ordem], fontsize=8)
    ax.set_title(tit, fontsize=10, loc="left", color="#0b0b0b")
    for rect, v in zip(b, serie.values):
        ax.text(rect.get_x() + rect.get_width() / 2, v, f"{v:.1f}".replace(".", ","), ha="center", va="bottom", fontsize=8, color="#52514e")
finalizar(fig, axs, OUT / "02_armadilha_receita_por_loja.png",
          "P7 — Armadilha: o Sudeste lidera a receita total, mas é o último em receita por loja")

# 03 — Curitiba vs demais lojas (índice 1º sem = 100)
r = df.pivot_table(index="mes", columns="loja_id", values="valor_total", aggfunc="sum")
idx = r / r.loc[1:6].mean() * 100
outras = idx.drop(columns="CWB01").mean(axis=1)
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.plot(x, outras.values, color="#a8a7a1", lw=2, marker="o", ms=4)
ax.plot(x, idx["CWB01"].values, color=C[1], lw=2, marker="o", ms=4)
ax.annotate("Média das outras 14 lojas", (11, outras.values[-1]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=9, color="#52514e")
ax.annotate("Curitiba (CWB01)", (11, idx["CWB01"].values[-1]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=9, color="#52514e")
ax.axvline(5.5, color="#d8d7d2", lw=1, ls="--")
ax.set_xticks(list(x), M); ax.set_ylabel("Índice de receita (média jan–jun = 100)")
finalizar(fig, ax, OUT / "03_queda_curitiba.png", "P3 — Curitiba descola das demais lojas a partir de julho")

# 04 — mix de pagamento
mix = pd.crosstab(df.mes, df.metodo_pagamento, normalize="index") * 100
fig, ax = plt.subplots(figsize=(8, 3.8))
for i, met in enumerate(["Pix", "Cartão de crédito", "Cartão de débito", "Dinheiro"]):
    ax.plot(x, mix[met].values, color=C[i], lw=2, marker="o", ms=4)
    ax.annotate(met, (11, mix[met].values[-1]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=9, color="#52514e")
ax.set_xticks(list(x), M); ax.set_ylabel("% das transações")
finalizar(fig, ax, OUT / "04_mix_pagamento.png", "P4 — Pix cresce o ano todo e toma espaço do cartão de crédito")

# 05 — Black Friday: volume e preço
s = df[df.categoria.isin(["Smartphone", "TV"])]
un = s.pivot_table(index="mes", columns="categoria", values="quantidade", aggfunc="sum")
pm = s.groupby(["mes", "categoria"]).apply(lambda g: g.valor_total.sum() / g.quantidade.sum(), include_groups=False).unstack()
fig, axs = plt.subplots(1, 2, figsize=(9, 3.6))
for i, cat in enumerate(["Smartphone", "TV"]):
    axs[0].plot(x, un[cat].values, color=C[i], lw=2, marker="o", ms=4)
    axs[1].plot(x, pm[cat].values, color=C[i], lw=2, marker="o", ms=4)
axs[0].set_title("Unidades vendidas", fontsize=10, loc="left"); axs[1].set_title("Preço médio unitário (R$)", fontsize=10, loc="left")
for ax in axs:
    ax.set_xticks(list(x), M, fontsize=7)
axs[0].legend(["Smartphone", "TV"], frameon=False, fontsize=8)
finalizar(fig, axs, OUT / "05_black_friday.png", "P5 — Black Friday: volume dispara em novembro, preço médio cai ~20%")
print("ok")
