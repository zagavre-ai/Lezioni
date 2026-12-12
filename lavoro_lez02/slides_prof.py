# -*- coding: utf-8 -*-
# Raggruppa le card della prof in slide (max 3 card, altezze misurate nel browser) e calcola i tempi nel pezzo.
import json, re, html
from core import Browser, fa
import pezzi as PZ
from cards import carte
ARGN={'INT':'Introduzione','T1':'Struttura e composizione della lana','T2':'Lana sucida e proprietà','T3':'Reattività chimica e manutenzione','T4':'Classificazioni e analisi di laboratorio'}
ABS={19:378.0,38:861.8}
MAXH=800
def bold(testo,kws):
    h=html.escape(testo)
    for k in kws:
        if '=' in k: continue
        e=html.escape(k)
        m=re.search(re.escape(e),h,re.I)
        if m: h=h[:m.start()]+'<b>'+h[m.start():m.end()]+'</b>'+h[m.end():]
    return h
def costruisci_slide():
    P=PZ.costruisci(); C=carte()
    for c in C:
        if c['i'] in ABS: c['t']=ABS[c['i']]
    C.sort(key=lambda c:c['t'])
    res={}
    with Browser() as B:
        B.load('scene/slide.html')
        for nome,p in P.items():
            if nome=='D0': continue
            f,dur=PZ.mappa_tempo(p['iv'])
            cs=[c for c in C if p['st']-0.3<=c['t']<p['en']-0.5]
            for c in cs: c['to']=round(max(0.3,f(c['t'])),2); c['html']=bold(c['testo'],c['kw'])
            # misure altezza
            B.pg.evaluate("d=>setData(d)",{'label':'x','foot':'','cards':[{'html':c['html'],'t0':0,'t1':1} for c in cs],'kw':[]})
            H=B.pg.evaluate("measure()")
            for c,h in zip(cs,H): c['h']=h
            # immagini speciali
            slides=[]; cur=[]; hs=0
            def chiudi():
                nonlocal cur,hs
                if cur: slides.append({'cards':cur}); cur=[]; hs=0
            for c in cs:
                special=c['i'] in (38,39,40)
                if special and c['i']==38: chiudi()
                if special and c['i']==39: chiudi()
                if cur and (len(cur)>=3 or hs+22+c['h']>MAXH or (c['i']==40 and False)): chiudi()
                cur.append(c); hs+=c['h']+(22 if len(cur)>1 else 0)
                if c['i']==38 or c['i']==40: chiudi()
            chiudi()
            res[nome]={'dur':dur,'slides':slides,'arg':p['arg']}
    return P,res
if __name__=='__main__':
    P,R=costruisci_slide()
    tot=0
    for n,r in R.items():
        print(n,'dur %.0f'%r['dur'],'slide',len(r['slides']))
        tot+=len(r['slides'])
        for s in r['slides']:
            print('   ',[ (c['i'],c['to'],c['h']) for c in s['cards']])
    print('totale slide',tot)
    json.dump({'R':R},open('slides_prof.json','w'),ensure_ascii=False,indent=1)
