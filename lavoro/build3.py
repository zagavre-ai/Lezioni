# -*- coding: utf-8 -*-
from build2 import *
WHITE=(255,255,255)
def sents(name): return [s for s in re.split(r'(?<=[.?!])\s+',VT[name].strip()) if s]
def dlayer(fn):
    im=new('t'); d=ImageDraw.Draw(im); fn(im,d); return im
def center_lines(d,lines,font,cx,y,fill,lh=1.25):
    for l in lines:
        w=d.textlength(l,font=font); d.text((cx-w/2,y),l,font=font,fill=fill); y+=int(font.size*lh)
    return y
def dark_box(im,x,y,w,h,text,fs=40,hl=False,fill=(255,255,255,235),bold=False,align='center',col=NAVY):
    d=ImageDraw.Draw(im); shadow(im,(x,y,x+w,y+h),20,18,(0,8),90); d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+w,y+h),20,fill=fill,outline=YEL if hl else (255,255,255,0),width=7 if hl else 0)
    f=F('bold' if bold else 'med',fs); lines=wrap(d,text,f,w-48); th=len(lines)*int(fs*1.25)
    yy=y+(h-th)//2
    for l in lines:
        tw=d.textlength(l,font=f); d.text((x+(w-tw)/2 if align=='center' else x+28,yy),l,font=f,fill=col); yy+=int(fs*1.25)
def arrow(d,x0,y0,x1,y1,col=(255,255,255,255),w=6):
    d.line((x0,y0,x1,y1),fill=col,width=w); a=math.atan2(y1-y0,x1-x0); L=26
    d.polygon([(x1,y1),(x1-L*math.cos(a-0.45),y1-L*math.sin(a-0.45)),(x1-L*math.cos(a+0.45),y1-L*math.sin(a+0.45))],fill=col)
# ---------------- scheda titolo argomento
def build_title(i):
    D=0.5+dur(snd('titolo'))+0.5; out=WD+'clips/c_title%d.mkv'%i
    l1=dlayer(lambda im,d: spaced(d,(160,330),'ARGOMENTO %d'%i,F('bold',40),YEL,8))
    def t(im,d):
        f=F('bri',104); y=400
        for l in wrap(d,spec.ARGS_TITOLO[i-1],f,1500): d.text((160,y),l,font=f,fill=WHITE); y+=116
        d.rounded_rectangle((160,y+20,340,y+30),5,fill=YEL)
    l2=dlayer(t); a,_=head_audio('titolo')
    scene(out,D,'dark',[(l1,0.5,None,0.4),(l2,0.8,None,0.5)],audio=a,fade_in=0.35,fade_out=0.3)
    return out,D
# ---------------- quiz / verifica scheda
def build_quizcard(kind,i=None):
    D=0.5+dur(snd('quiz'))+0.6; out=WD+'clips/c_%s%s.mkv'%(kind,i or '')
    def t(im,d):
        big='QUIZ' if kind=='quiz' else 'VERIFICA DI SBARRAMENTO'
        f=F('bri',150 if kind=='quiz' else 104); w=d.textlength(big,font=f); d.text((960-w/2,330),big,font=f,fill=WHITE)
        sub=('Argomento %d · 5 domande'%i) if kind=='quiz' else '10 domande'
        f2=F('semi',46); w=d.textlength(sub,font=f2); d.text((960-w/2,540),sub,font=f2,fill=YEL)
        s3="Per continuare serve almeno l’80% di risposte giuste"; f3=F('med',40); w=d.textlength(s3,font=f3); d.text((960-w/2,630),s3,font=f3,fill=(220,230,245))
    a,_=head_audio('quiz')
    scene(out,D,'dark',[(dlayer(t),0.3,None,0.4)],audio=a,fade_in=0.3,fade_out=0.3)
    return out,D
