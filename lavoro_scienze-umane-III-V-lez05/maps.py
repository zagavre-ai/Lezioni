from anim import *
COL={'c':('#FFDCC6','#C2410C'),'d':('#DCEEFB','#1D4ED8'),'k':('#FFF3BF','#A16207'),'e':('#DDF3E4','#15803D'),'s':('#EBE3F7','#6D28D9')}
# nodo: id:(testo,tipo,cx,cy,w,h,font,anchor)
# bordi: (genitore,[figli],etichetta_gruppo, {figlio:etichetta})
MAPS={
'MAP1':dict(titolo="Che cos’è l’antropologia della parentela?",foot=1,nodes={
 'r':("L’ANTROPOLOGIA DELLA PARENTELA",'c',960,200,1000,100,'bri46',"l'antropologia della parentela"),
 'a':("un’area di studio dell’antropologia",'k',470,430,600,150,'f40',"un'area di studio"),
 'b':("le relazioni di parentela",'k',1140,430,600,130,'f40',"studia le relazioni"),
 'c':("un fenomeno universale",'k',1140,650,560,110,'f40',"che sono un fenomeno"),
 'x':("assume forme differenti a seconda del contesto",'d',640,920,470,170,'f36',"assume forme"),
 'y':("è legato a fattori biologici",'d',1140,920,470,170,'f36',"legato a fattori"),
 'z':("è caratterizzato da aspetti simbolici e culturali",'d',1640,920,470,170,'f36',"caratterizzato da aspetti")},
 edges=[('r',['a','b'],None,{'a':'è','b':'studia'}),('b',['c'],None,{'c':'che sono'}),('c',['x','y','z'],'il quale',{})]),
'MAP2':dict(titolo="Quali sono le principali relazioni di parentela?",nodes={
 'r':("LE RELAZIONI DI PARENTELA",'c',960,200,900,100,'bri46',"le relazioni di parentela si fondano"),
 'a':("discendenza",'k',380,420,420,100,'f40b',"discendenza"),
 'b':("collateralità",'k',960,420,420,100,'f40b',"collateralità"),
 'c':("affinità",'k',1540,420,420,100,'f40b',"affinità"),
 'ad':("il vincolo stabilito con la filiazione",'d',380,650,520,190,'f36',"il vincolo stabilito con la filiazione"),
 'bd':("la relazione tra individui che condividono almeno un antenato comune",'d',960,660,540,250,'f36',"la relazione tra individui"),
 'cd':("il vincolo stabilito attraverso il matrimonio",'d',1540,650,520,190,'f36',"il vincolo stabilito attraverso"),
 'u':("unilineare",'e',200,950,330,100,'f36',"unilineare"),
 'bi':("bilineare o doppia",'e',590,950,360,100,'f36',"bilineare"),
 'i':("indifferenziata",'e',960,950,360,100,'f36',"indifferenziata")},
 edges=[('r',['a','b','c'],'si fondano su',{}),('a',['ad'],None,{'ad':'cioè'}),('b',['bd'],None,{'bd':'cioè'}),('c',['cd'],None,{'cd':'cioè'}),('ad',['u','bi','i'],'che può essere',{})]),
'MAP3':dict(titolo="Quali sono le principali forme di matrimonio?",nodes={
 'r':("LE PRINCIPALI FORME DI MATRIMONIO",'c',960,200,1100,100,'bri46',"le principali forme di matrimonio"),
 'a':("endogamia",'k',200,410,270,90,'f36b',"endogamia"),
 'b':("esogamia",'k',488,410,270,90,'f36b',"esogamia"),
 'c':("monogamia",'k',776,410,270,90,'f36b',"monogamia"),
 'd':("poligamia",'k',1064,410,270,90,'f36b',"poligamia"),
 'e':("una funzione di scambio sociale",'k',1380,420,300,170,'f36b',"funzione di scambio sociale"),
 'f':("una funzione di scambio economico",'k',1730,420,300,170,'f36b',"funzione di scambio economico"),
 'ad':("l’unione tra persone dello stesso gruppo parentale o sociale",'d',200,780,270,330,'f34',"l'unione tra persone dello stesso gruppo"),
 'bd':("l’unione tra persone di gruppi sociali diversi",'d',488,780,270,330,'f34',"l'unione tra persone di gruppi"),
 'cd':("l’unione con un solo partner",'d',776,780,270,330,'f34',"l'unione con un solo partner"),
 'dd':("l’unione con più partner",'d',1064,780,270,330,'f34',"l'unione con piu partner"),
 'ed':("stabilire alleanze e relazioni pacifiche",'s',1380,780,300,330,'f34',"stabilire alleanze"),
 'fd':("trasferire beni da una famiglia all’altra",'s',1730,780,300,330,'f34',"trasferire beni")},
 edges=[('r',['a','b','c','d'],'sono',{'a':None}),('r',['e','f'],'rivestono',{}),('a',['ad'],None,{'ad':'cioè'}),('b',['bd'],None,{'bd':'cioè'}),('c',['cd'],None,{'cd':'cioè'}),('d',['dd'],None,{'dd':'cioè'}),('e',['ed'],None,{'ed':'con lo scopo di'}),('f',['fd'],None,{'fd':'con lo scopo di'})]),
'MAP4':dict(titolo="In che modo l’antropologia interpreta il concetto di “genere”?",nodes={
 'r':("IL GENERE",'c',960,200,600,100,'bri46',"il genere si distingue"),
 'a':("il sesso",'k',470,430,520,110,'f40b',"dal sesso"),
 'b':("l’insieme dei ruoli sociali e dei modelli di comportamento attribuiti a uomini e donne",'k',1370,440,780,210,'f38b',"il genere e l'insieme dei ruoli"),
 'ad':("l’insieme delle caratteristiche fisiche e biologiche che distinguono i maschi dalle femmine",'d',470,760,640,230,'f36',"le caratteristiche fisiche"),
 'x':("varia a seconda dell’epoca e del contesto",'d',1130,840,480,200,'f36',"varia a seconda"),
 'y':("dipende dall’educazione",'d',1670,840,420,200,'f36',"dipende dall'educazione")},
 edges=[('r',['a','b'],None,{'a':'si distingue da','b':'è'}),('a',['ad'],None,{'ad':'cioè'}),('b',['x','y'],'il quale',{})]),
}
def fnt(code):
    k=code
    if k.startswith('bri'): return font(BRI,int(k[3:]))
    b=k.endswith('b');n=int(k[1:-1] if b else k[1:]);return font(FB if b else FM,n)
