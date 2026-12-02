"""
Micro-Capstone M2D2 — Gerador do dataset fictício de vendas (Rede EletroLar, ano 2025).

O dataset é 100% sintético. Sete padrões foram plantados de forma controlada para
servir de GABARITO na avaliação dos prompts (ver gabarito/gabarito_padroes.md).

Uso:  python scripts/gerar_dataset.py
Saída: dados/vendas_2025.csv
"""
import numpy as np
import pandas as pd
from pathlib import Path

SEED = 42
rng = np.random.default_rng(SEED)
ROOT = Path(__file__).resolve().parents[1]

# ---------------------------------------------------------------- Lojas
# peso = produtividade relativa da loja (fluxo de clientes)
LOJAS = [
    ("MAN01", "Manaus",          "Norte",        0.95),
    ("BEL01", "Belém",           "Norte",        0.90),
    ("REC01", "Recife",          "Nordeste",     1.00),
    ("SAL01", "Salvador",        "Nordeste",     1.00),
    ("FOR01", "Fortaleza",       "Nordeste",     0.95),
    ("BSB01", "Brasília",        "Centro-Oeste", 1.35),
    ("GYN01", "Goiânia",         "Centro-Oeste", 1.25),
    ("SPA01", "São Paulo - Paulista", "Sudeste", 0.82),
    ("SPB02", "São Paulo - Tatuapé",  "Sudeste", 0.78),
    ("CPS01", "Campinas",        "Sudeste",      0.75),
    ("RJA01", "Rio de Janeiro - Barra",  "Sudeste", 0.80),
    ("RJB02", "Rio de Janeiro - Tijuca", "Sudeste", 0.74),
    ("BHZ01", "Belo Horizonte",  "Sudeste",      0.78),
    ("CWB01", "Curitiba",        "Sul",          1.05),
    ("POA01", "Porto Alegre",    "Sul",          1.00),
]

# ---------------------------------------------------------------- Produtos
# categoria: (peso no mix, [(produto, preço base R$)])
PRODUTOS = {
    "Smartphone":      (22, [("Smartphone Linha A 128GB", 1499), ("Smartphone Linha S 256GB", 3999)]),
    "TV":              (13, [("Smart TV 43\"", 1899), ("Smart TV 55\" 4K", 2999)]),
    "Geladeira":       (8,  [("Geladeira Frost Free 375L", 3499)]),
    "Lava-roupas":     (7,  [("Lava-roupas 12kg", 2299)]),
    "Micro-ondas":     (10, [("Micro-ondas 30L", 599)]),
    "Notebook":        (9,  [("Notebook i5 8GB", 3299)]),
    "Ar-condicionado": (6,  [("Ar-condicionado Split 9000 BTU", 1899), ("Ar-condicionado Split 12000 BTU", 2399)]),
    "Ventilador":      (8,  [("Ventilador de Coluna 40cm", 249)]),
    "Aquecedor":       (3,  [("Aquecedor a Óleo", 699), ("Termoventilador", 199)]),
}

# ---------------------------------------------------------------- Sazonalidade
GERAL_MES = {1: 1.00, 2: 0.92, 3: 0.95, 4: 0.93, 5: 1.00, 6: 0.97,
             7: 0.95, 8: 0.96, 9: 0.94, 10: 0.98, 11: 1.30, 12: 1.22}

VERAO = {12, 1, 2}
INVERNO = {6, 7, 8}


