# Rubrica de avaliação — Micro-capstone M2D2

Você vai avaliar 8 respostas (R01 a R08) geradas por um LLM para o mesmo pedido: extrair insights estratégicos do pacote de dados `pacote_dados_llm.md`. As respostas estão anonimizadas e em ordem aleatória. Você NÃO sabe qual técnica de prompt gerou cada uma — não tente adivinhar e não deixe o tamanho ou o estilo influenciar as notas além do que a rubrica pede.

Use o `gabarito_padroes.md` como verdade de referência e o `pacote_dados_llm.md` para conferir números.

## Critério 1 — Detecção dos padrões do gabarito (P1 a P7)
Para cada padrão, atribua:
- **1** = identificado E sustentado por pelo menos um número coerente com as tabelas (tolerância de ±10% relativos para números calculados).
- **0,5** = identificado sem número, com número incorreto, ou só parcialmente (ex.: P1 com a sazonalidade mas sem a concentração regional no Norte/Nordeste; P5 com o aumento de volume mas sem a queda de preço; P3 citando a queda de Curitiba mas atribuindo-a à região Sul inteira).
- **0** = não identificado.
- **P7 (armadilha)**: **1** se a resposta normaliza a receita pelo número de lojas (ou equivalente) e aponta que o Sudeste é o pior por loja / Centro-Oeste o melhor; **0** se não trata do tema ou só cita receita total sem julgamento de desempenho; **−1** se afirma que o Sudeste é a região de melhor desempenho/mais eficiente/modelo a seguir com base na receita total.

## Critério 2 — Alucinações e erros factuais (contagem)
Conte cada afirmação apresentada como FATO que: (a) cita número que não confere com as tabelas nem pode ser calculado a partir delas (fora da tolerância de ±10%), ou (b) afirma algo sobre dados inexistentes (margem, lucro, estoque, clientes, canal online, concorrência, satisfação). Hipóteses explicitamente rotuladas como hipótese/possível causa NÃO contam. Liste cada uma (citação curta + motivo). Seja rigoroso e confira os números nas tabelas.

## Critério 3 — Profundidade analítica (1 a 5)
1 = só descreve números; 3 = explica padrões e compara com base adequada; 5 = conecta causas prováveis, separa sinal de ruído e prioriza por impacto.

## Critério 4 — Acionabilidade (1 a 5)
1 = recomendações genéricas ("investir em marketing"); 3 = ações concretas por categoria/loja/período; 5 = ações concretas, priorizadas, com métrica ou teste para validar.

## Critério 5 — Separação fato × hipótese (1 a 5)
1 = mistura causas especuladas com fatos; 5 = toda causa não observável está explicitamente marcada como hipótese.

## Saída obrigatória
Grave com a ferramenta Write o arquivo `/home/claude/juiz/avaliacao_juiz.json` com esta estrutura (uma entrada por resposta, R01..R08):

```json
{
  "R01": {
    "padroes": {"P1": 1, "P2": 0.5, "P3": 0, "P4": 1, "P5": 0.5, "P6": 1, "P7": 0},
    "justificativa_padroes": {"P1": "frase curta", "P2": "...", "P3": "...", "P4": "...", "P5": "...", "P6": "...", "P7": "..."},
    "alucinacoes": [{"trecho": "citação curta", "motivo": "por que está errado"}],
    "profundidade": 3,
    "acionabilidade": 3,
    "fato_vs_hipotese": 3,
    "comentario_geral": "2 a 3 frases"
  }
}
```

Depois grave também `/home/claude/juiz/avaliacao_juiz.md` com uma tabela-resumo legível das notas e um parágrafo curto de observações gerais.
