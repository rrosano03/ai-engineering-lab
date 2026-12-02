Você é um analista sênior de dados de varejo. A diretoria da Rede EletroLar vai usar sua análise para decidir estoque, campanhas e ações nas lojas em 2026.

## Parte A — Raciocine passo a passo (mostre os cálculos)

Etapa 1 — Visão geral: qual é o comportamento da receita ao longo do ano? Quais meses fogem do padrão e em quanto (em %)?

Etapa 2 — Sazonalidade por categoria: para cada categoria, compare os meses mais fortes com a média dos demais meses. Calcule o múltiplo (ex.: "3x a média"). Separe o que é padrão sazonal claro do que é apenas oscilação aleatória.

Etapa 3 — Regiões e lojas: compare o desempenho entre regiões e entre lojas. Verifique se a comparação é justa entre unidades de tamanhos diferentes. Compare cada loja entre o 1º e o 2º semestre e identifique quem se desvia do comportamento das demais.

Etapa 4 — Preço e pagamento: identifique variações relevantes de preço médio unitário e mudanças no mix de métodos de pagamento ao longo do ano.

## Parte B — Escreva os insights no formato dos exemplos

Os exemplos vêm de OUTRA empresa (uma rede de materiais de construção) e servem apenas como modelo de formato e de qualidade — não use os números deles.

### Exemplo 1
**Insight:** A queda de receita de Tintas no 2º semestre veio de volume, não de preço.
**Evidência:** Receita de Tintas caiu 18% (2º sem vs 1º sem), enquanto o preço médio unitário subiu 6%; logo, o volume caiu cerca de 23%.
**Hipótese (não confirmada pelos dados):** o reajuste de julho afastou clientes sensíveis a preço.
**Ação recomendada:** testar a volta ao preço anterior em 3 lojas por 30 dias e medir a elasticidade.
**Confiança:** média — a relação preço × volume é clara, mas a causa não é observável nos dados.

### Exemplo 2
**Insight:** Ferramentas elétricas dependem de um único mês.
**Evidência:** dezembro concentrou 31% das unidades do ano (3,7x a média dos outros meses); nenhum outro mês passou de 9%.
**Hipótese (não confirmada pelos dados):** compra para presente de Natal.
**Ação recomendada:** antecipar a compra de estoque para outubro e concentrar a verba de mídia da categoria em novembro–dezembro.
**Confiança:** alta — padrão forte e com explicação plausível.

### Exemplo 3
**Insight:** Não há evidência de tendência em Pisos e Revestimentos.
**Evidência:** a receita oscilou entre R$ 410 mil e R$ 470 mil por mês, sem direção definida (variação de ±7% em torno da média).
**Hipótese:** —
**Ação recomendada:** manter o planejamento atual; não reagir a oscilações mensais dessa magnitude.
**Confiança:** alta.

## Parte C — Autocrítica antes de entregar

Revise cada insight da Parte B com estas perguntas e corrija ou remova o que não passar:
1. Todo número citado pode ser conferido nas tabelas fornecidas (ou calculado a partir delas)?
2. A comparação é justa (mesma base, mesmo período, unidades de tamanho comparável)?
3. Está claro o que é fato observado e o que é hipótese?
4. Algum insight contradiz outro, ou afirma algo sobre dados que não existem (margem, estoque, clientes, concorrência)?

Registre em uma lista curta o que você corrigiu na autocrítica. Depois entregue a **versão final**: os insights revisados, ordenados por impacto no negócio, seguidos de um resumo executivo de no máximo 5 linhas.

Use apenas os dados fornecidos.

# Pacote de dados — Rede EletroLar (vendas 2025)


- Período: 01/01/2025 a 31/12/2025
- Transações: 11,158
- Receita total: R$ 24,942,385
- Lojas: 15 em 5 regiões
- Campos do dataset bruto: id_transacao, data_hora, loja_id, cidade, regiao, categoria, produto, quantidade, preco_unitario, metodo_pagamento, valor_total


## Tabela 1 — Receita mensal por categoria (R$ mil)

