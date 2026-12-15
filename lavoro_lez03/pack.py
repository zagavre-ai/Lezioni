import json,re
from lib import *
from slides import *
from clips import t as T, TOP
P=json.load(open(B+'plan.json'))
cards=json.load(open(B+'cards.json'))
starts=[T[TOP[k]]['inizio'] for k in range(7)]
def topic_of(t0): return max(k for k in range(7) if t0>=starts[k]-0.01)
def tmap(k,t0):
    acc=0
    for a,b in P[str(k)]['keep']:
        if t0<=b: return acc+max(0,t0-a)
        acc+=b-a
    return acc
TITLES=["Il marketing e il mercato","Il mercato globale","Consumatore e concorrenza","Le strategie competitive","Marketing strategico e operativo","Ambiente di marketing e microambiente","Le cinque forze di Porter e il macroambiente"]
KW=[["marketing","mercato","mercato obiettivo","miopia di marketing","valore per il cliente"],["globalizzazione","concorrenza","consumatore","canali di vendita","responsabilità sociale"],["analisi del consumatore","6W: le sei domande what, who, where, why, how, when","analisi della concorrenza","concorrenti diretti e indiretti"],["differenziazione","leadership di costo","concentrazione","nicchia di mercato"],["marketing strategico","marketing operativo","marketing mix","4P: prodotto, prezzo, distribuzione, promozione","CRM: gestione delle relazioni con i clienti"],["ambiente di marketing","microambiente","macroambiente","quota di mercato assoluta e relativa"],["cinque forze di Porter","barriere all'entrata","macroambiente","consumerismo e ambientalismo"]]
def kws(k,cs):
    out=[]
    txt=' '.join(c['t'] for c in cs)
    for s,v in SIGLE.items():
        if re.search(r'\b'+re.escape(s)+r'\b',txt): out.append(v)
    for c in cs:
        if c['b'] and ':' in c['t']:
            h=c['t'].split(':')[0]
            if len(h)<34 and h not in [o for o in out]: out.append(h)
    if not out: out=KW[k][:3]
    return out[:5]
def pack(pg):
    plan=[]
    for k in range(7):
        cs=[dict(c,t0c=tmap(k,c['t0'])) for c in cards if topic_of(c['t0'])==k]
        slides=[];cur=[]
        def hh(lst):
            data={'title':'','label':'','foot':'','dur':99,'kw':[],'cards':[{'html':fmt(c)[0],'t0':0} for c in lst]}
            import json as j
            return pg.evaluate('(s)=>{setSlide(s);return height()}',data)
        for c in cs:
            if cur and (len(cur)>=3 or hh(cur+[c])>830): slides.append(cur);cur=[]
            cur.append(c)
        if cur: slides.append(cur)
        plan.append(slides)
    return plan
if __name__=='__main__':
    with sync_playwright() as p:
        br,pg=browser(p); open(B+'page.html','w').write(page_html()); pg.goto('file://'+B+'page.html'); pg.wait_for_timeout(600)
        plan=pack(pg); br.close()
    out=[]
    for k,sl in enumerate(plan):
        print(k+1,len(sl),'slide','; carte',sum(len(s) for s in sl),'; clip',round(P[str(k)]['dur']))
        out.append([[dict(c) for c in s] for s in sl])
    json.dump(out,open(B+'packed.json','w'),ensure_ascii=False)
