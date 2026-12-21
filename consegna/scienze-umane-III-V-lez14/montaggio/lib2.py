from lib import *
WHITE=(255,255,255); LIGHT=(190,205,235)
def T(): return Image.new('RGBA',(W,H),(0,0,0,0))
def center(d,y,t,f,fill,x0=0,x1=W):
    d.text(((x0+x1-tw(d,t,f))/2,y),t,font=f,fill=fill)
def lines_of(d,t,f,maxw):
    return wrap_runs(d,[(t,f,WHITE)],maxw)
def label(d,xy,t,fill=YEL,size=30): spaced(d,xy,t,F('Figtree-Bold',size),fill,5)
def titolo_card(n,title):
    im=T();d=ImageDraw.Draw(im)
    label(d,(160,330),'ARGOMENTO %d'%n,YEL,36)
    f=F('BricolageGrotesque-ExtraBold',96); ls=lines_of(d,title,f,1600); y=400
    for ln in ls:
        d.text((160,y),''.join(w for w,_,_ in ln).rstrip(),font=f,fill=WHITE); y+=112
    d.rounded_rectangle((160,y+14,360,y+24),5,fill=YEL)
    return im
def quiz_card(n,title,nq):
    im=T();d=ImageDraw.Draw(im)
    d.text((160,300),'QUIZ',font=F('BricolageGrotesque-ExtraBold',200),fill=YEL)
    label(d,(166,560),'ARGOMENTO %d'%n,WHITE,34)
    f=F('BricolageGrotesque-ExtraBold',64); y=620
    for ln in lines_of(d,title,f,1600): d.text((160,y),''.join(w for w,_,_ in ln).rstrip(),font=f,fill=WHITE); y+=76
    d.text((160,y+30),'%d domande · per continuare serve almeno l\'80%%'%nq,font=F('Figtree-SemiBold',40),fill=LIGHT)
    return im
