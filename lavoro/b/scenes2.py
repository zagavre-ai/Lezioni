from scenes import *
GLOSS=[("Skentis, o shendit","Il gonnellino maschile di lino.","skentis"),("Kalasiris","La veste di lino, fasciante nell'Antico Regno.","kalasiris"),("Hosokh","L'ampio collare pettorale di perle.","hosokh"),("Menat","Il contrappeso del collare, sul retro.","menat"),("Klaft","Il copricapo di lino che scende sulle spalle.","klaft"),("Nemes","Il klaft in tessuto pregiato a righe gialle e blu.","nemes"),("Ureo, o uraeus","La testa di cobra sulle corone.","ureo"),("Udjat","L'occhio di Horus, amuleto di salute.","udjat"),("Khol","La sostanza scura che allunga gli occhi.","khol"),("Natron","Sostanza a base di carbonato di sodio per il lavaggio.","natron")]
def scene_gloss(br):
    v=V('GL'); lead=1.7; total=lead+v['dur']+2.0
    ts=[];after=0
    for g in GLOSS:
        t=tkey(v,g[2],after=after,default=after+1.2); ts.append(t); after=t+0.4
    items=[]
    for i,g in enumerate(GLOSS):
        col=i%2; row=i//2
        on=lead+ts[i]-0.2; off=(lead+ts[i+1]-0.2) if i+1<len(ts) else lead+v['dur']
        items.append({'t':g[0],'d':g[1],'x':80+col*920,'y':230+row*160,'w':880,'h':146,'show':on-0.1,'on':on,'off':off})
    d={'kind':'gloss','label':'Glossario','title':'Le parole da ricordare','items':items,'t0':0.2}
    return run_scene(br,'tpl_dark.html',d,[],total,'gloss',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'0x0B1530',full=True),total
def scene_rf(br):
    v=V('RF'); lead=1.7; total=lead+v['dur']+2.0
    keys=['uno','due','tre','quattro','cinque','sei','sette']; ts=[];after=0.3
    for i,k in enumerate(keys):
        t=tkey(v,k,after=after,default=after+2); ts.append(t); after=t+0.5
    lay=lines_layout(TOPICS,y0=240,fs=44)
    items=[]
    for i,(x,y,w,h) in enumerate(lay):
        on=lead+ts[i]-0.2; off=(lead+ts[i+1]-0.2) if i<6 else lead+v['dur']
        items.append({'x':x,'y':y,'w':w,'html':TOPICS[i],'show':0.5+i*0.12,'on':on,'off':off})
    d={'kind':'lines','label':'Ripasso finale','title':'Che cosa abbiamo visto','items':items,'fs':44,'t0':0.2}
    return run_scene(br,'tpl_dark.html',d,[],total,'rf',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'0x0B1530',full=True),total
SPCAP={1:["L'Egitto: dono del Nilo","La società: una piramide","I colori e il lino"],2:["Perizoma e skentis","Kalasiris del Nuovo Regno","Visir, sacerdoti, soldati"],3:["Antico Regno: kalasiris fasciante","Nuovo Regno: doppia veste","Maniche a pipistrello"],4:["Tab-tebs e hosokh","Corone e scettri","Natron, suabu, khol"],5:["Il trono di Tutankhamon","Il sovrano e la regina","L'abito dice il ruolo"]}
def scene_sp(br,k):
    v=V(f'SP{k}'); lead=1.7; total=lead+v['dur']+1.4
    mp=f'{W}/s/map{k}_final.png'
    imgs=[{'src':mp,'x':60,'y':190,'w':1100,'h':620}]
    ai=img(APP[k]['imgs'][0]); imgs.append({'src':ai,'x':60,'y':830,'w':0,'h':0})
    imgs=imgs[:1]
    caps=[];y=230;n=len(SPCAP[k])
    for i,c in enumerate(SPCAP[k]):
        on=lead+(i+0.5)*v['dur']/n-0.5*v['dur']/n; off=lead+(i+1)*v['dur']/n
        h=est_h(c,660,40); caps.append({'html':c,'x':1220,'y':y,'w':640,'show':0.6+i*0.15,'on':on,'off':off}); y+=h+26
    imgs.append({'src':ai,'x':1220,'y':y+10,'w':640,'h':max(200,980-y-10)})
    d={'kicker':'Ripasso della Parte precedente','title':TOPICS[k-1],'foot':'','imgs':imgs,'caps':caps,'dur':total}
    return run_scene(br,'tpl_appr.html',d,[],total,f'sp{k}',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'white',full=True),total
def scene_task_intro(br):
    d={'kind':'title','label':'Per te','title':'Compiti','t0':0.3}; total=3.5
    return run_scene(br,'tpl_dark.html',d,[],total,'compiti_intro',[(SU+'/titolo.wav',0.2,-3)],'0x0B1530',full=True),total
def scene_tasks(br):
    C=[x['testo'] for x in json.load(open(W+'/compiti.json'))['esercizi']]+["Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."]
    v=V('COMPITI'); lead=1.7; total=lead+v['dur']+2.5
    ts=[];after=0
    for i in range(5):
        t=tkey(v,'compito',after=after,default=after+3); ts.append(t); after=t+0.6
    ts.append(tkey(v,'svolgi',after=after,default=v['dur']-4))
    y=175;items=[]
    for i,c in enumerate(C):
        h=est_h(c,1760-84,36,pad=34)
        on=lead+ts[i]-0.2; off=(lead+ts[i+1]-0.2) if i<5 else lead+v['dur']
        items.append({'x':80,'y':y,'w':1760,'html':c,'show':0.6+i*0.12,'on':on,'off':off}); y+=h+14
    d={'kind':'lines','label':'Compiti','title':'Svolgi i compiti','items':items,'fs':36,'t0':0.2}
    assert y<1060,y
    return run_scene(br,'tpl_dark.html',d,[],total,'tasks',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'0x0B1530',full=True),total