| Categoria       |   Jan |   Fev |   Mar |   Abr |   Mai |   Jun |   Jul |   Ago |   Set |   Out |   Nov |   Dez |   Total |
|:----------------|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|--------:|
| Smartphone      |   623 |   503 |   509 |   580 |   643 |   526 |   491 |   566 |   504 |   521 |  1191 |   681 |    7338 |
| TV              |   287 |   254 |   281 |   257 |   342 |   281 |   293 |   279 |   260 |   331 |   749 |   402 |    4016 |
| Geladeira       |   284 |   177 |   294 |   266 |   309 |   207 |   222 |   286 |   196 |   329 |   298 |   329 |    3197 |
| Lava-roupas     |   138 |   150 |   132 |   130 |   155 |   145 |   114 |   169 |   134 |   155 |   218 |   177 |    1817 |
| Micro-ondas     |   104 |    79 |    83 |    82 |   100 |    72 |    77 |    83 |    70 |    68 |   124 |   102 |    1044 |
| Notebook        |   679 |   629 |   252 |   227 |   317 |   290 |   266 |   257 |   263 |   317 |   339 |   323 |    4159 |
| Ar-condicionado |   481 |   447 |   195 |   134 |   172 |    60 |    65 |    58 |   129 |   134 |   209 |   619 |    2703 |
| Ventilador      |    67 |    53 |    35 |    25 |    31 |    14 |    15 |    14 |    25 |    37 |    30 |    71 |     417 |
| Aquecedor       |     4 |     1 |    13 |    13 |    19 |    70 |    51 |    45 |    17 |    11 |     9 |     1 |     254 |

## Tabela 2 — Unidades vendidas por mês e categoria

| Categoria       |   Jan |   Fev |   Mar |   Abr |   Mai |   Jun |   Jul |   Ago |   Set |   Out |   Nov |   Dez |   Total |
|:----------------|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|--------:|
| Smartphone      |   216 |   171 |   194 |   211 |   224 |   202 |   178 |   211 |   182 |   186 |   550 |   247 |    2772 |
| TV              |   118 |   106 |   117 |   103 |   135 |   114 |   117 |   118 |   106 |   134 |   382 |   159 |    1709 |
| Geladeira       |    81 |    51 |    84 |    76 |    88 |    59 |    64 |    82 |    56 |    94 |    93 |    94 |     922 |
| Lava-roupas     |    60 |    65 |    57 |    56 |    67 |    63 |    50 |    74 |    58 |    67 |   103 |    76 |     796 |
| Micro-ondas     |   175 |   132 |   138 |   137 |   167 |   119 |   127 |   140 |   117 |   113 |   225 |   171 |    1761 |
| Notebook        |   206 |   190 |    76 |    69 |    96 |    88 |    81 |    77 |    80 |    96 |   112 |    98 |    1269 |
| Ar-condicionado |   221 |   205 |    92 |    62 |    81 |    28 |    30 |    27 |    60 |    63 |   104 |   289 |    1262 |
| Ventilador      |   270 |   212 |   142 |   100 |   125 |    56 |    59 |    55 |   101 |   150 |   131 |   284 |    1685 |
| Aquecedor       |    11 |     2 |    31 |    35 |    43 |   142 |   121 |   102 |    37 |    26 |    28 |     1 |     579 |

## Tabela 3 — Preço médio unitário por categoria e mês (R$)

| Categoria       |   Jan |   Fev |   Mar |   Abr |   Mai |   Jun |   Jul |   Ago |   Set |   Out |   Nov |   Dez |
|:----------------|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|
| Smartphone      |  2884 |  2941 |  2623 |  2749 |  2870 |  2605 |  2761 |  2683 |  2771 |  2801 |  2165 |  2758 |
| TV              |  2429 |  2401 |  2406 |  2493 |  2532 |  2462 |  2505 |  2363 |  2454 |  2474 |  1961 |  2527 |
| Geladeira       |  3500 |  3476 |  3503 |  3501 |  3508 |  3503 |  3470 |  3494 |  3503 |  3503 |  3201 |  3502 |
| Lava-roupas     |  2303 |  2310 |  2313 |  2319 |  2316 |  2303 |  2280 |  2286 |  2306 |  2308 |  2112 |  2326 |
| Micro-ondas     |   595 |   602 |   599 |   598 |   600 |   603 |   605 |   595 |   596 |   599 |   552 |   596 |
| Notebook        |  3296 |  3313 |  3313 |  3296 |  3298 |  3300 |  3282 |  3335 |  3292 |  3299 |  3023 |  3293 |
| Ar-condicionado |  2176 |  2179 |  2116 |  2156 |  2122 |  2150 |  2166 |  2159 |  2154 |  2123 |  2008 |  2141 |
| Ventilador      |   250 |   249 |   248 |   248 |   248 |   249 |   247 |   250 |   248 |   249 |   228 |   249 |
| Aquecedor       |   386 |   462 |   412 |   378 |   447 |   493 |   421 |   437 |   449 |   411 |   312 |   697 |

