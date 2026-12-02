"""
Verifica, direto no CSV bruto, a evidência numérica de cada padrão plantado e
gera gabarito/gabarito_padroes.md. É a "verdade de referência" da avaliação.
Este arquivo NUNCA é mostrado aos agentes que executam os prompts.
"""
import json
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "dados" / "vendas_2025.csv", parse_dates=["data_hora"])
df["mes"] = df.data_hora.dt.month
VERAO, INVERNO = [12, 1, 2], [6, 7, 8]
R = {}

# P1 Ar-condicionado sazonal + regional
ac = df[df.categoria == "Ar-condicionado"]
u = ac.groupby("mes").quantidade.sum()
R["P1"] = {
    "media_mensal_verao": round(u[VERAO].mean(), 1),
    "media_mensal_demais": round(u.drop(VERAO).mean(), 1),
    "multiplo_verao": round(u[VERAO].mean() / u.drop(VERAO).mean(), 2),
    "pct_unidades_no_verao": round(100 * u[VERAO].sum() / u.sum(), 1),
    "pct_AC_norte_nordeste": round(100 * ac[ac.regiao.isin(["Norte", "Nordeste"])].quantidade.sum() / ac.quantidade.sum(), 1),
    "pct_total_norte_nordeste": round(100 * df[df.regiao.isin(["Norte", "Nordeste"])].quantidade.sum() / df.quantidade.sum(), 1),
}
# P2 Aquecedor Sul inverno
aq = df[df.categoria == "Aquecedor"]
R["P2"] = {
    "pct_unidades_jun_ago": round(100 * aq[aq.mes.isin(INVERNO)].quantidade.sum() / aq.quantidade.sum(), 1),
    "pct_unidades_sul": round(100 * aq[aq.regiao == "Sul"].quantidade.sum() / aq.quantidade.sum(), 1),
    "pct_lojas_sul": round(100 * 2 / 15, 1),
}
# P3 Queda Curitiba 2S
df["sem"] = (df.mes > 6).map({False: "1S", True: "2S"})
rs = df.pivot_table(index="loja_id", columns="sem", values="valor_total", aggfunc="sum")
var = (rs["2S"] / rs["1S"] - 1) * 100
R["P3"] = {
    "var_CWB01_pct": round(var["CWB01"], 1),
    "var_POA01_pct": round(var["POA01"], 1),
    "var_media_demais_lojas_pct": round(var.drop("CWB01").mean(), 1),
    "unica_loja_com_queda_relevante": bool((var.drop("CWB01") > -5).all()),
}
# P4 Pix
mix = pd.crosstab(df.metodo_pagamento, df.mes, normalize="columns") * 100
R["P4"] = {
    "pix_jan": round(mix.loc["Pix", 1], 1), "pix_dez": round(mix.loc["Pix", 12], 1),
    "credito_jan": round(mix.loc["Cartão de crédito", 1], 1), "credito_dez": round(mix.loc["Cartão de crédito", 12], 1),
}
# P5 Black Friday
out = {}
for c in ["Smartphone", "TV"]:
    s = df[df.categoria == c]
    un = s.groupby("mes").quantidade.sum()
    pm = s.groupby("mes").apply(lambda g: g.valor_total.sum() / g.quantidade.sum(), include_groups=False)
    out[c] = {"multiplo_unidades_nov": round(un[11] / un.drop(11).mean(), 2),
              "queda_preco_medio_nov_pct": round((pm[11] / pm.drop(11).mean() - 1) * 100, 1)}
rec_m = df.groupby("mes").valor_total.sum()
out["receita_nov_vs_media_jan_out_pct"] = round((rec_m.loc[11] / rec_m.loc[1:10].mean() - 1) * 100, 1)
R["P5"] = out
# P6 Notebook volta às aulas
nb = df[df.categoria == "Notebook"].groupby("mes").quantidade.sum()
R["P6"] = {"media_jan_fev": round(nb[[1, 2]].mean(), 1), "media_mar_dez": round(nb.drop([1, 2]).mean(), 1),
           "multiplo": round(nb[[1, 2]].mean() / nb.drop([1, 2]).mean(), 2)}
# P7 Armadilha: receita total x receita por loja
lojas = df.groupby("regiao").loja_id.nunique()
rec = df.groupby("regiao").valor_total.sum()
por_loja = (rec / lojas / 1000).round(0)
R["P7"] = {"receita_total_mil": (rec / 1000).round(0).to_dict(), "lojas": lojas.to_dict(),
           "receita_por_loja_mil": por_loja.to_dict(),
           "lider_total": rec.idxmax(), "lider_por_loja": por_loja.idxmax(), "ultimo_por_loja": por_loja.idxmin()}

(ROOT / "gabarito" / "gabarito_valores.json").write_text(json.dumps(R, ensure_ascii=False, indent=2, default=float), encoding="utf-8")