def rect(n): 
    _,_,cx,cy,w,h,_,_=n;return (cx-w/2,cy-h/2,cx+w/2,cy+h/2)
def draw_box(im,d,n):
    t,k,cx,cy,w,h,fc,_=n;f=fnt(fc);bgc,bd=COL[k]
    x0,y0,x1,y1=rect(n)
    rr(d,(x0,y0,x1,y1),16 if k!='c' else 20,fill=bgc,outline=bd,width=5 if k=='c' else 4)
    fb=f;lines=wrap([(t,False)],w-40,f,f);lh=int(f.size/S*1.28)
    y=cy-len(lines)*lh/2
    for ln in lines:
        s=' '.join(x[0] for x in ln);txt(d,(cx,y),s,f,BLU,anchor='ma');y+=lh
def arrow(d,x,y,col=BLU):
    d.polygon([((x-13)*S,(y-26)*S),((x+13)*S,(y-26)*S),(x*S,(y+1)*S)],fill=col)
def seg(d,p,q,w=5): d.line((p[0]*S,p[1]*S,q[0]*S,q[1]*S),fill=BLU,width=int(w*S))
def edge_layers(M):
    """per ogni arco-figlio: layer RGBA con stelo+bus+discesa+etichette. ritorna dict figlio->(layerRGBA)"""
    N=M['nodes'];res={}
    for par,kids,glab,klab in M['edges']:
        P=N[par];px=P[2];pb=P[3]+P[5]/2
        tops=[N[k][3]-N[k][5]/2 for k in kids];busy=(pb+(30 if (glab and abs(sum(N[k][2] for k in kids)/len(kids)-px)>40) else 0)+min(tops))/2 if len(kids)>1 or abs(N[kids[0]][2]-px)>2 else None
        if len(kids)==1 and abs(N[kids[0]][2]-px)<=2: busy=None
        ys=pb
        for i,k in enumerate(kids):
            im,d=newlayer();C=N[k];cx=C[2];ct=C[3]-C[5]/2
            lab=klab.get(k) if klab else None
            if lab is None and glab and len(kids)>=1 and not (klab and k in klab): lab=None
            if busy is None:
                seg(d,(px,pb),(cx,ct-24));arrow(d,cx,ct)
                if lab: 
                    f=font(FM,34);w_=tw(lab,f)+24;my=(pb+ct)/2
                    rr(d,(cx-w_/2,my-26,cx+w_/2,my+26),8,fill='white');txt(d,(cx,my-20),lab,f,BLU,anchor='ma')
            else:
                xs=[N[kk][2] for kk in kids]
                sx=sum(xs)/len(xs) if len(kids)>1 else px
                if abs(sx-px)>40 and glab:
                    ytop=pb+30;seg(d,(px,pb),(px,ytop));seg(d,(px,ytop),(sx,ytop));seg(d,(sx,ytop),(sx,busy));ya=ytop
                else:
                    sx=px;seg(d,(px,pb),(px,busy));ya=pb
                if glab:
                    f=font(FM,34);w_=tw(glab,f)+24;my=(ya+busy)/2
                    rr(d,(sx-w_/2,my-26,sx+w_/2,my+26),8,fill='white');txt(d,(sx,my-20),glab,f,BLU,anchor='ma')
                seg(d,(sx,busy),(cx,busy))
                seg(d,(cx,busy),(cx,ct-24));arrow(d,cx,ct)
                if lab:
                    f=font(FM,34);w_=tw(lab,f)+24;my=(busy+ct)/2+(0)
                    rr(d,(cx-w_/2,my-26,cx+w_/2,my+26),8,fill='white');txt(d,(cx,my-20),lab,f,BLU,anchor='ma')
            res[k]=down(im)
    return res
