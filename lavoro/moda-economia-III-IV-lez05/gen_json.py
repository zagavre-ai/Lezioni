import sys, json; sys.path.insert(0, '/home/user/w/prod')
from contenuto import *
T = json.load(open('/home/user/w/lavoro/test_xlsx.json'))
refs = ["Prodotto aumentato: include il beneficio essenziale ed effettivo insieme a servizi integrativi quali garanzia, assistenza post vendita e consegna.",
 "Profondità: numero medio di varianti offerte per ogni singolo prodotto all'interno della linea.",
 "Ciclo breve, proprio di capi a diffusione rapidissima ma soggetti a veloce obsolescenza, amati da consumatori innovatori e caratterizzati da alto rischio di rimanenze di magazzino.",
 "Verde simboleggia natura, freschezza e risanamento emotivo.",
 "Conoscenza: esprime il grado di notorietà e familiarità del marchio presso i consumatori."]
qz = {}
for k, t, a, b in ARGOMENTI: qz[f'Q{k}'] = {"title": f"Quiz {k} · {t}", "items": QUIZ[k]}
qz['QV'] = {"title": "Verifica finale · Prodotto", "soglia": 0.8, "items": [{"p": x['domanda'], "a": x['corretta'], "w": x['errate'], "ref": r} for x, r in zip(T, refs)]}
json.dump(qz, open('/home/user/w/prod/out/quiz_argomenti.json', 'w'), ensure_ascii=False, indent=1)
json.dump(COMPITI_JSON, open('/home/user/w/prod/out/compiti.json', 'w'), ensure_ascii=False, indent=1)
print({k: len(v['items']) for k, v in qz.items()})
