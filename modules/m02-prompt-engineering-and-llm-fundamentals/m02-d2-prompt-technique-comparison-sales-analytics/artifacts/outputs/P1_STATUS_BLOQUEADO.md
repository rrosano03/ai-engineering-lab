# P1 — Chain-of-Thought isolado: execuções bloqueadas

As 3 execuções do prompt `prompts/P1_chain_of_thought.md` foram interrompidas pelos filtros de segurança do provedor do modelo (Claude Sonnet 5.5) antes de gerar qualquer resposta. O motivo informado pela API foi `reasoning_extraction`: o filtro bloqueia pedidos que exigem que o modelo exponha seu raciocínio passo a passo.

O mesmo bloqueio atingiu a 3ª execução do P3 (combinado). As rodadas 1 e 2 do P3, que também contêm as etapas de Chain-of-Thought, foram concluídas normalmente.

Consequências para o experimento:
- A técnica Chain-of-Thought foi avaliada DENTRO do prompt combinado (P3, Parte A). Não houve uma medição isolada dela.
- O bloqueio é um achado do experimento: em produção, um prompt que exige "mostre o raciocínio" pode falhar de forma intermitente, dependendo do provedor (ver Relatório, seção 10).

Para completar o P1: rode `prompts/finais/P1_chain_of_thought.md` 3 vezes em sessões novas de outro modelo e salve as respostas como `outputs/P1_r1.md`, `P1_r2.md` e `P1_r3.md`.