def static_layer(M,page):
    im,d=newlayer()
    d.rectangle((0,0,W*S,H*S),fill='white')
    txt(d,(60,26),M['titolo'],font(BRI,40),TEL)
    # legenda
    items=[('c','concetto centrale'),('d','date e sequenze'),('k','parole chiave'),('e','esempi e opere'),('s','conseguenze')]
    f=font(FM,24);x=1860;
    for k,l in reversed(items):
        w_=tw(l,f);x-=w_;txt(d,(x,66),l,f,BLU);x-=34
        bgc,bd=COL[k];rr(d,(x,70,x+26,94),5,fill=bgc,outline=bd,width=3);x-=22
    d.line((60*S,112*S,1860*S,112*S),fill='#CBD5E1',width=2*S)
    txt(d,(60,1034),'SCIENZE UMANE',font(FB,22),TEL,sp=3)
    return im
def build(mid,voice,page=0):
    M=MAPS[mid];N=M['nodes'];V=Voice(voice)
    # ordine = ordine di lettura (tempi delle ancore)
    order=[];last=0
    for k,n in N.items():
        order.append((V.t(n[7]),k))
    order.sort()
    # rendi monotoni
    cues={k:t for t,k in order};seq=[k for t,k in order]
    E=edge_layers(M)
    base=static_layer(M,page);base_im=down(base).convert('RGB')
    boxes={}
    for k,n in N.items():
        im,d=newlayer();draw_box(im,d,n);boxes[k]=down(im)
    hl={}
    for k,n in N.items():
        im,d=newlayer();x0,y0,x1,y1=rect(n)
        rr(d,(x0-9,y0-9,x1+9,y1+9),22,outline=GIA,width=10);hl[k]=down(im)
    lead=0.6;T0=lead
    t_in={k:T0+cues[k]-0.5 for k in seq}  # compare mezzo secondo prima
    t_in={k:max(0.3,v) for k,v in t_in.items()}
    # fine lettura: prossima ancora
    t_end={}
    for i,k in enumerate(seq): t_end[k]=(t_in[seq[i+1]]+0.5) if i+1<len(seq) else T0+V.dur
    total=T0+V.dur+0.3+4.0+0.5  # mappa intera ferma 4 s
    def fn(t):
        vis=[];key=[]
        for k in seq:
            a=ease((t-t_in[k])/0.45)
            if a>0:
                vis.append((k,a));key.append((k,round(a*20)))
        act=[k for k in seq if t_in[k]+0.45<=t<t_end[k] and t<T0+V.dur+0.2]
        key.append(('h',tuple(act)))
        def mk():
            im=base_im.copy().convert('RGBA')
            for k,a in vis:
                for L in ([E[k]] if k in E else [])+[boxes[k]]:
                    if a<1:
                        L=L.copy();L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
                    im.alpha_composite(L)
            for k in act: im.alpha_composite(hl[k])
            return im.convert('RGB')
        return tuple(key),mk
    r=render(mid+'_'+voice,total,fn);r['voice']=V;r['lead']=T0;r['cues']=t_in
    return r
MAPS['MAPF']=dict(titolo="Mappa finale della lezione",nodes={
 'r':("LO SGUARDO ANTROPOLOGICO SU PARENTELA, FAMIGLIA, GENERE",'c',960,250,1500,170,'bri50',"al centro lo sguardo"),
 'a':("Che cos’è l’antropologia della parentela?",'d',250,700,440,300,'f38b',"che cos'e l'antropologia della parentela"),
 'b':("Quali sono le principali relazioni di parentela?",'d',730,700,440,300,'f38b',"quali sono le principali relazioni"),
 'c':("Quali sono le principali forme di matrimonio?",'d',1210,700,440,300,'f38b',"quali sono le principali forme"),
 'd':("In che modo l’antropologia interpreta il concetto di “genere”?",'d',1690,700,440,300,'f38b',"in che modo l'antropologia interpreta")},
 edges=[('r',['a','b','c','d'],'quattro mappe',{})])
