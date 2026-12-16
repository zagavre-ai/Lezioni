import json,re,math,os,hashlib
cards=json.load(open('cards_al.json'))
HEAD=[(0,"Il marketing ristorativo"),(54,"A che cosa serve il marketing"),(170,"Orientamento al prodotto o al mercato"),(221,"Il marketing mix: le 4P"),(269,"La promozione"),(379,"Oltre le 4P"),(457,"Le 4C: dall'azienda al cliente"),(516,"Il marketing plan"),(633,"L'analisi del mercato"),(725,"La clientela: il target"),(780,"Gli stili di vita"),(1043,"Esigenze speciali: la disabilità"),(1144,"Bambini e famiglie"),
(1232,"I regimi alimentari"),(1351,"La gestione della clientela"),(1530,"La promozione dell'impresa"),(1604,"Social, sito e recensioni"),
(1784,"Il menù: storia e funzioni"),(1933,"Le carte"),(2117,"Le tipologie di menù"),(2302,"Le tipologie nel dettaglio"),(2470,"Il menù dietetico"),
(2629,"Progettare il menù"),(2770,"La sequenza delle portate"),(2862,"Aspetto grafico e obblighi di legge"),(2985,"Dove guarda il cliente"),(3033,"Le variabili di stesura"),(3088,"Le norme di scrittura")]
def heading(t):
    h=HEAD[0][1]
    for s,n in HEAD:
        if t>=s-0.01: h=n
    return h
def nl(txt,w=62): 
    return sum(max(1,math.ceil(len(p)/w)) for p in txt.split('\n'))
def hgt(c): return nl(c['text'])*60+44+8+18
slides=[];cur=None
for i,c in enumerate(cards):
    h=heading(c['t']); lead=c.get('lead')
    new=cur is None or cur['h']!=h or cur['lead']!=lead or len(cur['cards'])>=3 or cur['hh']+hgt(c)>(640 if lead else 700)
    if new:
        cur=dict(h=h,lead=lead,cards=[],hh=0); slides.append(cur)
    cur['cards'].append(i); cur['hh']+=hgt(c)
for k,s in enumerate(slides): s['id']=k
print(len(slides),[len(s['cards']) for s in slides][:40])
json.dump(slides,open('slides.json','w'),ensure_ascii=False)
