import json,re
T=json.load(open('trasc.json')); C=json.load(open('cuts.json'))
FIX=[(r"\bcapoc\b","kapok"),(r"\bcapok\b","kapok"),(r"\bCapok\b","Kapok"),(r"\blavatricia\b","lavatrice"),(r"\bsorpicciabili\b","stropicciabili"),(r"\bsorpicabilità\b","stropicciabilità"),
(r"\bigeniche\b","igieniche"),(r"\bgossipium\b","Gossypium"),(r"\bopachhe\b","opache"),(r"\bcotono\b","cotone"),(r"\bscinese\b","cinese"),(r"\bmancerazione\b","macerazione"),
(r"\bstiliatura\b","stigliatura"),(r"\bstilatura\b","stigliatura"),(r"\bcaucica\b","caustica"),(r"\banalergicità\b","anallergicità"),(r"\bstessile\b","tessile"),(r"\btelsile\b","tessile"),
(r"\bcanava\b","canapa"),(r"\bselinificata\b","lignificata"),(r"\badestrarre\b","estrarre"),(r"\bagabe\b","agave"),(r"\bceba\b","ceiba"),(r"\bzbini\b","zerbini"),(r"\bbambata\b","bambagia"),
(r"\bstrasile\b","Brasile"),(r"\btenden\b","tende"),(r"\bl'aiuta\b","la juta"),(r"\bL'aiuta\b","La juta"),(r"\baiuta\b","juta"),(r"\bIuta\b","Juta"),(r"\biuta\b","juta"),
(r"\bRamier\b","Ramiè"),(r"\bramier\b","ramiè"),(r"\bbohémiera\b","Boehmeria"),(r"\blinno\b","lino"),(r"\bdellino\b","del lino"),(r"\bDellino\b","Del lino"),(r"\bmain made\b","man-made"),(r"\bMan Made\b","man-made"),(r"\bman made\b","man-made"),
(r"\bstello\b","stelo"),(r"\bdiodorazione\b","deodorazione"),(r"\bcontrabilanciata\b","controbilanciata"),(r"\bstesso tessile\b","stesso tessile"),(r"\btessile\.","tessile.")]
def fix(s):
    for a,b in FIX: s=re.sub(a,b,s)
    return s
# time map per argument
def mapper(keep):
    acc=0;m=[]
    for a,b in keep: m.append((a,b,acc)); acc+=b-a
    return m,acc
def newt(m,t):
    for a,b,o in m:
        if t<=b: return o+max(0,min(t,b)-a) if t>=a else o
    return m[-1][2]+m[-1][1]-m[-1][0]
out={}
for k,c in C.items():
    m,tot=mapper(c['keep'])
    segs=[s for s in T if s['inizio']>=c['start']-0.3 and s['fine']<=c['end']+0.3]
    sents=[];buf=None
    for s in segs:
        txt=fix(s['testo'].strip())
        if buf is None: buf={'t0':s['inizio'],'t1':s['fine'],'x':txt}
        else: buf['t1']=s['fine']; buf['x']+=' '+txt
        if re.search(r'[.!?]["»)]?$',buf['x']):
            sents.append(buf);buf=None
    if buf: sents.append(buf)
    cards=[]
    for b in sents:
        x=re.sub(r'\s+',' ',b['x']).strip(); x=x[0].upper()+x[1:]
        cards.append({'t0':round(newt(m,b['t0']),2),'t1':round(newt(m,b['t1']),2),'testo':x})
    out[k]={'dur':round(tot,2),'cards':cards}
    print(k,round(tot,1),len(cards),'avg words',sum(len(c['testo'].split()) for c in cards)/max(1,len(cards)))
json.dump(out,open('frasi.json','w'),ensure_ascii=False,indent=0)
