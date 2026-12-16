import json,re
P=json.load(open('pptx_par.json'))
P=[x for x in P if x['s']>=0][3:]   # salta titolo, materia, docente (restano: intro)
# refusi corretti (nostre slide): (regex, sostituzione)
FIX=[(r';\.',';'),(r'\bl\'oms\b',"l'OMS"),(r'\bla fao\b','la FAO'),(r'\bl\'efsa\b',"l'EFSA"),(r'\befsa\b','EFSA'),(r'\bhaccp\b','HACCP'),(r'\bccp\b','CCP'),
 (r'\basl\b','ASL'),(r'\bIn italia\b','In Italia'),(r'\bl\'unione europea\b',"l'Unione europea"),(r'\bunione europea\b','Unione europea'),
 (r'\bdell\'haccp\b',"dell'HACCP"),(r'\bgli stati membri\b','gli Stati membri'),(r'\bLo stato italiano\b','Lo Stato italiano'),(r'\bpacchetto qualità attraverso il regolamento UE\b','pacchetto qualità attraverso il regolamento UE'),
 (r'\bl\'unione\b',"l'Unione"),(r'\bi\s+ministeri della salute\b','i ministeri della salute'),(r'\boms ovvero organizzazione mondiale\b','OMS ovvero Organizzazione mondiale'),
 (r'\bfao ovvero organizzazione delle nazioni unite\b','FAO ovvero Organizzazione delle Nazioni Unite'),(r'\bcodex alimentarius\b','Codex Alimentarius'),
 (r'alimentare osa\.','alimentare (OSA).'),(r'\(Food and Agriculture Organization of the United Nations ovvero Organizzazione delle Nazioni Unite per l\'alimentazione e l\'agricoltura;',
  '(Food and Agriculture Organization of the United Nations) ovvero Organizzazione delle Nazioni Unite per l\'alimentazione e l\'agricoltura;')]
log=[]
def fix(t):
    o=t
    for a,b in FIX: t=re.sub(a,b,t)
    if t!=o: log.append((o,t))
    return t
# unisce continuazioni dopo salto pagina: paragrafo non puntato che inizia minuscolo
Q=[]
for x in P:
    if Q and not x['bul'] and x['t'][0].islower():
        m=re.match(r'^(.*?[.;:])\s+(.*)$',x['t'])
        if m and Q[-1]['bul']:
            Q[-1]['t']+=' '+m.group(1); Q[-1]['b']+=[]
            rest=m.group(2)
            if rest: Q.append({'s':x['s'],'bul':False,'t':rest,'b':x['b']})
            continue
    Q.append(dict(x))
def sents(t):
    t=t.replace('n. ','n. ').replace('Prof. ','Prof. ').replace('D.Lgs. ','D.Lgs. ')
    parts=re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ý«"])',t)
    return [p.replace(' ',' ') for p in parts if p.strip()]
cards=[];i=0
while i<len(Q):
    x=Q[i]
    if not x['bul']:
        ss=sents(x['t'])
        for k,s in enumerate(ss): cards.append({'t':fix(s),'k':'S','b':[b for b in x['b'] if b in s]})
        i+=1
    else:
        j=i;items=[]
        while j<len(Q) and Q[j]['bul']: items.append(Q[j]);j+=1
        # raggruppa elementi in card da <=240 caratteri e <=7 voci, mai una voce spezzata
        grp=[];n=0
        for it in items:
            L=len(it['t'])
            if grp and (n+L>240 or len(grp)>=7): cards.append({'k':'L','items':[fix(g['t']) for g in grp],'b':sum([g['b'] for g in grp],[])});grp=[];n=0
            grp.append(it);n+=L
        if grp: cards.append({'k':'L','items':[fix(g['t']) for g in grp],'b':sum([g['b'] for g in grp],[])})
        i=j
for k,c in enumerate(cards):
    c['id']=k
    c['txt']=c['t'] if c['k']=='S' else ' '.join(c['items'])
json.dump(cards,open('cards.json','w'),ensure_ascii=False,indent=0)
print(len(cards),'card'); print(len(log),'correzioni')
for o,n in log[:40]:
    import difflib
    d=[w for w in difflib.ndiff(o.split(),n.split()) if w[0] in '+-']
    print(d[:6])
