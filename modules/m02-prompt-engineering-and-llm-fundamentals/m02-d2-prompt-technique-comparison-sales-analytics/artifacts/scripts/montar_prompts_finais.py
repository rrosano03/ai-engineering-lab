"""
Injeta o pacote de dados em cada template de prompt e mede o tamanho em tokens.
Saída: prompts/finais/*.md (exatamente o texto enviado ao modelo) e avaliacao/tamanho_prompts.csv
Tokenização: tiktoken cl100k_base (proxy; cada fornecedor usa o próprio tokenizador,
mas a proporção entre prompts é o que interessa para a comparação).
"""
import csv
from pathlib import Path
import tiktoken

ROOT = Path(__file__).resolve().parents[1]
enc = tiktoken.get_encoding("cl100k_base")
pacote = (ROOT / "dados" / "pacote_dados_llm.md").read_text(encoding="utf-8")
tok_pacote = len(enc.encode(pacote))
(ROOT / "prompts" / "finais").mkdir(exist_ok=True)

linhas = []
for tpl in sorted((ROOT / "prompts").glob("P*.md")):
    texto_tpl = tpl.read_text(encoding="utf-8")
    instr = texto_tpl.replace("{{PACOTE_DE_DADOS}}", "").strip()
    final = texto_tpl.replace("{{PACOTE_DE_DADOS}}", pacote)
    (ROOT / "prompts" / "finais" / tpl.name).write_text(final, encoding="utf-8")
    linhas.append({"prompt": tpl.stem, "tokens_instrucao": len(enc.encode(instr)),
                   "tokens_dados": tok_pacote, "tokens_total_entrada": len(enc.encode(final))})

with open(ROOT / "avaliacao" / "tamanho_prompts.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=linhas[0].keys()); w.writeheader(); w.writerows(linhas)
for l in linhas:
    print(l)
