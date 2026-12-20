import sys;sys.path.insert(0,'/home/user/w/lib')
from inserts import *
COL={'root':((255,217,194),(232,116,59),'Concetto centrale'),'kw':((255,248,214),(217,179,0),'Parole chiave'),
     'ex':((207,242,222),(47,166,106),'Esempi e opere'),'dt':((207,232,250),(46,139,208),'Date e sequenze'),'cq':((227,214,247),(138,92,208),'Conseguenze')}
# (id,parent,edge label,text,kind)
MAPS={
1:('Che cosa sono le norme sociali?',[
 ('r',None,'','Le norme sociali','root'),
 ('a','r','sono','regole esplicite o implicite che prescrivono come comportarsi in determinate situazioni della vita collettiva','kw'),
 ('b','r','sono classificate in','stateways','kw'),('c','r','','mores','kw'),('d','r','','folkways','kw'),
 ('b1','b','cioè','leggi e regolamenti emanati dallo Stato','ex'),('c1','c','cioè','norme tramandate oralmente con forte valore morale','ex'),('d1','d','cioè','norme tramandate oralmente prive di valore morale','ex')]),
2:('Che cosa sono le istituzioni?',[
 ('r',None,'','Le istituzioni','root'),
 ('a','r','sono','insiemi di norme sociali coordinate tra loro che regolano un certo ambito di vita','kw'),
 ('b','r','stabiliscono','status e ruoli','kw'),('c','r','possono','cambiare nel tempo','kw'),
 ('d','r','presentano','funzioni manifeste','kw'),('e','r','','funzioni latenti','kw')]),
3:('Quali sono le caratteristiche delle organizzazioni sociali?',[
 ('r',None,'','Le organizzazioni','root'),
 ('a','r','sono','insiemi di persone che perseguono determinati obiettivi sociali','kw'),
 ('b','r','si fondano su','una struttura burocratica','kw')]),
4:('Che cos\'è la devianza?',[
 ('r',None,'','Il concetto di devianza','root'),
 ('a','r','indica','i comportamenti che si discostano dalle norme e dalle leggi di una certa società','kw'),
 ('b','r','è','relativo','kw'),('c','r','è legato a','variabili di natura sociale','kw'),
 ('a1','a','i quali rappresentano','il rifiuto delle convenzioni sociali','ex'),('a2','a','','la violazione delle leggi dello Stato','ex')]),
5:('Quali sono le principali teorie sociologiche sulla devianza?',[
 ('a',None,'','La Scuola di Chicago','root'),('b',None,'','Robert Merton','root'),('c',None,'','La teoria dell\'etichettamento','root'),
 ('a1','a','afferma che','la devianza è il prodotto di una subcultura','kw'),
 ('b1','b','sostiene che','la devianza è frutto del divario tra scopi desiderabili e mezzi disponibili per conseguirli','kw'),
 ('c1','c','afferma che','la devianza è una condizione generata dalla stigmatizzazione','kw')]),
6:('Che cos\'è il controllo sociale?',[
 ('r',None,'','Il controllo sociale','root'),
 ('a','r','è','il mezzo tramite il quale si inducono le persone a rispettare le regole','kw'),
 ('b','r','può servirsi di','strumenti esteriori o interiori','kw'),
 ('c','r','raggiunge il massimo livello','all\'interno delle istituzioni totali','kw')]),
}
FS={'root':40,'kw':34,'ex':34,'dt':34,'cq':34}
def boxsize(text,kind,maxw):
    f=FX(FS[kind]) if kind in('root',) else (FB(FS[kind]) if kind=='kw' else FM(FS[kind]))
    lines=[' '.join(x for x,_ in l) for l in wrap([(x,False) for x in text.split()],lambda b:f,maxw)]
    w=int(max(f.getlength(l) for l in lines))+48;h=len(lines)*(FS[kind]+10)+36
    return lines,w,h,f