# ---------------- approfondimento
def approf_items(k):
    """liste di item: (u_in,u_out,kind,payload)"""
    C=lambda x,y,w,h,t,**k_:('card',(x,y,w,h,t),k_)
    if k==1: return [
      (1,3,)+C(100,330,800,110,'Per chi lo riceve: cibo, un aiuto, un’operazione'),
      (2,3,)+C(1020,330,800,110,'Per chi lo svolge: lo stipendio, per andare avanti',hl=True),
      (1,3,'head',(100,260,'Una doppia dinamica'),{}),
      (3,5,)+C(100,300,800,140,'Gli animali usano ciò che l’ambiente offre'),
      (4,5,)+C(1020,300,800,140,'Gli esseri umani, con l’agricoltura, producono da sé i mezzi di sostentamento',hl=True),
      (5,7,)+C(100,300,1720,140,'Meno dipendenza dall’ambiente naturale e dal clima  →  riserve per il futuro'),
      (6,7,)+C(100,520,1720,230,'Karl Marx, “L’ideologia tedesca” (1846): l’essere umano realizza pienamente la propria natura attraverso il lavoro',hl=True)]
    if k==2: return [
      (1,4,'head',(100,260,'Seconda metà del Settecento · Gran Bretagna'),{}),
      (2,4,)+C(100,360,780,140,'Prima: lavoro agricolo o artigianale, pochi mestieri, bassa produzione'),
      (3,4,)+C(1040,360,780,140,'Poi: macchine e fabbriche',hl=True),
      (3,4,'arrow',(890,430,1030,430),{}),
      (4,8,'head',(100,260,'Adam Smith'),{}),(4,8,'head',(1040,260,'Karl Marx'),{}),
      (4,8,)+C(100,340,780,150,'Divisione del lavoro: ogni operaio una sola operazione (la fabbrica di spilli)'),
      (4,8,)+C(100,510,780,130,'Specializzazione, nessun tempo morto: più produttività'),
      (5,8,)+C(1040,340,780,150,'Lavoro ripetitivo: si perde la visione d’insieme',hl=True),
      (5,8,)+C(1040,510,780,130,'Alienazione: sentirsi estranei a se stessi'),
      (6,8,)+C(1040,660,780,110,'L’operaio come ingranaggio della macchina'),
      (7,8,)+C(1040,790,780,130,'Manodopera sottopagata: donne e bambini')]
    if k==3: 
        xs=[80,525,970,1415]; heads=['Taylor','Ford','Renault','Toyota']; keys=['Il cronometro','La catena di montaggio','I robot','Just in time']
        det=['I dirigenti pianificano, gli operai eseguono','Il pezzo scorre su un nastro trasportatore: produzione di massa','L’operaio controlla e programma le macchine','Si produce solo ciò che il mercato richiede']
        uh=[1,3,6,7]; ud=[2,4,6,7]; out=[]
        for j in range(4):
            out.append((uh[j],9,'head',(xs[j],290,heads[j]),{}))
            out.append((uh[j],9,)+C(xs[j],370,400,120,keys[j],hl=True,bold=True))
            out.append((ud[j],9,)+C(xs[j],520,400,230,det[j]))
        out.append((5,9,)+C(80,800,1735,100,'La produzione di massa abbassa i prezzi, ma il lavoro diventa più ripetitivo'))
        out.append((8,9,)+C(80,920,1735,100,'Toyota: 6.000 moto richieste dal mercato → 6.000 moto prodotte',hl=True))
        return [(a,b,)+((k_,p,o) if not isinstance(k_,tuple) else k_) if False else (a,b,k_,p,o) for a,b,k_,p,o in out]
    if k==4: return [
      (1,3,)+C(100,300,1720,130,'Società postindustriale: la maggior parte dei lavoratori è nel terziario, cioè nei servizi'),
      (2,3,)+C(100,470,1720,130,'Aziende digitali e smart working: lavoro agile, fuori dalla sede, con tempi propri',hl=True),
      (3,6,'head',(100,260,'Industria 5.0'),{}),
      (3,6,)+C(100,340,540,200,'Sostenibilità',bold=True,hl=True),(3,6,)+C(690,340,540,200,'Centralità dell’uomo',bold=True,hl=True),(3,6,)+C(1280,340,540,200,'Resilienza: capacità di superare le crisi',bold=True,hl=True),
      (4,6,)+C(100,570,1720,120,'Le macchine fanno i lavori pesanti e ripetitivi; all’uomo i compiti creativi'),
      (5,6,'head',(100,730,'Economia circolare: le 4 R'),{}),
      (5,6,)+C(100,800,400,110,'Riduzione'),(5,6,)+C(550,800,400,110,'Riutilizzo'),(5,6,)+C(1000,800,400,110,'Riciclo'),(5,6,)+C(1450,800,370,110,'Recupero')]
def build_approf(k):
    name='A%d_APPROF'%k; S=sents(name); ts,d=unit_times(name,S); v=prep_voice(name)
    D=HEAD_OFF+d+1.2; out=WD+'clips/c_approf%d.mkv'%k; ov=[]
    def T(u): return HEAD_OFF+(ts[u] if u<len(ts) else d+0.8)
    def ttl(im,dd):
        dd.rounded_rectangle((100,86,420,138),26,fill=YEL); dd.text((124,94),'APPROFONDIMENTO',font=F('bold',28),fill=NAVY)
        f=F('bri',60); dd.text((100,150),S[0].rstrip('.'),font=f,fill=WHITE)
    ov.append((dlayer(ttl),0.4,None,0.4))
    for a,b,kind,p,o in approf_items(k):
        t0=T(a); t1=None if b>=len(S) else T(b)
        if kind=='card':
            x,y,w,h,t=p
            ov.append((dlayer(lambda im,d_,x=x,y=y,w=w,h=h,t=t,o=o: dark_box(im,x,y,w,h,t,fs=38,hl=o.get('hl',False),bold=o.get('bold',False))),t0,t1,0.35))
        elif kind=='head':
            x,y,t=p; ov.append((dlayer(lambda im,d_,x=x,y=y,t=t: d_.text((x,y),t,font=F('bri',46),fill=YEL)),t0,t1,0.35))
        elif kind=='arrow':
            ov.append((dlayer(lambda im,d_,p=p: arrow(d_,*p)),t0,t1,0.3))
    a,_=head_audio('trans')
    scene(out,D,'dark',ov,audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.35,fade_out=0.35)
    return out,D
