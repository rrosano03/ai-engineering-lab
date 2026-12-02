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

{{PACOTE_DE_DADOS}}
