import json,re,html
from playwright.sync_api import sync_playwright
S=json.load(open('../w/trasc.json')); C=json.load(open('cards_t.json')); E=json.load(open('edl.json'))
MAT='Laboratorio dei servizi enogastronomici · Settore Cucina'
TITOLI={'T1':'Alimento, classificazioni e nuove tipologie','T2':'Qualità alimentare e variabili di consumo','T3':'Frodi, agromafie ed etichettatura','T4':'Allergie, intolleranze e celiachia','T5':'Marchi di qualità, sostenibilità e certificazioni','T6':'HACCP e sicurezza alimentare'}
SIGLE=[('OGM','OGM = organismi con patrimonio genetico modificato'),('EFSA','EFSA = ente UE di consulenza scientifica'),('CE','CE = Comunità europea'),('UE','UE = Unione europea'),
 ('ICQRF','ICQRF = tutela della qualità e repressione frodi'),('DGA','DGA = dose giornaliera ammissibile'),('DOP','DOP = denominazione di origine protetta'),('IGP','IGP = indicazione geografica protetta'),
 ('STG','STG = specialità tradizionale garantita'),('PAT','PAT = prodotti agroalimentari tradizionali'),('DE.CO.','DE.CO. = denominazione comunale di origine'),('DOCG','DOCG = denominazione di origine controllata e garantita'),
 ('DOC','DOC = denominazione di origine controllata'),('IGT','IGT = indicazione geografica tipica'),('ISO','ISO = norme internazionali'),('UNI','UNI = norma italiana'),('OMS','OMS = Organizzazione mondiale della sanità'),
 ('FAO','FAO = Organizzazione ONU per alimentazione e agricoltura'),('CCP','CCP = punti critici di controllo'),('OSA','OSA = operatore del settore alimentare'),('HACCP','HACCP = sistema di autocontrollo igienico'),
 ('ASL','ASL = azienda sanitaria locale'),('TMC','TMC = termine minimo di conservazione'),('ONU','ONU = Nazioni Unite')]
def sig(txt): 
    o=[]
    for s,e in SIGLE:
        if re.search(r'(?<![A-Za-z])'+re.escape(s)+r'(?![A-Za-z])',txt) and e not in o: o.append(e)
    return o
# tempo di ogni card nel pezzo dell'argomento
def to_piece(k,t):
    for s,e,p in E[k]['keep']:
        if t<s: return p
        if t<=e: return p+(t-s)
    return E[k]['dur']
rng={k:(S[v['a']]['inizio'],S[v['b']]['fine']) for k,v in E.items()}
starts=sorted((rng[k][0],k) for k in rng)
def topic_of(t):
    r=None
    for s,k in starts:
        if t>=s-0.5: r=k
    return r or 'T1'
for c in C:
    c['top']=topic_of(c['t0i'])
    # aggancia l'inizio della card al segmento (frase) più vicino entro 1,5 s
    near=min(S,key=lambda s:abs(s['inizio']-c['t0i']))
    if abs(near['inizio']-c['t0i'])<=1.5: c['ts']=near['inizio']
    else: c['ts']=c['t0i']
def card_html(c):
    def bolden(t,bs):
        t=html.escape(t)
        for b in sorted(set(bs),key=len,reverse=True):
            eb=html.escape(b)
            if eb in t and '<b>'+eb not in t: t=t.replace(eb,'<b>'+eb+'</b>',1)
        return t
    if c['k']=='S': return bolden(c['t'],c['b'])
    return '<ul>'+''.join('<li>'+bolden(i,c['b'])+'</li>' for i in c['items'])+'</ul>'
def kws(cs):
    out=sig(' '.join(c['txt'] for c in cs))
    for c in cs:
        for b in c['b']:
            b=b.strip(' ;.,')
            if 3<len(b)<=30 and b.lower() not in [o.lower() for o in out] and not re.fullmatch(r'[A-Z.]+',b) and all(b.lower() not in o.lower() for o in out): out.append(b[0].upper()+b[1:])
    return out[:5]
slides=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///tmp/claude-0/s/280992848614/scratchpad/lez6/b/html/slide.html');pg.wait_for_timeout(500)
    def fits(k,cs):
        pg.evaluate('d=>build(d)',{'k':'','title':TITOLI[k],'materia':MAT,'pagina':1,'kw':[],'cards':[card_html(c) for c in cs]})
        h=pg.evaluate('lay(0,22)');return sum(h)+22*(len(h)-1)<=780
    for k in E:
        cur=[]
        for c in [c for c in C if c['top']==k]:
            if cur and (len(cur)>=3 or not fits(k,cur+[c])):
                slides.append({'top':k,'cards':cur});cur=[]
            cur.append(c)
        if cur: slides.append({'top':k,'cards':cur})
    br.close()
for i,s in enumerate(slides):
    s['id']=i; s['html']=[card_html(c) for c in s['cards']]; s['kw']=kws(s['cards'])
    s['ts']=[round(to_piece(s['top'],c['ts']),2) for c in s['cards']]
json.dump(slides,open('slides.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(slides),'slide',Counter(s['top'] for s in slides))
mx=0
for s in slides:
    pass
print('card per slide',Counter(len(s['cards']) for s in slides))
