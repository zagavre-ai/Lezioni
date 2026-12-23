import math
# mappe della prof: stesse parole, stessa struttura. box = (x,y,w) ; l'altezza delle liste si stima.
def lst(items,col,x,y,w,subs=None): return {'items':items,'col':col,'box':(x,y,w)}
M={}
M[1]=dict(q="Quali sono il contesto e la moda della Reggenza?",root=("Il Settecento: contesto e Reggenza",(560,110,800,130)),
 br=[dict(head=("Contesto storico",(80,330,560,90)),list=lst(["Assolutismo di Luigi XIV","Illuminismo","Prima rivoluzione industriale","Diffusione delle indiane (cotoni orientali)"],'cel',80,500,560)),
     dict(head=("Moda maschile della Reggenza",(680,330,560,90)),list=lst(["Giustacuore (marsina)","Veste (sottomarsina)","Culottes","Jabot e lattughe","Parrucche (Ramilies, a nodo, a sacco)"],'men',680,500,560)),
     dict(head=("Moda femminile della Reggenza",(1280,330,560,90)),list=lst(["Robe volante (Andrienne)","Pieghe Watteau","Corsetto con stecche","Panier","Silhouette a cono rovesciato"],'men',1280,500,560))],
 bus=290)
M[2]=dict(q="Come si caratterizza il Rococò?",root=("Rococò",(720,480,480,100)),
 br=[dict(head=("Caratteristiche",(60,640,560,80)),list=lst(["Luigi XV","Rocaille","Cineserie","Decorazioni asimmetriche"],'cel',60,740,560)),
     dict(head=("Costume femminile",(680,640,560,80)),list=lst(["Robe à la française","Échelles de rubans","Engageantes","Panier","Pettorina decorata"],'men',680,740,560)),
     dict(head=("Costume maschile",(1300,640,560,80)),list=lst(["Habit à la française","Marsina","Gilet ricamato","Culottes"],'men',1300,740,560)),
     dict(head=("Accessori maschili",(60,110,560,80)),list=lst(["Cravatta di pizzo","Calze di seta","Scarpe con tacchi rossi","Tricorno","Parrucca en crinière"],'men',60,210,560),up=True),
     dict(head=("Accessori",(1300,110,560,80)),list=lst(["Scarpette in seta","Nei finti","Acqua di colonia"],'lil',1300,210,560),up=True)],
 bus=610)
M[3]=dict(q="Che cosa cambia con il Neoclassicismo e come si veste a Venezia?",root=("Neoclassicismo e costume veneziano",(560,110,800,130)),
 br=[dict(head=("Neoclassicismo",(80,330,560,90)),list=lst(["Frac","Redingote","Abbandono del panier","Sellino (faux-cul)"],'cel',80,500,560)),
     dict(head=("Nuovi modelli femminili",(680,330,560,90)),list=lst(["Robe à la polonaise","Robe à l'anglaise","Chemise à la reine","Caraco"],'men',680,500,560)),
     dict(head=("Venezia",(1280,330,560,90)),list=lst(["Bauta","Tabarro","Larva","Tricorno","Marsina veneziana","Andrienne e casacchino"],'men',1280,500,560))],
 bus=290)
M[4]=dict(q="Come cambia il costume con la Rivoluzione francese e il Direttorio?",root=("Rivoluzione francese e Direttorio",(480,110,960,110)),
 br=[dict(head=("Sans-culottes",(80,320,560,90)),list=lst(["Carmagnola","Gilet a righe","Pantaloni lunghi","Berretto frigio"],'cel',80,490,560)),
     dict(head=("Moda rivoluzionaria",(680,320,560,90)),list=lst(["Abolizione del corsetto","Coccarde tricolori","Acconciature alla Romaine e alla Victime"],'men',680,490,560)),
     dict(head=("Direttorio",(1280,320,560,90)),list=lst(["#Incredibili","Frac","Redingote","Cravatte enormi","#Meravigliose","Tuniche trasparenti","Vita altissima","Spencer"],'men',1280,490,560))],
 bus=280)
