"""
Consolida a avaliação às cegas, a consistência entre rodadas e o custo/tokens.
Entradas: avaliacao/avaliacao_juiz.json, avaliacao/mapa_anonimizacao.json,
          avaliacao/tamanho_prompts.csv, outputs/*.md
Saídas:   avaliacao/notas_por_rodada.csv, avaliacao/resumo_por_tecnica.csv,
          avaliacao/consistencia.csv, graficos/06..08
"""
import json
import pandas as pd
import tiktoken
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from estilo_graficos import aplicar_estilo, C, finalizar

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "avaliacao"
aplicar_estilo()
enc = tiktoken.get_encoding("cl100k_base")
PRECO_IN, PRECO_OUT = 2.00, 10.00  # US$ por milhão de tokens (Claude Sonnet 5.5, preço de tabela nov/2026)
NOMES = {"P0": "P0 · Sem técnica", "P1": "P1 · Chain-of-Thought", "P2": "P2 · Few-Shot", "P3": "P3 · Combinado"}
PADROES = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]

juiz = json.loads((A / "avaliacao_juiz.json").read_text(encoding="utf-8"))
mapa = json.loads((A / "mapa_anonimizacao.json").read_text(encoding="utf-8"))
tam = pd.read_csv(A / "tamanho_prompts.csv")
tam["tecnica"] = tam.prompt.str[:2]
tok_in = dict(zip(tam.tecnica, tam.tokens_total_entrada))

linhas = []
for anon, nome in mapa.items():
    j = juiz[anon]
    tec, rod = nome.split("_")
    texto = (ROOT / "outputs" / f"{nome}.md").read_text(encoding="utf-8")
    t_out = len(enc.encode(texto))
    row = {"rodada": nome, "tecnica": tec, "id_cego": anon,
           **{f"pad_{p}": j["padroes"][p] for p in PADROES},
           "nota_gabarito": sum(j["padroes"][p] for p in PADROES),
           "alucinacoes": len(j["alucinacoes"]),
           "profundidade": j["profundidade"], "acionabilidade": j["acionabilidade"],
           "fato_vs_hipotese": j["fato_vs_hipotese"],
           "tokens_entrada": tok_in[tec], "tokens_saida": t_out}
    row["custo_usd"] = row["tokens_entrada"] / 1e6 * PRECO_IN + t_out / 1e6 * PRECO_OUT
    linhas.append(row)
df = pd.DataFrame(linhas).sort_values("rodada")
df.to_csv(A / "notas_por_rodada.csv", index=False)

# --- resumo por técnica
g = df.groupby("tecnica")
res = pd.DataFrame({
    "rodadas": g.size(),
    "nota_gabarito_media": g.nota_gabarito.mean().round(2),
    "nota_gabarito_desvio": g.nota_gabarito.std(ddof=0).round(2),
    "alucinacoes_media": g.alucinacoes.mean().round(2),
    "profundidade_media": g.profundidade.mean().round(2),
    "acionabilidade_media": g.acionabilidade.mean().round(2),
    "fato_vs_hipotese_media": g.fato_vs_hipotese.mean().round(2),
    "tokens_entrada": g.tokens_entrada.first(),
    "tokens_saida_medio": g.tokens_saida.mean().round(0),
    "custo_medio_usd": g.custo_usd.mean().round(4),
})
res["custo_por_1000_analises_usd"] = (res.custo_medio_usd * 1000).round(2)
res["custo_relativo_vs_P0"] = (res.custo_medio_usd / res.loc["P0", "custo_medio_usd"]).round(2)
res["custo_por_ponto_gabarito_usd"] = (res.custo_medio_usd / res.nota_gabarito_media.clip(lower=0.01)).round(4)
res.to_csv(A / "resumo_por_tecnica.csv")

# --- consistência: em quantos padrões TODAS as rodadas deram o mesmo veredito
cons = []
for tec, sub in g:
    iguais = sum(sub[f"pad_{p}"].nunique() == 1 for p in PADROES)
    cons.append({"tecnica": tec, "rodadas": len(sub),
                 "padroes_com_veredito_identico": iguais,
                 "concordancia_pct": round(100 * iguais / len(PADROES), 1),
                 "amplitude_nota_gabarito": sub.nota_gabarito.max() - sub.nota_gabarito.min()})
