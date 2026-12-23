import json, re, sys
sys.path.insert(0,'/tmp/w/prod')
from sent import build
# ---- correzioni dell'ASR (termini controllati sul PDF della prof) e riempitivi
SUB=[
 (r'<unk>C',' °C'),(r'<unk>',' °'),
 (r'\b[Aa]cido le[ij]co\b','acido oleico'),(r"\bl'acido leico\b","l'acido oleico"),(r'\bacido rinoe\b','acido'),
 (r'\bcroleina\b','acroleina'),(r"\bla acroleina\b","l'acroleina"),(r"\bLa croleina\b","L'acroleina"),(r"\bla crolleina\b","l'acroleina"),(r'\bcrolleina\b','acroleina'),
 (r'\berugico\b','erucico'),(r'\bbracatura\b','brucatura'),(r'\bbrocatura\b','brucatura'),(r'\braccolta a mato\b','raccolta a mano'),
 (r'\bbacchiatura\b','abbacchiatura'),(r'\bsensifici\b','sansifici'),(r'\bmargherine\b','margarine'),(r'\bmargherina\b','margarina'),(r'\bMargherina\b','Margarina'),
 (r'\bolioevo\b','olio EVO'),(r'\bOlio Evo\b','olio EVO'),(r'\bolio Evo\b','olio EVO'),(r'\bEvo\b','EVO'),
 (r"\bl'ardo\b","il lardo"),(r"\ball'ardo\b","al lardo"),(r'\blasugna\b','la sugna'),(r'\bsfrutto\b','strutto'),(r'\bstrutto e lasugna\b','strutto e sugna'),
 (r"\batticello\b","latticello"),(r"\bl'atticello\b","il latticello"),(r'\bpanna astray\b','panna spray'),(r'\bpianna\b','panna'),
 (r'\baffianamento\b','affioramento'),(r'\bocidità\b','acidità'),(r'\bL dl\b','LDL'),(r'\bpurificazione continua\b','burrificazione continua'),
 (r'\bchilocal\b','chilocalorie'),(r'\bipocolesterolinizzante\b','ipocolesterolemizzante'),(r'\bipocolesterolemizzante\b','ipocolesterolemizzante'),
 (r'\bfiscoli\b','fiscoli'),(r'\bdecanter\b','decanter'),
]
FILL=[r'\bdiciamo,?\s',r'\b[Ee]hm\b[.,]?\s*',r'\b[Uu]m\b[.,]?\s*',r'\b[Uu]h\b[.,]?\s*',r'\b[Uu]h can um\b',r'\.\.\.',r'\bWow\.']
def clean(t):
    for f in FILL: t=re.sub(f,' ',t)
    for a,b in SUB: t=re.sub(a,b,t)
    t=re.sub(r'\s+',' ',t).strip(' ,')
    t=re.sub(r'\s+([,.;:?!])',r'\1',t)
    if t: t=t[0].upper()+t[1:]
    if t and t[-1] not in '.?!': t+='.'
    return t
def merged(sents):
    out=[]
    for s in sents:
        raw=s['txt']
        if out and (raw[:1].islower() or len(raw.split())<=2):
            out[-1]['raw']+=' '+raw
        else: out.append({'t':s['t'],'raw':raw,'ids':[]})
        out[-1]['ids'].append(s['i'])
    for o in out: o['txt']=clean(o['raw'])
    return out
if __name__=='__main__':
    X=build(); M=merged(X)
    print(len(M))
    json.dump(M,open('/tmp/w/prod/cards_auto.json','w'),ensure_ascii=False,indent=0)
    for k,m in enumerate(M): print(k,round(m['t'],1),m['txt'])