def layout(nodes,maxw,wd=None,gapx=34,top=300,gapy=104):
    N={n[0]:dict(id=n[0],par=n[1],lab=n[2],text=n[3],kind=n[4],kids=[]) for n in nodes}
    for k,v in N.items():
        if v['par']:N[v['par']]['kids'].append(k)
        v['lines'],v['w'],v['h'],v['f']=boxsize(v['text'],v['kind'],(wd if (wd and v['par'] and N[v['par']]['par'] is None and not v['kids']) else maxw) if len(v['text'])>40 else 330)
    roots=[k for k,v in N.items() if not v['par']]
    def sw(k):
        v=N[k];c=sum(sw(x) for x in v['kids'])+gapx*max(0,len(v['kids'])-1)
        v['sw']=max(v['w'],c);return v['sw']
    tot=sum(sw(r) for r in roots)+gapx*(len(roots)-1)
    def place(k,x0,y):
        v=N[k];v['y']=y;cx=x0
        c=sum(N[x]['sw'] for x in v['kids'])+gapx*max(0,len(v['kids'])-1)
        v['cx']=x0+v['sw']/2
        cx=x0+(v['sw']-c)/2
        for x in v['kids']:
            place(x,cx,y+0);cx+=N[x]['sw']+gapx
    # level heights
    def depth(k):return 0 if not N[k]['par'] else depth(N[k]['par'])+1
    for k in N:N[k]['d']=depth(k)
    x=(1920-tot)/2
    for r in roots:place(r,x,0);x+=N[r]['sw']+gapx
    ys={};y=top
    for d in range(max(v['d'] for v in N.values())+1):
        ys[d]=y;y+=max(v['h'] for v in N.values() if v['d']==d)+gapy
    for v in N.values():v['y']=ys[v['d']]
    return N,tot,y-gapy
def fit(nodes):
    for mw in (600,540,480,430,390,350,320,290):
        for wd in (560,500,440,390,340):
            N,tot,bot=layout(nodes,mw,wd)
            if tot<=1780 and bot<=985:return N,mw
    return N,mw
def draw_node(v,active):
    fill,edge,_=COL[v['kind']]
    pad=20;im=Image.new('RGBA',(v['w']+pad*2,v['h']+pad*2),(0,0,0,0));d=ImageDraw.Draw(im)
    fc=YEL if active else fill
    d.rounded_rectangle((pad,pad,pad+v['w'],pad+v['h']),16,fill=fc,outline=NAVY if active else edge,width=7 if active else 6)
    for i,l in enumerate(v['lines']):
        d.text((pad+v['w']/2-v['f'].getlength(l)/2,pad+18+i*(FS[v['kind']]+10)),l,font=v['f'],fill=NAVY)
    return im
def connector(N,v):
    p=N[v['par']];x0,y0=p['cx'],p['y']+p['h'];x1,y1=v['cx'],v['y']
    ym=y0+46;x_min=min(x0,x1)-6;x_max=max(x0,x1)+6
    pad=10;box=(int(x_min-pad-160),int(y0-pad),int(x_max+pad+160),int(y1+pad))
    im=Image.new('RGBA',(box[2]-box[0],box[3]-box[1]),(0,0,0,0));d=ImageDraw.Draw(im)
    o=lambda x,y:(x-box[0],y-box[1])
    d.line([o(x0,y0),o(x0,ym),o(x1,ym),o(x1,y1-10)],fill=NAVY,width=4,joint='curve')
    d.polygon([o(x1-12,y1-18),o(x1+12,y1-18),o(x1,y1-2)],fill=NAVY)
    if v['lab']:
        f=FM(34);w=f.getlength(v['lab']);d.rectangle((*o(x1-w/2-8,ym+4),*o(x1+w/2+8,ym+46)),fill=(255,255,255,255));d.text(o(x1-w/2,ym+6),v['lab'],font=f,fill=NAVY)
    return im,box
