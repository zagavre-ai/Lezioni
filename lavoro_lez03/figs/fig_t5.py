"""Argomento 5: gonna con pieghe dritte (PDF pp. 22-24). Tracciato del dietro (taglia 42): larghezza bacino 23, vita 19,5, fondo 53 cm."""
from sk_base import *

P=base('dietro'); BD=P['BD']; HY=UA-3.0        # bacino a 18 cm
W0=(0.0,1.5)                                     # centro vita (A)
F1=P['F1']; LEN=53.0                             # lunghezza finita
T=BD/3.0                                         # un terzo del bacino (e del fondo)
PD=T                                             # profondita' dell'interno piega: non data dal PDF, nel disegno = un terzo (vedi rapporto)
a1=lerp(W0,F1,1/3); a2=lerp(W0,F1,2/3)          # A1, A2 sulla vita
b1=(T,HY); b2=(2*T,HY); c1=(T,LEN); c2=(2*T,LEN)
def on_line(p,q,d): return along(p,q,d)
L1=on_line(a1,b1,UA-9); L2=on_line(a2,b2,UA-9)  # L e L1 a UA-9 = 12 cm
def wl(p,d):    # punto sulla vita a distanza d da p verso il fianco (+) o il centro (-)
    u=along(W0,F1,1.0); u=(u[0]-W0[0],u[1]-W0[1]); return (p[0]+u[0]*d,p[1]+u[1]*d)
A3=wl(a1,-0.6); A4=wl(a1,0.6); A5=wl(a2,-0.6); A6=wl(a2,0.6)
SIDE=[F1]+P['side'][1:]

def lab(f,name,p,ox,oy):
    """punto con scritta spostata (ox,oy in cm) e filo di richiamo"""
    f.pt('',p[0],p[1],0,0); f.text(p[0]+ox,p[1]+oy,name,30,BLU,'middle',0,10)
    f.line(p,(p[0]+ox*0.8,p[1]+oy+0.9),BLU,1.5)

def outline(f,ds=0.0,c=INK):
    f.smooth(SIDE,c=c); f.line((BD,HY),(BD,LEN),c); f.line((0,LEN),(BD,LEN),c); f.line((0,W0[1]),(0,LEN),c); f.line(W0,F1,c)

def mappa():
    f=RFig('Mappa della gonna a pieghe',mirror=True)
    f.step('Tracciato della gonna base <b>senza le riprese</b>','Si parte dal tracciato della gonna base, senza le riprese. La larghezza del bacino è ventitré centimetri.')
    outline(f); f.pt('A',0,W0[1],12,-10); f.pt('B',0,HY,12,-8); f.pt('C',0,LEN,12,-8)
    f.line((0,HY),(BD,HY),INK,2)
    f.step('Fondo accorciato di <b>5 cm</b>: lunghezza finita <b>53 cm</b>','Il fondo si accorcia di cinque centimetri. La lunghezza finita è cinquantatré centimetri.')
    f.line((0,LEN),(0,58),RED,3,'10 7'); f.line((BD,LEN),(BD,58),RED,3,'10 7'); f.line((0,58),(BD,58),RED,3,'10 7')
    f.step('Vita, bacino e fondo divisi in <b>3 parti uguali</b>: <b>A1</b> e <b>A2</b>, <b>B1</b> e <b>B2</b>, <b>C1</b> e <b>C2</b>','Sulla linea della vita si fissano i punti A uno e A due, che la dividono in tre parti uguali. Lo stesso si fa sul bacino, con B uno e B due, e sul fondo, con C uno e C due.')
    lab(f,'A1',a1,0,-8.2); lab(f,'A2',a2,0,-8.2)
    f.pt('B1',*b1,10,34); f.pt('B2',*b2,10,34); f.pt('C1',*c1,10,-12); f.pt('C2',*c2,10,-12)
    f.step('Due rette: <b>A1-B1-C1</b> e <b>A2-B2-C2</b>','Si tracciano due rette che collegano questi punti: A uno, B uno, C uno e A due, B due, C due.')
    f.line(a1,b1,INK,2); f.line(b1,c1,INK,2); f.line(a2,b2,INK,2); f.line(b2,c2,INK,2)
    f.step('Da <b>A1</b> e <b>A2</b> si scende di <b>UA – 9 cm</b> (UA, cioè unità antropometrica): punti <b>L</b> e <b>L1</b>','Da A uno e da A due si scende di UA, cioè unità antropometrica, meno nove centimetri. UA, cioè unità antropometrica, è uguale a ventuno centimetri. Si individuano i punti L ed L uno: è la lunghezza della ripresa del modello base.')
    f.pt('L',L1[0],L1[1],12,10); f.pt('L1',L2[0],L2[1],12,10)
    f.step('Da <b>A1</b> e da <b>A2</b> si rientra di <b>0,6 cm</b> a destra e a sinistra: <b>A3</b>, <b>A4</b>, <b>A5</b>, <b>A6</b>','Da A uno ci si sposta di zero virgola sei centimetri a destra e a sinistra: si fissano i punti A tre e A quattro. Lo stesso da A due: i punti A cinque e A sei.')
    for (p,q,r,L) in ((A3,A4,a1,L1),(A5,A6,a2,L2)):
        f.poly([p,L,q],INK,2,True); f.line(r,L,RED,3,'8 6')
    lab(f,'A3',A3,-2.6,-3.4); lab(f,'A4',A4,1.6,-3.4); lab(f,'A5',A5,-1.2,-5.8); lab(f,'A6',A6,2.6,-5.8)
    return f.build()