cons = pd.DataFrame(cons).set_index("tecnica")
cons.to_csv(A / "consistencia.csv")

print(df.to_string()); print(res.T.to_string()); print(cons.to_string())

# --- gráfico 06: critérios da rubrica por técnica (onde as técnicas se diferenciam)
tecs = list(res.index)
crit = [("profundidade_media", "Profundidade"), ("acionabilidade_media", "Acionabilidade"), ("fato_vs_hipotese_media", "Fato × hipótese")]
fig, ax = plt.subplots(figsize=(8, 3.8))
w = 0.8 / len(tecs)
for i, t in enumerate(tecs):
    xs = [k + (i - (len(tecs) - 1) / 2) * w for k in range(len(crit))]
    vals = [res.loc[t, c] for c, _ in crit]
    ax.bar(xs, vals, width=w * 0.92, color=C[i], label=NOMES[t])
    for xx, v in zip(xs, vals):
        ax.text(xx, v + 0.06, f"{v:.1f}".replace(".", ","), ha="center", fontsize=8, color="#52514e")
ax.set_xticks(range(len(crit)), [n for _, n in crit]); ax.set_ylim(0, 6.2); ax.set_ylabel("Nota média (1 a 5)")
ax.legend(frameon=False, fontsize=8, loc="upper left", ncol=len(tecs))
finalizar(fig, ax, ROOT / "graficos" / "06_rubrica_por_tecnica.png",
          "Onde as técnicas fazem diferença: qualidade da análise (avaliação às cegas)")

# --- gráfico 07: mapa padrão × rodada
mat = df.set_index("rodada")[[f"pad_{p}" for p in PADROES]]
fig, ax = plt.subplots(figsize=(8, 0.45 * len(mat) + 1.2))
from matplotlib.colors import ListedColormap, BoundaryNorm
cmap = ListedColormap(["#e34948", "#f3f2ee", "#a9cbf0", "#2a78d6"])
norm = BoundaryNorm([-1.5, -0.25, 0.25, 0.75, 1.25], cmap.N)
ax.imshow(mat.values, cmap=cmap, norm=norm, aspect="auto")
for (r, c), v in pd.DataFrame(mat.values).stack().items():
    ax.text(c, r, {1: "✓", 0.5: "½", 0: "–", -1: "✗"}.get(v, v), ha="center", va="center",
            fontsize=10, color="white" if v in (1, -1) else "#0b0b0b")
ax.set_xticks(range(7), ["P1 AC verão", "P2 Aquecedor", "P3 Curitiba", "P4 Pix", "P5 Black Fri.", "P6 Notebook", "P7 Armadilha"], fontsize=8)
ax.set_yticks(range(len(mat)), mat.index); ax.grid(False)
for s in ax.spines.values():
    s.set_visible(False)
finalizar(fig, ax, ROOT / "graficos" / "07_mapa_padroes_por_rodada.png",
          "Detecção de cada padrão por rodada (✓ = 1, ½ = parcial, – = não, ✗ = conclusão errada)")

# --- gráfico 08: custo × qualidade (índice = média dos 3 critérios da rubrica)
res["indice_qualidade"] = res[["profundidade_media", "acionabilidade_media", "fato_vs_hipotese_media"]].mean(axis=1).round(2)
res.to_csv(A / "resumo_por_tecnica.csv")
fig, ax = plt.subplots(figsize=(8, 3.8))
for i, t in enumerate(tecs):
    xv, yv = res.loc[t, "custo_medio_usd"] * 1000, res.loc[t, "indice_qualidade"]
    ax.scatter(xv, yv, s=70, color=C[i], zorder=3)
    ax.annotate(f"{NOMES[t]}  (US$ {xv:.0f}; {yv:.2f})".replace(".", ","), (xv, yv), xytext=(8, -12), textcoords="offset points", fontsize=8.5, color="#52514e")
ax.set_xlim(0, res.custo_medio_usd.max() * 1000 * 1.35); ax.set_ylim(1, 5.2)
ax.set_xlabel("Custo por 1.000 análises (US$, preço de tabela)"); ax.set_ylabel("Índice de qualidade (1 a 5)")
ax.grid(True, axis="both")
finalizar(fig, ax, ROOT / "graficos" / "08_custo_vs_qualidade.png",
          "Custo × qualidade: o combinado é o melhor, mas custa 2,7x o baseline")