M[5]=dict(q="Che cosa resta dell'età napoleonica nella moda moderna?",root=("Età napoleonica e moda moderna",(480,120,960,110)),
 br=[dict(head=("Età napoleonica",(240,340,640,90)),list=lst(["Fine degli eccessi rivoluzionari","Velluto e raso","Maniche lunghe","Canezou","Moda borghese più sobria"],'cel',240,520,640)),
     dict(head=("Eredità moderna",(1040,340,640,90)),list=lst(["Corsetti reinterpretati","Panier rivisitati","Ripresa di marsina e frac","Ispirazione alle tuniche Impero"],'lil',1040,520,640))],
 bus=290)
def lh(items,w):
    cpl=max(8,(w-48-34)/18.5);n=0
    for it in items:
        t=it.lstrip('#'); n+=math.ceil(len(t)/cpl) if not it.startswith('#') else 1
    return int(n*49+34)
def shiftbox(b,dy):
    return (b[0],b[1]+dy)+tuple(b[2:])
def build(n,vt):
    """vt = [(t0,t1)] frasi della voce. ritorna DATA per light.html"""
    import copy
    m=copy.deepcopy(M[n]);items=[];edges=[];k=0
    dy=0 if n==2 else 60
    if dy:
        m['root']=(m['root'][0],shiftbox(m['root'][1],dy));m['bus']+=dy
        for b in m['br']:
            b['head']=(b['head'][0],shiftbox(b['head'][1],dy));L=b['list'];L['box']=(L['box'][0],L['box'][1]+dy,L['box'][2])
    def tm(): 
        nonlocal k
        r=vt[k];k+=1;return r
    q=tm()
    rx,ry,rw=m['root'][1][0],m['root'][1][1],m['root'][1][2];rh=m['root'][1][3] if len(m['root'][1])>3 else 110
    r=tm();root=m['root'][1]
    items.append(dict(html=m['root'][0],cls='bx c pes',x=root[0],y=root[1],w=root[2],h=root[3],t=r[0]-0.1,t1=r[1]+0.1,hl=1))
    rcx=root[0]+root[2]//2
    for b in m['br']:
        hx,hy,hw,hh=b['head'][1];ht=tm()
        items.append(dict(html=b['head'][0],cls='bx c pag',x=hx,y=hy,w=hw,h=hh,t=ht[0]-0.1,t1=ht[1]+0.1,hl=1))
        L=b['list'];lx,ly,lw=L['box'];lhh=lh(L['items'],lw)
        its=L['items'];ts=[tm() for _ in its]
        hcx=hx+hw//2
        if b.get('up'):
            edges.append(dict(pts=[[hcx,hy+hh],[hcx,ly]],t=ht[0]-0.1,d=0.4))
            lb=ly+lhh
            edges.append(dict(pts=[[lx+lw//2,lb],[lx+lw//2,lb+25],[rcx,lb+25],[rcx,root[1]]] if n==2 and b['head'][0]=='Accessori maschili' else [[lx+lw//2,lb],[lx+lw//2,root[1]-30],[rcx,root[1]-30],[rcx,root[1]]],t=ts[0][0]-0.1,d=0.7))
        else:
            edges.append(dict(pts=[[rcx,root[1]+root[3]],[rcx,m['bus']],[hcx,m['bus']],[hcx,hy]],t=ht[0]-0.5,d=0.7))
            edges.append(dict(pts=[[hcx,hy+hh],[hcx,ly]],t=ts[0][0]-0.5,d=0.4))
        # lista
        html='<ul>'
        for it,tt in zip(its,ts):
            if it.startswith('#'): html+='</ul><div class="h">'+it[1:]+'</div><ul>'
            else: html+='<li>'+it+'</li>'
        html+='</ul>'
        html=html.replace('<ul></ul>','')
        items.append(dict(html=html,cls='bx '+L['col'],x=lx,y=ly,w=lw,h=lhh,t=ts[0][0]-0.1,t1=ts[-1][1]+0.1,hl=1))
    items.append(dict(html=m['q'],cls='',x=(660 if n==2 else 60),y=(130 if n==2 else 92),w=(600 if n==2 else 1800),t=q[0]-0.1,d=0.6,noslide=1,style=('font:800 40px/1.2 Bri;color:#2060AF;'+('text-align:center' if n==2 else 'white-space:nowrap'))))
    return dict(kicker='MAPPA · '+m['root'][0].upper(),legend=True,items=items,edges=edges),max(t[1] for t in vt)