def piece_mappa(n,nome):
    q,nodes=MAPS[n];N,mw=fit(nodes);vt=VT('A%d_MAPPA'%n);t0=1.0
    def dfs(k):return [k]+[y for c in N[k]['kids'] for y in dfs(c)]
    order=[y for r in [x[0] for x in nodes if not x[1]] for y in dfs(r)];cur=len(tokens(q))  # skip the question
    ti={};
    for k in order:
        v=N[k];i=vt.find(v['text'],cur);ti[k]=t0+vt.t(i);cur=i+1
        if v['lab']:ti[k]=min(ti[k],t0+vt.t(max(0,i-len(tokens(v['lab'])))))
    ks=sorted(order,key=lambda k:ti[k]);hold=4.0
    voice_end=t0+vt.dur;dur=voice_end+0.6+hold
    base=frame_white('Mappa · %s'%nome,None,0,None,prof=False)
    d=ImageDraw.Draw(base);d.text((80,200),q,font=BR(52),fill=NAVY);d.rounded_rectangle((80,276,165,282),3,fill=BLUE)
    used=sorted({v['kind'] for v in N.values()},key=lambda k:list(COL).index(k))
    items=[(COL[k][0],COL[k][1],COL[k][2]) for k in used];wt=[56+int(FM(24).getlength(l)) +30 for _,_,l in items]
    x=1840-sum(wt)
    for (fl,ed,lab),w in zip(items,wt):
        d.rounded_rectangle((x,152,x+34,180),6,fill=fl,outline=ed,width=3);d.text((x+46,150),lab,font=FM(24),fill=NAVY);x+=w
    sp=[]
    for j,k in enumerate(ks):
        v=N[k];t=ti[k];nx=ti[ks[j+1]] if j+1<len(ks) else voice_end
        a=draw_node(v,True);b=draw_node(v,False)
        if v['par']:
            c,box=connector(N,v);sp.append(Sprite(c,box[0],box[1],t,din=.3,anim=None))
        sp.append(Sprite(a,v['cx']-a.width/2,v['y']-20,t+(.25 if v['par'] else 0),din=.3,variants=[(t,a),(nx,b)]))
    out=WK+'ins/M%d.mp4'%n;render_scene(out,dur,sp,'white',base=base)
    return Piece('M%d'%n,dur,out,mix(dur,[(t0,vfade(vt.a),1.0),(voice_end+0.1,jingle('repaso'),0.5)]),'mappa')
def piece_mappa_finale():
    vt=VT('G_MAPPE_FINALE');t0=0.8
    roots=['Le norme sociali','Le istituzioni','Le organizzazioni','Il concetto di devianza','Le teorie sulla devianza','Il controllo sociale']
    nodes=[('r',None,'','Norme, istituzioni, devianze e controllo','root')]+[('k%d'%i,'r','',t,'kw') for i,t in enumerate(roots)]
    N,mw=fit(nodes)
    ts=t0+vt.dur+0.6;step=1.0;dur=ts+step*6+1.0
    base=frame_white('Mappa finale della lezione',None,0,None,prof=False);d=ImageDraw.Draw(base)
    d.text((80,200),'Mappa finale',font=BR(60),fill=NAVY);d.rounded_rectangle((80,285,165,291),3,fill=BLUE)
    sp=[Sprite(draw_node(N['r'],False),N['r']['cx']-draw_node(N['r'],False).width/2,N['r']['y']-20,.4)]
    for i in range(6):
        v=N['k%d'%i];c,box=connector(N,v);t=ts+i*step
        sp.append(Sprite(c,box[0],box[1],t,din=.3,anim=None));a=draw_node(v,False);sp.append(Sprite(a,v['cx']-a.width/2,v['y']-20,t+.2,din=.3))
    end=ts+6*step
    # hold with jingle to avoid silence
    dur=end+4.0
    out=WK+'ins/MF.mp4';render_scene(out,dur,sp,'white',base=base)
    return Piece('MF',dur,out,mix(dur,[(t0,vfade(vt.a),1.0),(ts-0.4,jingle('repaso'),0.6),(end-0.3,jingle('finale'),0.5)]),'mappa_finale')
