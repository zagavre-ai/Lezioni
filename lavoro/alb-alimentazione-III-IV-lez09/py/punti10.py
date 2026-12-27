# -*- coding: utf-8 -*-
import sys,json,re,unicodedata
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
import plan as P
tr=json.load(open('/tmp/claude-0/s/518906046507/scratchpad/lav/trasc.json'))
W=[]
for s in tr:
    cur=None
    for t,p in s['parole']:
        if p.startswith(' ') or cur is None:
            if cur: W.append(cur)
            cur=[t,p.strip()]
        else: cur[1]+=p
    if cur: W.append(cur)
def nz(x): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',x.lower()).encode('ascii','ignore').decode())
STOP=set('della delle degli nella nelle sono viene vengono questo questa quindi anche molto sulla dalla essere hanno quello'.split())
def mm(t): return f"{int(t//60)}:{t%60:04.1f}"
def main(out):
    rows=[]; plan,_=P.assign()
    allu=[(i,a['n']) for a in P.ARGS for i in range(a['u'][0],a['u'][1]+1) if P.U[i]['t'] and i not in P.DROP]
    step=max(1,len(allu)//10); pick=[allu[k] for k in range(step//2,len(allu),step)][:10]
    ok=0; allsc=[]
    for n,(i,arg) in enumerate(pick,1):
        t=P.CT[i]; txt=P.expand(i,P.U[i]['t']); ws=[nz(w) for w in re.findall(r"[A-Za-zÀ-ÿ’']{5,}",P.U[i]['t']) if nz(w) not in STOP][:4]
        found=None
        for tt,w in W:
            if t-20<=tt<=t+25 and nz(w) in ws: 
                if found is None or abs(tt-t)<abs(found[0]-t): found=(tt,w)
        said=' '.join(w for tt,w in W if t-1<=tt<=t+5)
        if found:
            d=t-found[0]; allsc.append(abs(d)); e='sì' if abs(d)<=1 else 'no'; ok+=e=='sì'
            rows.append(f"| {n} | A{arg} | {mm(t)} | {txt[:48]}… | …{said[:44]}… | {mm(found[0])} ({found[1]}) | {d:+.1f} | {e} |")
        else: rows.append(f"| {n} | A{arg} | {mm(t)} | {txt[:48]}… | …{said[:44]}… | non trovata | - | no |")
    hdr="### Controllo dei 10 punti: bordo giallo all'inizio della frase\n\nDieci card prese in tutta la lezione (una ogni circa un decimo); tempi sul video originale della prof. Scarto = accensione meno parola detta (prima parola significativa della card trovata nella trascrizione entro −20/+25 s). Limite richiesto ±1 s.\n\n| # | Arg. | Accensione | Card | Il docente dice | Parola detta a | Scarto s | Entro ±1 s |\n|---|---|---|---|---|---|---|---|\n"
    open(out,'w').write(hdr+'\n'.join(rows)+f"\n\nRisultato: {ok} punti su 10 entro ±1 s.\n")
    print(ok,'su 10')
if __name__=='__main__': main(sys.argv[1])