# ---- trasformazione: si ricopiano i tre pezzi allontanandoli dell'interno piega
def pieces():
    p1=[W0,A3,L1,b1,c1,(0,LEN)]
    p2=[A4,L1,b1,c1,c2,b2,L2,A5]
    p3=[A6,L2,b2,c2,(BD,LEN),(BD,HY)]+SIDE[::-1][:-1]+[F1]   # fianco in senso inverso fino a F1
    return p1,p2,p3
def sh(pts,k): return [(x+k*PD,y) for x,y in pts]
def trasf_geom():
    p1=[W0,A3,L1,b1,c1];
    e1=[A3,L1,b1,c1]                    # bordo sinistro del pezzo 1 (verso il fianco)
    e2r=sh([A4,L1,b1,c1],1)   # bordo destro del pezzo 2 (traslato)
    e2l=sh([A5,L2,b2,c2],1)             # bordo sinistro del pezzo 2
    e3r=sh([A6,L2,b2,c2],2)             # bordo destro del pezzo 3
    return e1,e2r,e2l,e3r
def trasf_outline(f,c=INK):
    e1,e2r,e2l,e3r=trasf_geom()
    top=[W0,A3,e2r[0],e2l[0],e3r[0],(F1[0]+2*PD,F1[1])]
    f.poly(top,c)                                         # vita
    f.smooth(sh(SIDE,2),c=c)
    f.line((BD+2*PD,HY),(BD+2*PD,LEN),c); f.line((0,LEN),(BD+2*PD,LEN),c); f.line(W0,(0,LEN),c)
def trasformazione():
    f=RFig('Trasformazione della mappa',mirror=True)
    e1,e2r,e2l,e3r=trasf_geom()
    f.step('Si ricopia la <b>prima sezione</b>: <b>A, C, C1, B1, L, A3</b>','La trasformazione della mappa comincia ricopiando la prima sezione, quella delimitata dai punti A, C, C uno, B uno, L e A tre.')
    f.poly([W0,A3,L1,b1,c1,(0,LEN)],INK,3,True)
    f.step('Si inserisce l’<b>interno piega</b> e si ricopia la <b>sezione centrale</b>: <b>A4, L, B1, C1, C2, B2, L1, A5</b>','Si inserisce l’interno piega desiderato e si ricopia la sezione centrale, delimitata dai punti A quattro, L, B uno, C uno, C due, B due, L uno e A cinque.')
    f.poly(e2r,INK,3); f.poly(e2l,INK,3)
    f.line(e1[0],e2r[0]); f.line(e2r[0],e2l[0]); f.line(e1[3],e2l[3])
    f.step('Secondo interno piega e <b>ultima parte</b>: <b>A6, L1, B2, C2</b> e linea del fianco','Si inserisce il secondo interno piega. Infine si ricopia l’ultima parte, delimitata dai punti A sei, L uno, B due, C due e dalla linea del fianco.')
    f.poly(e3r,INK,3); f.line(e2l[0],e3r[0]); f.line(e3r[0],(F1[0]+2*PD,F1[1]))
    f.smooth(sh(SIDE,2),INK); f.line((BD+2*PD,HY),(BD+2*PD,LEN)); f.line(e2l[3],(BD+2*PD,LEN))
    return f.build()

def sagoma():
    f=RFig('Sagoma della gonna a pieghe',mirror=True)
    e1,e2r,e2l,e3r=trasf_geom()
    top=[W0,A3,e2r[0],e2l[0],e3r[0],(F1[0]+2*PD,F1[1])]
    sidec=cr_sample(sh(SIDE,2),10)
    f.step('Sagoma finale: le parti chiare sono la gonna','Ecco la sagoma finale della gonna a pieghe. Le parti chiare sono il tessuto che si vede.')
    out=top+sidec[1:]+[(BD+2*PD,LEN),(0,LEN)]
    f.poly(out,GRY,2,True,CY)
    f.step('Le <b>profondità delle pieghe</b> sono colorate in modo diverso','Le parti di colore più scuro rappresentano la profondità delle pieghe: sono i due interni piega.')
    f.poly([A3,e2r[0],e2r[1],e2r[2],e2r[3],e1[3],e1[2],e1[1]],GRY,2,True,CYD)
    f.poly([e2l[0],e3r[0],e3r[1],e3r[2],e3r[3],e2l[3],e2l[2],e2l[1]],GRY,2,True,CYD)
    f.rtext((e1[3][0]+e2r[3][0])/2,30,'interno piega',-90,WHT)
    f.rtext((e2l[3][0]+e3r[3][0])/2,30,'interno piega',-90,WHT)
    f.step('Scritte tecniche: <b>Gonna 1d</b> e <b>centro dietro DF</b>','Sulla sagoma si scrivono le indicazioni tecniche: il nome del modello, gonna uno d, e il centro dietro, che si abbrevia con D F.')
    f.text((e2r[3][0]+e2l[3][0])/2,20,'Gonna 1d',30,WHT,'middle')
    f.rtext(2.0,35,'centro dietro DF',-90,WHT)
    return f.build()

FIGS=[dict(slug='T5_MAPPA',title='Mappa della gonna a pieghe',build=mappa,voice='FIG_5_MAPPA'),
      dict(slug='T5_TRASF',title='Trasformazione della mappa',build=trasformazione,voice='FIG_5_TRASF'),
      dict(slug='T5_SAGOMA',title='Sagoma della gonna a pieghe',build=sagoma,voice='FIG_5_SAGOMA')]
