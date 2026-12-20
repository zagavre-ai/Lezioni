# le 3 mappe del prof ridisegnate in vettoriale (stessa struttura, stesse parole), colori BES, costruzione ramo per ramo
import scena as S
def N(i,x,y,w,h,col,html,fs=34,up=False):return dict(i=i,x=x,y=y,w=w,h=h,col=col,html=html,fs=fs)
LI=lambda *a:'<div style="text-align:left;width:100%">'+''.join('<div style="padding:2px 0 2px 26px;position:relative"><span style="position:absolute;left:4px">•</span>%s</div>'%x for x in a)+'</div>'
MAPS={
1:dict(titolo="Che cos'è la memoria e come è stata studiata?",
 nodes=[N('m0',760,230,400,84,'pesca','LA MEMORIA',40),
  N('a1',80,400,500,120,'pagl',"meccanismo psicologico dell'attenzione"),N('a2',80,610,500,120,'pagl','una selezione degli stimoli sensoriali'),N('a3',80,820,500,120,'lilla','evitare la dispersione di energie mentali'),
  N('b1',650,400,520,160,'pagl','costituita da più memorie connesse tra loro'),N('b2',650,650,520,280,'menta',LI('memoria sensoriale','memoria a breve termine','memoria a lungo termine','memoria prospettica')),
  N('cl',1240,400,600,90,None,'è stata studiata in forma sperimentale da'),
  N('c1',1240,580,280,70,'pagl','Ebbinghaus'),N('c2',1560,580,280,70,'pagl','Bartlett'),
  N('c1d',1240,740,280,200,'lilla',"dopo l'apprendimento la memoria decade e poi si stabilizza"),N('c2d',1560,740,280,200,'lilla','memorizziamo adattando i materiali a schemi mentali')],
 edges=[('m0','a1','si avvale del'),('a1','a2','che compie'),('a2','a3','allo scopo di'),('m0','b1','è'),('b1','b2',None),('m0','cl',None),('cl','c1',None),('cl','c2',None),('c1','c1d',None),('c2','c2d',None)],
 groups=[['m0'],['a1'],['a2'],['a3'],['b1','b2'],['cl','c1','c1d'],['c2','c2d']]),
2:dict(titolo="Perché dimentichiamo e come possiamo ricordare meglio?",
 nodes=[N('o0',80,240,420,84,'pesca","L\'OBLIO'.replace('",','') if False else 'pesca',"L'OBLIO",40),
  N('o1',80,424,420,100,'pagl','un fenomeno fisiologico'),N('o2',80,624,420,130,'lilla','fare spazio a nuove conoscenze'),
  N('s0',820,240,1000,84,'pesca','LE STRATEGIE DI MEMORIZZAZIONE',40),
  N('s1',600,430,340,250,'lilla',LI('facilitare la memorizzazione','consolidare i ricordi')),
  N('s2',980,430,520,470,'menta',LI("l'interesse del soggetto per i materiali",'il collegamento con le conoscenze pregresse','il grado di attivazione emotiva del soggetto','il modo in cui i materiali sono presentati')),
  N('s3',1540,430,320,300,'pagl',LI('criteri di organizzazione dei materiali','ausili mnemonici'))],
 edges=[('o0','o1','è'),('o1','o2','che permette di'),('s0','s1','permettono di'),('s0','s2','dipendono da'),('s0','s3','possono essere')],
 groups=[['o0'],['o1'],['o2'],['s0','s1'],['s2'],['s3']]),
3:dict(titolo="Che cosa sono le disfunzioni della memoria?",
 nodes=[N('m0',560,240,800,84,'pesca','LE DISFUNZIONI DELLA MEMORIA',40),N('d1',560,420,800,90,'pagl','perdite di memoria parziali o totali'),
  N('d2',760,600,400,90,'pagl',"l'amnesia"),N('d3',260,800,600,140,'menta',LI('cause organiche','cause psichiche')),N('d4',1000,800,640,140,'lilla','il sintomo principale della demenza di Alzheimer')],
 edges=[('m0','d1','sono'),('d1','d2','come'),('d2','d3','che può avere'),('d2','d4','che è')],
 groups=[['m0'],['d1'],['d2'],['d3'],['d4']]),
}
def spec(n,st,hold=4.0,full=False):
    """st: [(a,b)] uno per frase: 0=titolo(domanda) poi uno per gruppo. full=True: mappa intera subito (per PDF/mappa finale)"""
    M=MAPS[n];nd={x['i']:x for x in M['nodes']};els=[];tt={}
    T0=lambda a:0.0 if full else a
    for gi,g in enumerate(M['groups']):
        a,b=st[gi+1];m=len(g)
        for j,i in enumerate(g):
            s=a+j*(b-a)/m;e=a+(j+1)*(b-a)/m;tt[i]=(s,e)
    for i,x in nd.items():
        s,e=tt[i]
        if x['col'] is None: els.append(S.text(x['x'],x['y'],x['w'],x['html'],T0(s),fs=x['fs'],al='center',st='height:%dpx;display:flex;align-items:center;justify-content:center'%x['h']))
        else: els.append(S.box(i,x['x'],x['y'],x['w'],x['h'],x['col'],x['html'],T0(s),fs=x['fs'],lit=[] if full else [(s,e)],cls='bigtxt' if x['fs']>34 else ''))
    for (a,b,lab) in M['edges']:
        A,B=nd[a],nd[b];ax=A['x']+A['w']//2;ay=A['y']+A['h'];bx=B['x']+B['w']//2;by=B['y']
        if abs(ax-bx)<4: pts=[[ax,ay+4],[bx,by-4]]
        else:
            my=ay+22;pts=[[ax,ay+4],[ax,my],[bx,my],[bx,by-4]]
        els.append(S.arrow(pts,T0(tt[b][0]),.5))
        if lab:els.append(S.text(bx-190,by-52,380,lab,T0(tt[b][0]+.1),fs=34,al='center',st='background:#fff;padding:0 6px;font-weight:500'))
    # titolo: domanda del prof (scritta da noi con le sue parole) compare a inizio frase 0
    return dict(dur=(st[-1][1]+hold),els=els,title=M['titolo'],legend=True,page='')
