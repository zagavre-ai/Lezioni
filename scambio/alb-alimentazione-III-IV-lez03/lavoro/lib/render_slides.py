import sys, json, os, re
sys.path.insert(0,'/home/work/lib')
from topics import T
from cards import cards_for, LISTA_REFUSI
from align import segmenti_tema, dp_allinea, norm
import slides as S
from playwright.sync_api import sync_playwright
OUT='/home/work/slide'; os.makedirs(OUT,exist_ok=True)
INTRO=[(1.4,"Da questa lezione in poi noi andremo a porre il nostro focus sulle grandi categorie alimentari a nostra disposizione."),
 (16.6,"Quindi da questa lezione partiremo con quelli che sono i cereali, poi proseguire con i prodotti ortofrutticoli, quelli di origine animale, i loro derivati e così via."),
 (31.5,"Abbiamo bisogno di avere ben definiti tutti gli alimenti delle varie categorie, poi andare a capire quali possono costituire i nostri macronutrienti e i nostri micronutrienti."),
 (47.8,"Come effettivamente dobbiamo porci in totale sicurezza per evitare quelle che possono essere le varie contaminazioni di cui abbiamo già accennato nella lezione precedente.")]
SPEC={41:'TAB1',61:'TAB2',113:'RISO4'}
def piano_tema(t):
    """restituisce lista di slide: dict(kind, cards[(testo,t)], t0) e durata"""
    if t['n']==0:
        segs,dur=segmenti_tema(t)
        t0=INTRO[0][0]-1.4  # tempi intro riferiti al sorgente: converti con offset del primo segmento
        sl=[dict(kind='cards',cards=[(x,tt-1.4+0.0) for tt,x in INTRO[:2]]),dict(kind='cards',cards=[(x,tt-1.4) for tt,x in INTRO[2:]])]
        return sl,dur
    segs,dur=segmenti_tema(t)
    cs=cards_for(t['unita']); testi=[x[1] for x in cs]
    res=dp_allinea(testi,segs)
    items=[]
    for (k,x),(tt,sc) in zip(cs,res):
        items.append(dict(u=k,testo=x,t=tt,sc=sc))
        if k in SPEC and x is cs[[i for i,(kk,_) in enumerate(cs) if kk==k][-1]][1]:
            # tempo speciale: primo segmento con parola chiave dopo tt
            kw={'TAB1':'tabella','TAB2':'tabella','RISO4':'tondo'}[SPEC[k]]
            tn=None
            for sg in segs:
                if sg['t']>tt+1 and kw in norm(sg['testo']): tn=sg['t']; break
            items.append(dict(u=SPEC[k],testo=SPEC[k],t=(tn if tn else tt+6),sc=1))
    # raggruppa
    import math
    sl=[]; cur=[]; h=0
    for it in items:
        if it['u'] in ('TAB1','TAB2','RISO4'):
            if cur: sl.append(dict(kind='cards',cards=cur)); cur=[]; h=0
            sl.append(dict(kind=it['u'],cards=[(it['testo'],it['t'])])); continue
        hh=S.righe(it['testo'])*60+44+22
        if cur and (len(cur)>=3 or h+hh>780): sl.append(dict(kind='cards',cards=cur)); cur=[]; h=0
        cur.append((it['testo'],it['t'])); h+=hh
    if cur: sl.append(dict(kind='cards',cards=cur))
    return sl,dur
def main(pag0=1):
    out={}; pag=pag0
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        for t in T:
            if len(sys.argv)>1 and str(t['n']) not in sys.argv[1:]: continue
            sl,dur=piano_tema(t); states=[]; info=[]
            for si,s in enumerate(sl):
                titolo=t['titolo'] if t['n']>0 else 'Le grandi categorie alimentari'
                kick="La professoressa spiega"
                if s['kind']=='cards':
                    tx=[c[0] for c in s['cards']]
                    for j,(x,tt) in enumerate(s['cards']):
                        body=S.cards_html(tx,j,j); fn=f"{OUT}/t{t['n']}_s{si}_c{j}.png"
                        pg.set_content(S.page(titolo,kick,body,t['chiavi'],pag)); pg.wait_for_timeout(60); pg.screenshot(path=fn)
                        states.append((tt,fn))
                    # stato finale della slide per la dispensa
                    pg.set_content(S.page(titolo,kick,S.cards_html(tx,len(tx)-1,-1),t['chiavi'],pag)); pg.wait_for_timeout(40)
                    fd=f"{OUT}/t{t['n']}_s{si}_fin.png"; pg.screenshot(path=fd)
                else:
                    if s['kind']=='TAB1': body=S.tabella(S.TAB1,210); tl='Valori nutrizionali per 100 g di prodotto'
                    elif s['kind']=='TAB2': body=S.tabella(S.TAB2,210,True); tl='Tipi di farina e grado di abburattamento'
                    else: body=S.riso_html('/home/work/img'); tl='Classificazione del riso (Unione Europea)'
                    fn=f"{OUT}/t{t['n']}_s{si}_c0.png"; pg.set_content(S.page(tl,kick,body,t['chiavi'],pag)); pg.wait_for_timeout(250); pg.screenshot(path=fn)
                    states.append((s['cards'][0][1],fn)); fd=fn
                info.append(dict(pag=pag,fin=fd,kind=s['kind'],testi=[c[0] for c in s['cards']])); pag+=1
            states.sort()
            out[t['n']]=dict(durata=dur,stati=states,slide=info)
            print(t['n'],t['titolo'],'slide',len(sl),'stati',len(states),'durata',round(dur,1),flush=True)
        br.close()
    json.dump(out,open(f'/home/work/slide/piano_{"_".join(sys.argv[1:]) or "tutti"}.json','w'),ensure_ascii=False,indent=1)
    json.dump(LISTA_REFUSI,open('/home/work/slide/refusi.json','w'),ensure_ascii=False)
if __name__=='__main__': main()
