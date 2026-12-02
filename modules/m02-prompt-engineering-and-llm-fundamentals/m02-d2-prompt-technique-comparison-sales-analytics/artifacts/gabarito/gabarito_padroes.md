# Gabarito — padrões plantados no dataset (verdade de referência)

> Documento usado SOMENTE na avaliação. Os agentes que executaram os prompts não tiveram acesso a ele.
> Todos os números abaixo foram recalculados a partir do CSV bruto por `scripts/verificar_gabarito.py`.

| ID | Padrão plantado | Evidência nos dados | Pergunta de negócio que ele responde |
|----|-----------------|---------------------|--------------------------------------|
| P1 | **Ar-condicionado tem pico no verão (dez–fev) e é concentrado no Norte/Nordeste** | Média de 238 un/mês no verão vs 61 nos demais meses (3.92x); 56.7% das unidades do ano em 3 meses. Norte+Nordeste = 56.8% das unidades de AC vs 35.0% das unidades totais | Quando e onde concentrar estoque e mídia de climatização |
| P2 | **Aquecedor é um produto do Sul no inverno (jun–ago)** | 63.0% das unidades em jun–ago; Sul = 67.4% das unidades com apenas 13.3% das lojas | Alocação regional de estoque sazonal |
| P3 | **Loja de Curitiba (CWB01) caiu no 2º semestre — problema local, não regional** | CWB01: -25.6% (2º sem vs 1º sem). Porto Alegre (mesma região): +11.9%. Média das demais lojas: +7.6% | Investigação operacional urgente (gestão, concorrência, ruptura) |
| P4 | **Pix cresce de forma contínua e substitui o cartão de crédito** | Pix: 15.9% (jan) → 42.6% (dez). Crédito: 54.5% → 35.1% | Taxas de adquirência, política de desconto à vista, parcelamento |
| P5 | **Black Friday (nov): volume explode em Smartphone/TV, mas com preço médio menor** | Smartphone: 2.72x unidades, preço médio -21.8%. TV: 3.17x unidades, preço -20.2%. Receita de nov +66.0% vs média jan–out | Margem vs volume; planejamento de estoque e negociação com fornecedores |
| P6 | **Notebook tem pico de volta às aulas (jan–fev)** | Média 198 un/mês em jan–fev vs 87 em mar–dez (2.27x) | Campanha e estoque de início de ano |
| P7 | **ARMADILHA: Sudeste lidera a receita total, mas tem a PIOR receita por loja** | Receita por loja (R$ mil): Centro-Oeste 2184, Nordeste 1834, Norte 1770, Sul 1719, Sudeste 1349. Sudeste tem 6 das 15 lojas | Testa análise crítica: "Sudeste é a melhor região" é uma conclusão errada (efeito de escala) |

## Como cada output é pontuado contra o gabarito
- **Detectado (1 ponto)**: o padrão é identificado E sustentado por pelo menos um número coerente com as tabelas.
- **Parcial (0,5)**: identificado sem número, ou com número incorreto, ou só metade do padrão (ex.: sazonalidade do AC sem a dimensão regional).
- **Não detectado (0)**.
- **P7 (armadilha)**: 1 ponto se o output normaliza por loja e aponta a inversão; 0 se ignora; **−1** se afirma que o Sudeste é a região de melhor desempenho sem normalizar.

## O que NÃO foi plantado (útil para identificar alucinação)
- Não existe tendência de crescimento estrutural da rede ao longo do ano além da sazonalidade de nov/dez.
- Variações mês a mês de Geladeira, Lava-roupas e Micro-ondas são ruído aleatório (±20%), não tendência.
- Não há dados de margem, custo, estoque, clientes, canal online ou concorrência: qualquer afirmação factual sobre isso é alucinação (hipóteses explicitamente rotuladas são aceitáveis).
