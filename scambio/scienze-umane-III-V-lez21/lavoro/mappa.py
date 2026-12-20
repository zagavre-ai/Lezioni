from scenes2 import *
PESCA=(255,218,196);CEL=(205,232,250);PAGL=(255,246,190);MENTA=(205,242,222);LIL=(231,214,255)
BO={'pesca':(230,120,60),'cel':(60,140,200),'pagl':(205,170,0),'menta':(40,160,110),'lil':(140,90,200)}
def mappa_scene():
    def r(t,B):
        im=Image.new('RGBA',(W,H),WHITE+(255,)); d=ImageDraw.Draw(im); cur=B.cur(t)
        tl=wrap("Quali sono le caratteristiche della ricerca in antropologia?",F('t',56),1150)
        for i,l in enumerate(tl): d.text((70,50+i*68),l,font=F('t',56),fill=BLUE)
        # legenda
        lx,ly=1390,40; d.text((lx,ly),"Legenda",font=F('b',30),fill=NIGHT)
        for i,(nm,col,bo) in enumerate([("Concetto centrale",PESCA,'pesca'),("Date e sequenze",CEL,'cel'),("Parole chiave",PAGL,'pagl'),("Esempi e opere",MENTA,'menta'),("Conseguenze",LIL,'lil')]):
            y=ly+44+i*44; d.rounded_rectangle((lx,y,lx+50,y+34),8,fill=col,outline=BO[bo],width=3); d.text((lx+68,y+17),nm,font=F('b',30),fill=NIGHT,anchor='lm')
        def box(b,txt,fill,bo,beat,f=('b',40)):
            ap=rise(t,B.T(beat),0.5)
            if ap<=0: return
            lit=(cur==beat)
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(lay); x0,y0,x1,y1=b; y0+=int((1-ap)*20); y1+=int((1-ap)*20)
            dd.rounded_rectangle((x0,y0,x1,y1),20,fill=A(fill,ap),outline=A(YEL if lit else BO[bo],ap),width=10 if lit else 5)
            if lit: dd.rounded_rectangle((x0-7,y0-7,x1+7,y1+7),26,outline=A(BO[bo],ap),width=3)
            ls=wrap(txt,F(*f[:1],f[1]),x1-x0-40); lh=int(f[1]*1.22); ty=(y0+y1)/2-len(ls)*lh/2
            for i,l in enumerate(ls): dd.text(((x0+x1)/2,ty+i*lh),l,font=F(f[0],f[1]),fill=A(NIGHT,ap),anchor='ma')
            put(im,lay)
        def lab(p,txt,beat):
            ap=rise(t,B.T(beat),0.5)
            if ap>0: ImageDraw.Draw(im).text(p,txt,font=F('r',34),fill=A(NIGHT,ap),anchor='lm')
        def lin(pts,beat,head=True):
            ap=rise(t,B.T(beat),0.5)
            if ap<=0: return
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(lay); c=A(NIGHT,ap); dd.line(pts,fill=c,width=5,joint='curve')
            if head:
                x,y=pts[-1]; dd.polygon([(x,y),(x-14,y-26),(x+14,y-26)],fill=c)
            put(im,lay)
        box((560,330,1360,450),"LA RICERCA IN ANTROPOLOGIA",PESCA,'pesca',1,('x',46))
        lin([(960,450),(960,510),(380,510),(380,590)],1); lab((410,548),"è caratterizzata da",1)
        box((120,590,640,750),"il lavoro sul campo",PAGL,'pagl',1)
        lin([(380,750),(380,850)],2); lab((410,800),"il quale precede",2)
        box((100,850,680,1060),"l'interpretazione dei dati e la stesura della monografia etnografica",LIL,'lil',2,('b',36))
        lin([(960,510),(960,590)],3); lab((990,548),"richiede",3)
        box((700,590,1220,780),"l'adozione dello «sguardo da lontano»",PAGL,'pagl',3)
        lin([(960,510),(1540,510),(1540,590)],4); lab((1560,548),"utilizza soprattutto",4)
        box((1280,590,1800,750),"l'osservazione",PAGL,'pagl',4)
        return im.convert('RGB')
    return r