def bullets(title,kicker,items,k,fs=44,lh=60,x=160,y0=330,maxw=1560,gap=30):
    """items revealed 0..k-1; item k-1 is current (yellow marker); earlier ones dimmer"""
    im=T();d=ImageDraw.Draw(im)
    label(d,(x,120),kicker,YEL,32)
    sz=72
    while tw(d,title,F('BricolageGrotesque-ExtraBold',sz))>1640: sz-=4
    f=F('BricolageGrotesque-ExtraBold',sz); d.text((x,170),title,font=f,fill=WHITE)
    d.rounded_rectangle((x,262,x+120,270),4,fill=YEL)
    y=y0; ff=F('Figtree-SemiBold',fs)
    for i,t in enumerate(items[:k]):
        cur=(i==k-1)
        col=WHITE if cur else (170,188,225)
        ls=wrap_runs(d,[(t,ff,col)],maxw-60)
        h=len(ls)*lh
        if cur:
            d.rounded_rectangle((x-24,y-12,x+maxw+10,y+h+8),18,outline=YEL,width=5)
            d.ellipse((x-2,y+lh//2-9,x+16,y+lh//2+9),fill=YEL)
        draw_lines(d,x+34,y,ls,lh); y+=h+gap
    return im
def cover(title,args,prof=False):
    im=T();d=ImageDraw.Draw(im)
    label(d,(120,200),'SCIENZE UMANE',YEL,38)
    f=F('BricolageGrotesque-ExtraBold',104); ls=lines_of(d,title,f,1200 if prof else 1500); y=270
    for ln in ls: d.text((120,y),''.join(w for w,_,_ in ln).rstrip(),font=f,fill=WHITE); y+=120
    d.rounded_rectangle((120,y+16,320,y+26),5,fill=YEL); y+=70
    ff=F('Figtree-SemiBold',38)
    for i,a in enumerate(args):
        d.text((120,y),'%d'%(i+1),font=F('Figtree-Bold',38),fill=YEL); d.text((170,y),a,font=ff,fill=LIGHT); y+=56
    if prof: webcam_frame(im)
    return im
# ---------- mappe BES
PAL={'centro':((255,218,196),(224,120,80)),'data':((205,232,250),(70,150,205)),'chiave':((255,243,190),(214,170,30)),'esempio':((205,240,222),(60,170,120)),'conseg':((226,214,246),(130,95,190))}
LEG=[('centro','concetto centrale'),('data','date e sequenze'),('chiave','parole chiave'),('esempio','esempi e opere'),('conseg','conseguenze')]
def mapimg(M,shown,cur):
    """M: dict titolo, boxes{id:(x,y,w,h,tipo,testo)}, edges[(from,to,label)] ; shown: set of box ids/edges visible; cur: id highlighted"""
    im=Image.new('RGBA',(W,H),WHITE+(255,)); d=ImageDraw.Draw(im)
    im.alpha_composite(LOGO,(80,40)); 
    # domanda come titolo
    d.text((80,140),M['titolo'],font=F('BricolageGrotesque-ExtraBold',54),fill=NAVY)
    # legenda in alto a destra
    lx=1560; ly=36
    for i,(k,t) in enumerate(LEG):
        yy=ly+i*0+0
    y=28
    for k,t in LEG:
        d.rounded_rectangle((1560,y,1590,y+20),6,fill=PAL[k][0],outline=PAL[k][1],width=3); d.text((1602,y-4),t,font=F('Figtree-SemiBold',22),fill=NAVY); y+=27
    bf=F('Figtree-Bold',M.get('fs',34))
    # frecce
    for a,b,lab in M['edges']:
        if ('e:%s>%s'%(a,b)) not in shown: continue
        for seg in M['paths'][(a,b)]:
            d.line(seg,fill=NAVY,width=4)
        ax,ay,bx,by=M['paths'][(a,b)][-1][-2:] if False else (0,0,0,0)
        x,y2=M['paths'][(a,b)][-1][-1]; d.polygon([(x,y2),(x-11,y2-20),(x+11,y2-20)],fill=NAVY)
        if lab and M['lab'][(a,b)]!=(0,0):
            lx_,ly_=M['lab'][(a,b)]; ff=F('Figtree-Medium',30); w=tw(d,lab,ff); d.rectangle((lx_-8,ly_-2,lx_+w+8,ly_+38),fill=WHITE); d.text((lx_,ly_),lab,font=ff,fill=NAVY)
    for i,(x,y,w,h,tp,txt) in M['boxes'].items():
        if i not in shown: continue
        fill,edge=PAL[tp]; on=(i==cur)
        if on: fill=YEL
        d.rounded_rectangle((x,y,x+w,y+h),18,fill=fill,outline=edge if not on else NAVY,width=5)
        ls=wrap_runs(d,[(txt.upper() if tp=='centro' else txt,bf,NAVY)],w-36)
        th=len(ls)*46; yy=y+(h-th)/2
        for ln in ls:
            t=''.join(w for w,_,_ in ln).rstrip(); d.text((x+(w-tw(d,t,bf))/2,yy),t,font=bf,fill=NAVY); yy+=46
    return im
def Mappa1():
    boxes={'c':(660,260,600,90,'centro',"L'industria culturale"),
           'a':(60,560,560,340,'chiave',"il complesso dei soggetti e delle attività economiche che si occupano della produzione e della distribuzione di beni e servizi culturali"),
           'b':(700,560,360,190,'chiave',"le innovazioni tecnologiche"),
           'd':(1100,560,360,230,'chiave',"lo sviluppo della civiltà urbana e del tempo libero"),
           'e':(1500,560,360,230,'chiave',"l'affermazione dell'economia di mercato")}
    P={('c','a'):[[(960,350),(960,440),(340,440),(340,550)]],
       ('c','b'):[[(960,440),(1000,440),(1000,470),(880,470),(880,550)]],
       ('c','d'):[[(1280,470),(1280,550)]],('c','e'):[[(1680,470),(1680,550)]]}
    # semplificato: ramo "ha come presupposti" -> linea orizzontale
    P={('c','a'):[[(960,350),(960,430),(340,430),(340,550)]],
       ('c','b'):[[(960,430),(1280,430),(1280,470),(880,470),(880,550)]],
       ('c','d'):[[(1280,470),(1280,550)]],('c','e'):[[(1280,470),(1680,470),(1680,550)]]}
    return {'titolo':"Che cos'è l'industria culturale?",'boxes':boxes,'paths':P,'lab':{('c','a'):(350,385),('c','b'):(1010,386),('c','d'):(0,0),('c','e'):(0,0)},
            'edges':[('c','a','è'),('c','b','ha come presupposti'),('c','d',''),('c','e','')]}
def Mappa2():
    boxes={'c':(660,240,600,90,'centro',"La società di massa"),
           'a':(300,430,640,270,'chiave',"l'accesso delle masse popolari alla sfera dei consumi e alle forme di partecipazione politica e culturale"),
           'm':(1160,430,520,200,'chiave',"la civiltà dei mass media"),
           'x':(40,790,540,190,'chiave',"il miglioramento delle condizioni di vita"),
           'y':(610,790,480,190,'chiave',"l'aumento della scolarizzazione"),
           'z':(1110,790,370,190,'chiave',"l'uso dei mezzi di informazione e della propaganda"),
           'n':(1510,790,370,250,'conseg',"acquistano grande rilevanza i mezzi di comunicazione di massa e, oggi, i nuovi media")}
    P={('c','a'):[[(960,330),(960,380),(620,380),(620,430)]],
       ('c','m'):[[(960,380),(1420,380),(1420,430)]],
       ('a','x'):[[(620,700),(620,745),(320,745),(320,790)]],('a','y'):[[(620,745),(850,745),(850,790)]],('a','z'):[[(620,745),(1300,745),(1300,790)]],
       ('m','n'):[[(1420,630),(1420,720),(1695,720),(1695,790)]]}
    return {'titolo':"Come si sviluppano la società e la cultura di massa?",'fs':32,'boxes':boxes,'paths':P,
            'lab':{('c','a'):(1000,342),('c','m'):(1000,342),('a','x'):(640,703),('a','y'):(0,0),('a','z'):(0,0),('m','n'):(1440,642)},
            'edges':[('c','a','è caratterizzata da'),('c','m',''),('a','x','che deriva da'),('a','y',''),('a','z',''),('m','n','in cui')]}
