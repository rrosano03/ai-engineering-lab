import json, re, sys, unicodedata, statistics, importlib
from collections import Counter

casos = {c["id"]: c for c in json.load(open("casos.json"))["casos"]}
CLASSES = {"frio", "morno", "quente"}

def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"\s+", " ", s).strip()
    return s.strip(" \"'“”‘’.,;:!?")

def m1_formato(o, versao):
    req = {"temperatura": str, "confianca": (int, float), "sinais": list, "justificativa": str}
    if versao == "v2":
        req["criterios"] = dict
    for k, t in req.items():
        if k not in o or not isinstance(o[k], t): return 0
    if o["temperatura"] not in CLASSES: return 0
    if not 0 <= o["confianca"] <= 1: return 0
    if not all(isinstance(x, str) for x in o["sinais"]): return 0
    if versao == "v2":
        crit = o["criterios"]
        for k in ("pedido_concreto", "urgencia_ou_decisao", "interesse_no_servico"):
            if not isinstance(crit.get(k), bool): return 0
        if len(o["justificativa"].split()) > 30 or len(o["sinais"]) > 3: return 0
    return 1

def m3_fidelidade(o, msg):
    if not o["sinais"]: return 0.0
    m = norm(msg)
    return sum(1 for s in o["sinais"] if norm(s) and norm(s) in m) / len(o["sinais"])

def avaliar(versao):
    R = importlib.import_module(f"resultados_{versao}").R
    linhas, por_caso = [], {}
    for cid, run, fenced, raw in R:
        o = json.loads(raw)
        gab = casos[cid]["gabarito"]
        m1 = m1_formato(o, versao)
        m2 = int(o["temperatura"] == gab)
        m3 = m3_fidelidade(o, casos[cid]["mensagem"])
        m5 = int(m2 == 0 and o["confianca"] >= 0.7)
        linhas.append(dict(caso=cid, exec=run, temp=o["temperatura"], conf=o["confianca"], m1=m1, m2=m2, m3=round(m3, 2), m5=m5, nsinais=len(o["sinais"])))
        por_caso.setdefault(cid, []).append(linhas[-1])
    resumo = []
    for cid, ls in por_caso.items():
        cont = Counter(l["temp"] for l in ls)
        m4 = cont.most_common(1)[0][1] / len(ls)
        resumo.append(dict(caso=cid, categoria=casos[cid]["categoria"], gabarito=casos[cid]["gabarito"],
            respostas="/".join(l["temp"] for l in sorted(ls, key=lambda x: x["exec"])),
            m1=statistics.mean(l["m1"] for l in ls), m2=statistics.mean(l["m2"] for l in ls),
            m3=round(statistics.mean(l["m3"] for l in ls), 2), m4=round(m4, 2), m5=sum(l["m5"] for l in ls),
            conf_media=round(statistics.mean(l["conf"] for l in ls), 2)))
    tot = dict(m1=statistics.mean(l["m1"] for l in linhas), m2=statistics.mean(l["m2"] for l in linhas),
               m3=round(statistics.mean(l["m3"] for l in linhas), 3), m4=round(statistics.mean(r["m4"] for r in resumo), 3),
               m5=sum(l["m5"] for l in linhas), n=len(linhas))
    cat = {}
    for r in resumo:
        cat.setdefault(r["categoria"], []).append(r["m2"])
    tot["acerto_por_categoria"] = {k: round(statistics.mean(v), 2) for k, v in cat.items()}
    return linhas, resumo, tot

if __name__ == "__main__":
    v = sys.argv[1]
    linhas, resumo, tot = avaliar(v)
    for r in resumo: print(r)
    print(tot)
    json.dump(dict(linhas=linhas, resumo=resumo, total=tot), open(f"metricas_{v}.json", "w"), ensure_ascii=False, indent=1)