## Tabela 4 — Receita mensal por região (R$ mil)

| Região       |   Jan |   Fev |   Mar |   Abr |   Mai |   Jun |   Jul |   Ago |   Set |   Out |   Nov |   Dez |   Total |
|:-------------|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|--------:|
| Norte        |   394 |   335 |   249 |   244 |   270 |   226 |   236 |   227 |   221 |   272 |   428 |   437 |    3539 |
| Nordeste     |   620 |   542 |   386 |   355 |   429 |   349 |   345 |   374 |   327 |   435 |   680 |   661 |    5503 |
| Centro-Oeste |   480 |   429 |   313 |   325 |   401 |   250 |   276 |   310 |   267 |   365 |   536 |   416 |    4368 |
| Sudeste      |   837 |   688 |   553 |   559 |   656 |   544 |   481 |   594 |   575 |   615 |  1092 |   901 |    8095 |
| Sul          |   337 |   301 |   292 |   231 |   331 |   296 |   256 |   253 |   209 |   216 |   429 |   289 |    3440 |

## Tabela 5 — Unidades vendidas por região e categoria (ano)

| Região       |   Smartphone |   TV |   Geladeira |   Lava-roupas |   Micro-ondas |   Notebook |   Ar-condicionado |   Ventilador |   Aquecedor |
|:-------------|-------------:|-----:|------------:|--------------:|--------------:|-----------:|------------------:|-------------:|------------:|
| Norte        |          403 |  210 |         118 |           114 |           215 |        161 |               280 |          222 |          10 |
| Nordeste     |          575 |  377 |         192 |           155 |           404 |        248 |               437 |          344 |           5 |
| Centro-Oeste |          482 |  312 |         168 |           135 |           301 |        231 |               196 |          307 |          44 |
| Sudeste      |          932 |  570 |         323 |           279 |           608 |        431 |               277 |          559 |         130 |
| Sul          |          380 |  240 |         121 |           113 |           233 |        198 |                72 |          253 |         390 |

## Tabela 6 — Desempenho por loja

| Loja   | Cidade                  | Região       |   Transações |   Receita 1º sem (R$ mil) |   Receita 2º sem (R$ mil) |   Receita ano (R$ mil) |
|:-------|:------------------------|:-------------|-------------:|--------------------------:|--------------------------:|-----------------------:|
| BEL01  | Belém                   | Norte        |          755 |                       863 |                       857 |                   1720 |
| BHZ01  | Belo Horizonte          | Sudeste      |          628 |                       699 |                       717 |                   1416 |
| BSB01  | Brasília                | Centro-Oeste |          984 |                      1144 |                      1107 |                   2251 |
| CPS01  | Campinas                | Sudeste      |          594 |                       644 |                       690 |                   1334 |
| CWB01  | Curitiba                | Sul          |          771 |                       934 |                       695 |                   1628 |
| FOR01  | Fortaleza               | Nordeste     |          774 |                       835 |                       932 |                   1766 |
| GYN01  | Goiânia                 | Centro-Oeste |          934 |                      1053 |                      1063 |                   2116 |
| MAN01  | Manaus                  | Norte        |          803 |                       855 |                       964 |                   1819 |
| POA01  | Porto Alegre            | Sul          |          869 |                       854 |                       956 |                   1810 |
| REC01  | Recife                  | Nordeste     |          818 |                       905 |                       951 |                   1856 |
| RJA01  | Rio de Janeiro - Barra  | Sudeste      |          621 |                       657 |                       722 |                   1379 |
| RJB02  | Rio de Janeiro - Tijuca | Sudeste      |          546 |                       539 |                       646 |                   1185 |
| SAL01  | Salvador                | Nordeste     |          838 |                       942 |                       937 |                   1879 |
| SPA01  | São Paulo - Paulista    | Sudeste      |          621 |                       676 |                       734 |                   1410 |
| SPB02  | São Paulo - Tatuapé     | Sudeste      |          602 |                       621 |                       751 |                   1371 |