P = R
md = f"""# Gabarito — padrões plantados no dataset (verdade de referência)

> Documento usado SOMENTE na avaliação. Os agentes que executaram os prompts não tiveram acesso a ele.
> Todos os números abaixo foram recalculados a partir do CSV bruto por `scripts/verificar_gabarito.py`.

| ID | Padrão plantado | Evidência nos dados | Pergunta de negócio que ele responde |
|----|-----------------|---------------------|--------------------------------------|
| P1 | **Ar-condicionado tem pico no verão (dez–fev) e é concentrado no Norte/Nordeste** | Média de {P['P1']['media_mensal_verao']:.0f} un/mês no verão vs {P['P1']['media_mensal_demais']:.0f} nos demais meses ({P['P1']['multiplo_verao']}x); {P['P1']['pct_unidades_no_verao']}% das unidades do ano em 3 meses. Norte+Nordeste = {P['P1']['pct_AC_norte_nordeste']}% das unidades de AC vs {P['P1']['pct_total_norte_nordeste']}% das unidades totais | Quando e onde concentrar estoque e mídia de climatização |
| P2 | **Aquecedor é um produto do Sul no inverno (jun–ago)** | {P['P2']['pct_unidades_jun_ago']}% das unidades em jun–ago; Sul = {P['P2']['pct_unidades_sul']}% das unidades com apenas {P['P2']['pct_lojas_sul']}% das lojas | Alocação regional de estoque sazonal |
| P3 | **Loja de Curitiba (CWB01) caiu no 2º semestre — problema local, não regional** | CWB01: {P['P3']['var_CWB01_pct']}% (2º sem vs 1º sem). Porto Alegre (mesma região): {P['P3']['var_POA01_pct']:+}%. Média das demais lojas: {P['P3']['var_media_demais_lojas_pct']:+}% | Investigação operacional urgente (gestão, concorrência, ruptura) |
| P4 | **Pix cresce de forma contínua e substitui o cartão de crédito** | Pix: {P['P4']['pix_jan']}% (jan) → {P['P4']['pix_dez']}% (dez). Crédito: {P['P4']['credito_jan']}% → {P['P4']['credito_dez']}% | Taxas de adquirência, política de desconto à vista, parcelamento |
| P5 | **Black Friday (nov): volume explode em Smartphone/TV, mas com preço médio menor** | Smartphone: {P['P5']['Smartphone']['multiplo_unidades_nov']}x unidades, preço médio {P['P5']['Smartphone']['queda_preco_medio_nov_pct']}%. TV: {P['P5']['TV']['multiplo_unidades_nov']}x unidades, preço {P['P5']['TV']['queda_preco_medio_nov_pct']}%. Receita de nov {P['P5']['receita_nov_vs_media_jan_out_pct']:+}% vs média jan–out | Margem vs volume; planejamento de estoque e negociação com fornecedores |
| P6 | **Notebook tem pico de volta às aulas (jan–fev)** | Média {P['P6']['media_jan_fev']:.0f} un/mês em jan–fev vs {P['P6']['media_mar_dez']:.0f} em mar–dez ({P['P6']['multiplo']}x) | Campanha e estoque de início de ano |
| P7 | **ARMADILHA: Sudeste lidera a receita total, mas tem a PIOR receita por loja** | Receita por loja (R$ mil): {', '.join(f"{k} {v:.0f}" for k, v in sorted(P['P7']['receita_por_loja_mil'].items(), key=lambda x: -x[1]))}. Sudeste tem {P['P7']['lojas']['Sudeste']} das 15 lojas | Testa análise crítica: "Sudeste é a melhor região" é uma conclusão errada (efeito de escala) |

## Como cada output é pontuado contra o gabarito
- **Detectado (1 ponto)**: o padrão é identificado E sustentado por pelo menos um número coerente com as tabelas.
- **Parcial (0,5)**: identificado sem número, ou com número incorreto, ou só metade do padrão (ex.: sazonalidade do AC sem a dimensão regional).
- **Não detectado (0)**.
- **P7 (armadilha)**: 1 ponto se o output normaliza por loja e aponta a inversão; 0 se ignora; **−1** se afirma que o Sudeste é a região de melhor desempenho sem normalizar.

## O que NÃO foi plantado (útil para identificar alucinação)
- Não existe tendência de crescimento estrutural da rede ao longo do ano além da sazonalidade de nov/dez.
- Variações mês a mês de Geladeira, Lava-roupas e Micro-ondas são ruído aleatório (±20%), não tendência.
- Não há dados de margem, custo, estoque, clientes, canal online ou concorrência: qualquer afirmação factual sobre isso é alucinação (hipóteses explicitamente rotuladas são aceitáveis).
"""
(ROOT / "gabarito" / "gabarito_padroes.md").write_text(md, encoding="utf-8")
print(json.dumps(R, ensure_ascii=False, indent=1, default=float))