def sazonal(cat: str, regiao: str, mes: int) -> float:
    """Multiplicador de volume por categoria/região/mês (onde os padrões são plantados)."""
    m = 1.0
    # P1 — Ar-condicionado: pico no verão (dez-fev), mais forte no Norte/Nordeste
    if cat == "Ar-condicionado":
        regional = {"Norte": 2.2, "Nordeste": 2.0, "Centro-Oeste": 1.0, "Sudeste": 0.9, "Sul": 0.6}[regiao]
        m *= regional
        if mes in VERAO:
            m *= 3.2
        elif mes in INVERNO:
            m *= 0.35
    if cat == "Ventilador":
        if mes in VERAO:
            m *= 2.0
        elif mes in INVERNO:
            m *= 0.5
    # P2 — Aquecedor: concentrado no Sul no inverno (jun-ago)
    if cat == "Aquecedor":
        regional = {"Norte": 0.05, "Nordeste": 0.05, "Centro-Oeste": 0.4, "Sudeste": 0.7, "Sul": 3.0}[regiao]
        m *= regional
        if mes in INVERNO:
            m *= 5.0 if regiao == "Sul" else 1.8
        elif mes in VERAO:
            m *= 0.15
    # P6 — Notebook: volta às aulas (jan-fev)
    if cat == "Notebook" and mes in (1, 2):
        m *= 2.3
    # P5 — Black Friday (nov): explosão de Smartphone e TV
    if cat in ("Smartphone", "TV") and mes == 11:
        m *= 2.2
    return m


def desconto(cat: str, mes: int) -> float:
    """P5 — descontos de Black Friday derrubam o preço unitário médio em novembro."""
    if mes == 11:
        return 0.80 if cat in ("Smartphone", "TV") else 0.92
    return 1.0


def pix_share(mes: int) -> float:
    """P4 — Pix cresce de ~15% (jan) para ~45% (dez) das transações."""
    return 0.15 + (0.45 - 0.15) * (mes - 1) / 11


def queda_cwb(loja: str, mes: int) -> float:
    """P3 — Loja de Curitiba perde ~28% de volume a partir de julho (problema local)."""
    return 0.72 if (loja == "CWB01" and mes >= 7) else 1.0


# ---------------------------------------------------------------- Geração
BASE = 0.205  # calibrado para ~12 mil transações/ano
datas = pd.date_range("2025-01-01", "2025-12-31", freq="D")
peso_total = sum(p for p, _ in PRODUTOS.values())

linhas = []
for d in datas:
    dow_mult = 1.25 if d.dayofweek >= 5 else 0.92  # fim de semana mais forte
    for cod, cidade, regiao, peso_loja in LOJAS:
        for cat, (peso_cat, itens) in PRODUTOS.items():
            lam = (BASE * peso_loja * (peso_cat / peso_total) * 9
                   * GERAL_MES[d.month] * sazonal(cat, regiao, d.month)
                   * queda_cwb(cod, d.month) * dow_mult)
            n = rng.poisson(lam)
            for _ in range(n):
                produto, preco_base = itens[rng.integers(len(itens))]
                preco = preco_base * desconto(cat, d.month) * rng.normal(1.0, 0.04)
                qtd = 1 if preco > 900 else int(rng.choice([1, 1, 1, 2, 2, 3]))
                # pagamento
                p_pix = pix_share(d.month)
                resto = 1 - p_pix
                if preco > 1500:
                    probs = [p_pix, resto * 0.72, resto * 0.20, resto * 0.08]
                else:
                    probs = [p_pix, resto * 0.40, resto * 0.40, resto * 0.20]
                pag = rng.choice(["Pix", "Cartão de crédito", "Cartão de débito", "Dinheiro"], p=probs)
                hora = int(np.clip(rng.normal(15.5, 2.8), 9, 21))
                minuto = int(rng.integers(0, 60))
                linhas.append({
                    "data_hora": d + pd.Timedelta(hours=hora, minutes=minuto),
                    "loja_id": cod, "cidade": cidade, "regiao": regiao,
                    "categoria": cat, "produto": produto,
                    "quantidade": qtd, "preco_unitario": round(preco, 2),
                    "metodo_pagamento": pag,
                })

df = pd.DataFrame(linhas).sort_values("data_hora").reset_index(drop=True)
df.insert(0, "id_transacao", [f"TX{i:06d}" for i in range(1, len(df) + 1)])
df["valor_total"] = (df["quantidade"] * df["preco_unitario"]).round(2)
df.to_csv(ROOT / "dados" / "vendas_2025.csv", index=False)
print(f"{len(df):,} transações | receita total R$ {df.valor_total.sum():,.2f}")
