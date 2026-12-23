import json,re,math,sys
exec(open('piano.py').read().split("if __name__")[0])
S=json.load(open('sents.json'));SP={int(k):v for k,v in json.load(open('sent_page.json')).items()}
PI={int(k):v for k,v in json.load(open('page_imgs.json')).items()}
MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
TERMS=["robe volante","pieghe Watteau","panier","pièce d'estomac","échelles de rubans","engageantes","habit à la française","giustacuore","sottomarsina","marsina","culottes","jabots","lattughe","tricorno","Ramilies","parrucca a nodo","parrucca a sacco","parrucca da campagna","Rococò","rocaille","chinoiseries","cicisbeo","robe à la française","carcassa","sellino","pouf","frac","redingote","robe à la polonaise","robe à l'anglaise","chemise à la reine","caraco","bauta","tabarro","soggolo","larva","andrienne","andrié","velada","camisiola","bragoni","catogan","sans-culottes","carmagnola","gilet","pantalon","berretto frigio","Incredibili","Meravigliose","Spencer","Consolato","Direttorio","canezou","battilocchio","cotus","pelerle","zendado","petterle","indiane","Neoclassicismo","Reggenza","fichu","veste patrizia","panciotto"]
FIX=[("tutta la maestosità de robe","tutta la maestosità della robe"),("una cravatte in","una cravatta in"),("a tempo , definite","a terra, definite"),("a tempo, definite","a terra, definite"),("scendono dalle spalle a tempo","scendono dalle spalle a terra")]
def clean(t):
    t=t.strip()
    for a,b in FIX: t=t.replace(a,b)
    t=re.sub(r'\s+([,.;:])',r'\1',t)
    if t[-1] in ';:': t=t[:-1]+'.'
    return t[0].upper()+t[1:]
def html(t):
    h=t.replace('&','&amp;').replace('<','&lt;')
    for w in sorted(TERMS,key=len,reverse=True):
        h=re.sub(r'(?<![\w>])('+re.escape(w)+r')(?![\w<])',r'<b>\1</b>',h,flags=re.I)
    return h
def terms_in(t):
    out=[]
    for w in sorted(TERMS,key=len,reverse=True):
        if re.search(r'(?<!\w)'+re.escape(w)+r'(?!\w)',t,flags=re.I) and not any(w.lower() in o.lower() for o in out): out.append(w[0].upper()+w[1:] if w[0].islower() and ' ' not in w else w)
    return out
def est(t,wide): 
    cpl=(1380-66)/21 if wide else (880-66)/21
    return math.ceil(len(t)/cpl)*60+44
cards=[]   # tempo nuovo (assoluto), testo, pagina, indice
for o in S:
    if o['seg'] is None or o['sc']<0.2 or o['i']==0: continue
    tn=newt(o['t0']);
    if tn is None: continue
    cards.append({'i':o['i'],'t':tn,'text':clean(o['testo']),'page':SP[o['i']]})
cards.sort(key=lambda c:c['t'])
# tempi minimi: almeno 1,2 s tra due card
for a,b in zip(cards[:-1],cards[1:]):
    if b['t']-a['t']<1.2: b['t']=a['t']+1.2
def slides_for(piece):
    a,b=piece['a'],piece['b']
    cs=[c for c in cards if a-1e-6<=c['t']<b-0.5]
    groups=[]
    for c in cs:
        if groups and groups[-1][-1]['page']==c['page'] and len(groups[-1])<3: groups[-1].append(c)
        else: groups.append([c])
    # overflow: spezza
    out=[]
    shown=slides_for.shown
    for g in groups:
        pg=g[0]['page']; imgs=[im for im in PI.get(pg,[]) if shown.get(im['nome'],TOPIC)==TOPIC]
        # immagini delle pagine di sole immagini (7,9,10,15,18,27) attaccate alla pagina successiva se non c'è finestra
        wide=not imgs
        while len(g)>0:
            n=1
            while n<len(g) and sum(est(c['text'],wide) for c in g[:n+1])+18*n<=900: n+=1
            sub=g[:n]; g=g[n:]
            out.append({'cards':sub,'page':pg,'imgs':imgs})
            for im in imgs: shown[im['nome']]=TOPIC
            if len(g)==0: break
            imgs=[im for im in PI.get(pg,[]) if shown.get(im['nome'],TOPIC)==TOPIC];wide=not imgs
    return out
slides_for.shown={}
TOPIC=0
shown_f={}
def pezzo_scene(pi,kicker):
    p=out[pi];a,b=p['a'],p['b']
    sl=slides_for(p)
    # numeri di pagina progressivi
    slides=[]
    for k,s in enumerate(sl):
        t0=s['cards'][0]['t']-a-0.25
        if k==0: t0=0.0
        slides.append({'t0':max(0,t0),'cards':[{'t':c['t']-a,'html':html(c['text']),'text':c['text']} for c in s['cards']],'imgs':s['imgs'],'page':0,
                       'kw':terms_in(' '.join(c['text'] for c in s['cards']))[:5],'mode':'cards'})
    # interludi: pagine di sole immagini tra due slide
    ext=[]
    for k in range(len(sl)-1):
        pa,pb=sl[k]['page'],sl[k+1]['page']
        for q in range(pa+1,pb):
            if PI.get(q) and not any(c['page']==q for c in cards):
                last=sl[k]['cards'][-1]; words=len(last['text'].split())
                x0=last['t']-a+words/2.5+0.8; x1=sl[k+1]['cards'][0]['t']-a-0.5
                imgs=[im for im in PI[q] if shown_f.get(im['nome'],TOPIC)==TOPIC]
                if x1-x0>=7 and imgs:
                    for im in imgs: shown_f[im['nome']]=TOPIC
                    ext.append((k,{'t0':x0,'cards':[],'imgs':imgs,'page':q,'kw':[],'mode':'figure'}))
    for k,f in sorted(ext,key=lambda z:-z[0]): slides.insert(k+1,f)
    for k,s in enumerate(slides):
        s['t1']=(slides[k+1]['t0']+0.4) if k+1<len(slides) else (b-a)
    # i card dell'ultima slide non oltre la fine
    return {'kicker':kicker,'materia':MAT,'slides':slides,'dur':b-a}
if __name__=='__main__':
    TITLES={1:'Il Settecento: contesto e Reggenza',2:'Rococò',3:'Neoclassicismo e costume veneziano',4:'Rivoluzione francese e Direttorio',5:'Età napoleonica e moda moderna'}
    topic_of={0:1,1:1,2:1,3:2,4:2,5:3,6:3,7:3,8:4,9:4,10:5,11:5}
    sc={}
    for pi in range(len(out)):
        TOPIC=topic_of[pi]; globals()['TOPIC']=TOPIC; slides_for.shown=shown_f
        sc[pi]=pezzo_scene(pi,TITLES[topic_of[pi]])
        d=sc[pi]; n=sum(len(s['cards']) for s in d['slides'])
        gaps=[]
        for s in d['slides']:
            ts=[c['t'] for c in s['cards']]
        print(pi,'dur',round(d['dur']),'slide',len(d['slides']),'card',n,'img',sum(len(s['imgs']) for s in d['slides']))
    json.dump(sc,open('scene_prof.json','w'),ensure_ascii=False)