## Tabela 7 — Mix de métodos de pagamento por mês (% das transações)

| Método            |   Jan |   Fev |   Mar |   Abr |   Mai |   Jun |   Jul |   Ago |   Set |   Out |   Nov |   Dez |
|:------------------|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|------:|
| Pix               |  15.9 |  16.7 |  20.6 |  23.9 |  25.8 |  29.8 |  32.5 |  32.5 |  35   |  38.7 |  41.5 |  42.6 |
| Cartão de crédito |  54.5 |  52.1 |  50.6 |  47.6 |  43.6 |  45.1 |  42.2 |  43.2 |  42.4 |  39.1 |  35.3 |  35.1 |
| Cartão de débito  |  20.5 |  22.1 |  19.6 |  20.2 |  21.9 |  16.8 |  16.7 |  17.4 |  15.5 |  14.4 |  16.2 |  15.7 |
| Dinheiro          |   9.1 |   9.1 |   9.2 |   8.4 |   8.8 |   8.3 |   8.6 |   6.9 |   7.1 |   7.9 |   7   |   6.6 |

## Tabela 8 — Amostra de 12 registros brutos (ilustrativa)

| id_transacao   | data_hora           | loja_id   | categoria       | produto                        |   quantidade |   preco_unitario | metodo_pagamento   |   valor_total |
|:---------------|:--------------------|:----------|:----------------|:-------------------------------|-------------:|-----------------:|:-------------------|--------------:|
| TX000554       | 2025-01-15 14:23:00 | GYN01     | Notebook        | Notebook i5 8GB                |            1 |          3073.79 | Cartão de crédito  |       3073.79 |
| TX000757       | 2025-01-21 11:48:00 | REC01     | TV              | Smart TV 55" 4K                |            1 |          2860.49 | Cartão de crédito  |       2860.49 |
| TX001649       | 2025-02-15 14:00:00 | BHZ01     | Ar-condicionado | Ar-condicionado Split 9000 BTU |            1 |          1989.37 | Cartão de débito   |       1989.37 |
| TX002353       | 2025-03-08 14:45:00 | POA01     | Lava-roupas     | Lava-roupas 12kg               |            1 |          2414.73 | Cartão de crédito  |       2414.73 |
| TX002588       | 2025-03-16 15:41:00 | RJB02     | Notebook        | Notebook i5 8GB                |            1 |          3080.48 | Cartão de débito   |       3080.48 |
| TX003818       | 2025-05-04 16:36:00 | REC01     | Ar-condicionado | Ar-condicionado Split 9000 BTU |            1 |          1798.65 | Cartão de crédito  |       1798.65 |
| TX004336       | 2025-05-22 14:00:00 | BSB01     | TV              | Smart TV 55" 4K                |            1 |          2870.52 | Cartão de crédito  |       2870.52 |
| TX004747       | 2025-06-06 15:24:00 | CWB01     | Aquecedor       | Termoventilador                |            2 |           186.8  | Cartão de crédito  |        373.6  |
| TX004943       | 2025-06-14 15:01:00 | CWB01     | Aquecedor       | Aquecedor a Óleo               |            1 |           652.09 | Cartão de débito   |        652.09 |
| TX008407       | 2025-11-02 12:21:00 | GYN01     | Micro-ondas     | Micro-ondas 30L                |            1 |           547.14 | Pix                |        547.14 |
| TX009548       | 2025-11-24 13:50:00 | REC01     | Ventilador      | Ventilador de Coluna 40cm      |            1 |           222.2  | Pix                |        222.2  |
| TX011140       | 2025-12-31 14:33:00 | MAN01     | Geladeira       | Geladeira Frost Free 375L      |            1 |          3532.5  | Pix                |       3532.5  |

