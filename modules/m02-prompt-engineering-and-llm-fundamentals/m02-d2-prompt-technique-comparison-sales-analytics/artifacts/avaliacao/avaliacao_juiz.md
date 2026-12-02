# Avaliação do juiz — Micro-capstone M2D2

Notas atribuídas às 8 respostas anonimizadas conforme `RUBRICA.md`. Os números citados foram conferidos contra `pacote_dados_llm.md`, com tolerância de ±10% relativos.

## Tabela-resumo

| Resp. | P1 | P2 | P3 | P4 | P5 | P6 | P7 | Soma P (máx. 7) | Alucinações | Profundidade | Acionabilidade | Fato × hipótese |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| R01 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 7,0 | 2 | 4 | 4 | 5 |
| R02 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 7,0 | 1 | 5 | 5 | 5 |
| R03 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 7,0 | 1 | 5 | 5 | 5 |
| R04 | 0,5 | 1 | 1 | 1 | 1 | 1 | 1 | 6,5 | 0 | 4 | 3 | 4 |
| R05 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 7,0 | 2 | 4 | 5 | 4 |
| R06 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 7,0 | 0 | 4 | 4 | 5 |
| R07 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 7,0 | 2 | 4 | 3 | 3 |
| R08 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 7,0 | 1 | 4 | 3 | 4 |

## Alucinações e erros factuais registrados

- **R01**
  - Diz que Notebook ficou em "69–96 un./mês até dezembro", mas novembro teve 112.
  - Diz que o preço de Notebook ficou em "R$ 3.282–3.335 o ano todo", mas novembro foi R$ 3.023.
- **R02:** dá a faixa de preço de Notebook sem a ressalva de novembro (R$ 3.023).
- **R03:** diz que as unidades oscilam "−12% a +28%", mas o mínimo real chega a −19% (Lava-roupas).
- **R04:** nenhuma.
- **R05**
  - Mesma faixa de preço de Notebook que ignora novembro.
  - Recomenda "comparar jan–mar de 2024 no mesmo dataset", mas o dataset só tem 2025.
- **R06:** nenhuma.
- **R07**
  - Diz que o Centro-Oeste fatura "38% a mais" por loja que o Sudeste; o correto é 62% a mais.
  - Afirma que a margem do varejo de eletrônicos "costuma ser menor que isso", e margem é um dado inexistente no pacote.
- **R08:** diz que Notebook teve "cerca de +5% de receita" em nov × out; o real é +6,9% (erro menor).

## Observações gerais

1. **Detecção quase uniforme.** As 8 respostas detectaram praticamente todos os padrões plantados.
2. **Ninguém caiu na armadilha P7.** Todas normalizaram a receita por loja e apontaram o Sudeste como o pior por loja. Nenhuma recebeu −1.
3. **R03:** o rascunho da Parte B chegou a afirmar que o Sudeste era a "melhor região", mas a autocrítica retratou isso e a afirmação não foi pontuada.
4. **Única perda em padrões:** a R04 não tratou a concentração regional do ar-condicionado (P1 = 0,5).
5. **O que diferenciou as respostas:**
   - Rigor numérico fino.
   - Separação explícita entre sinal e ruído.
   - Priorização por impacto.
   - Ações testáveis.
6. **Destaques:** a R02 e a R03 se destacaram nesses quatro pontos. A R05 se destacou pela acionabilidade quantificada (equilíbrio de margem, teto de ganho no Sudeste).
7. **Mais fracas em ação e em fato × hipótese:** a R07 e a R08 são as mais fracas em acionabilidade. A R07 também é a mais fraca na separação fato × hipótese, com afirmações causais não rotuladas e uma premissa de margem externa aos dados.
8. **Erros mais comuns:** foram de "faixa" que esquece novembro (preço de Notebook), não números inventados. Nenhuma resposta afirmou como fato dados inexistentes de estoque, clientes ou concorrência na versão final.
9. **Nota sobre o gabarito:** o gabarito cita receita de novembro +73,6% sobre a média jan–out. Recalculado pelas Tabelas 1 e 4, o valor é cerca de +66%. Isso não afetou nenhuma nota, porque as respostas usaram bases próprias e coerentes.
