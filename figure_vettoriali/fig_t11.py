from figlib import *
import math
GREY='#555B66'; SAG='#5BC4F2'; DSH='10 8'
class FX(Fig):
    """Fig con testo ruotato (rtext) e tutto cio' che serve ai cartamodelli"""
    def __init__(s,t=''):
        Fig.__init__(s,t); s.rt={}
    def rtext(s,x,y,t,rot=-90,c='#FFFFFF',anchor='middle',size=30):
        s.rt.setdefault(len(s.steps)-1,[]).append((x,y,t,rot,c,anchor,size))
    def build(s):
        steps,fr,say=Fig.build(s)
        x0,y0,x1,y1=s._bbox(); S=s.S
        ox=s.W/2-(x0+x1)/2*S; oy=s.H/2-(y0+y1)/2*S+10
        for i,lst in s.rt.items():
            g=''
            for x,y,t,rot,c,an,sz in lst:
                X=ox+x*S; Y=oy+y*S
                g+=f'<text x="{X:.1f}" y="{Y:.1f}" transform="rotate({rot} {X:.1f} {Y:.1f})" font-family="FigB" font-size="{sz}" fill="{c}" text-anchor="{an}">{t}</text>'
            steps[i]['svg']+=g
        return steps,fr,say
def remap(pts,pa,pb,qa,qb):
    """porta i punti (px) con pa->qa e pb->qb (trasformazione per assi: scala+traslazione)"""
    sx=(qb[0]-qa[0])/(pb[0]-pa[0]); sy=(qb[1]-qa[1])/(pb[1]-pa[1])
    return [(qa[0]+(x-pa[0])*sx, qa[1]+(y-pa[1])*sy) for x,y in pts]
def cv(K,o):
    return lambda p:((p[0]-o[0])/K,(p[1]-o[1])/K)
def sagoma(f,pts,curves=(),c=INK):
    """riempie di celeste una sagoma: pts = poligono (lista di punti, i tratti curvi gia' campionati)"""
    f.poly(pts,c=c,w=3,closed=True,fill=SAG)
def samp(pts,n=24,closed=False):
    """campiona la curva morbida di figlib (Catmull-Rom) in una polilinea per usarla dentro un poligono"""
    P=list(pts); out=[]
    Q=[P[0]]+P+[P[-1]]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1],Q[i],Q[i+1],Q[i+2]
        for k in range(n):
            t=k/n; t2=t*t; t3=t2*t
            out.append(tuple(0.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    out.append(P[-1]); return out
def dashes(f,a,b): f.line(a,b,c=RED,w=3,dash=DSH)
def smooth(pts,deg=3,n=9,by='y'):
    """leviga una curva misurata: polinomio x=f(y) (o y=f(x)) e ricampionamento regolare, estremi esatti"""
    import numpy as np
    P=np.array(pts,float); i,j=(1,0) if by=='y' else (0,1)
    co=np.polyfit(P[:,i],P[:,j],deg); t=np.linspace(P[0,i],P[-1,i],n)
    v=np.polyval(co,t); v[0]=P[0,j]; v[-1]=P[-1,j]
    return [tuple(p) for p in (zip(v,t) if by=='y' else zip(t,v))]

# ---------- N=11  gonna corta con maxi volant anteriore ----------
K=8.4
c11=lambda p:((p[0]-21)/K,(p[1]-35)/K)
top=[c11(p) for p in [(21,35),(80,32),(130,27),(168,19),(179,16)]]
rside=[c11(p) for p in [(179,16),(200,55),(215,100),(226,150),(233,200),(246,300),(255,380),(263,440)]]
hem11=[c11(p) for p in [(21,459.5),(44,460),(84,460),(124,457),(164,454),(204,449),(244,443),(262,440)]]
d_left=[c11((21,459.5)),c11((21,525))]
d_bot=[c11(p) for p in [(21,525),(100,524),(200,516),(250,506),(272,501)]]
d_inner1=[c11(p) for p in [(168,19),(190,50),(205,100),(216,150)]]
d_notch=[c11(p) for p in [(216,150),(212,157),(212,163),(218,165)]]
d_inner2=[c11(p) for p in [(218,165),(222,200),(232,300),(246,400),(256,470),(262,505)]]
d_outer=[c11((263,440)),c11((272,502))]
dart1=[c11((80,32)),c11((82,56))]; dart2=[c11((109,29)),c11((111,53))]
def davanti11():
    f=FX('Il tracciato del davanti')
    f.step('Si parte dalla <b>gonna con piccola svasatura</b> (scheda 1a): vita, riprese, fianco e fondo',
      'Il tracciato si ottiene dalla gonna con piccola svasatura, quella della scheda uno a. Ci sono la vita, le riprese, il fianco e il fondo.')
    f.curve(top,c=INK,w=3); f.line(*dart1,c=INK,w=3); f.line(*dart2,c=INK,w=3)
    f.line(c11((21,35)),c11((21,459.5)),c=INK,w=4)
    f.curve(d_inner1,c=RED,w=3,dash=DSH); f.poly(d_notch,c=RED,w=3,dash=DSH); f.curve(d_inner2,c=RED,w=3,dash=DSH)
    dashes(f,*d_left); f.curve(d_bot,c=RED,w=3,dash=DSH)
    f.step('<b>Accorciamento</b>: il fondo si porta a <b>50 cm</b>',
      'Primo cambiamento: l’accorciamento. Si riduce la lunghezza sul fondo e la si porta a cinquanta centimetri.')
    f.curve(hem11,c=INK,w=4)
    f.step('<b>Allargamento dei fianchi</b>: <b>2 cm</b> per lato, in tutto <b>4 cm</b> di vestibilità sui fianchi',
      'Secondo cambiamento: si allargano i fianchi. Si aggiungono due centimetri per lato, in tutto quattro centimetri di vestibilità sui fianchi.')
    f.curve(rside,c=INK,w=4); dashes(f,*d_outer)
    f.step('<b>Mappa di trasformazione</b>: la maggiore entità in vita è raccolta in <b>pieghe a sbuffo</b>, nella zona delle riprese',
      'Terzo cambiamento: la mappa di trasformazione. La maggiore entità che risulta in vita viene raccolta in piccole pieghe a sbuffo, nella zona delle riprese.')
    f.line(*dart1,c=RED,w=5); f.line(*dart2,c=RED,w=5)
    return f.build()
def sagoma11():
    f=FX('La sagoma del davanti')
    f.step('La <b>sagoma del davanti</b> è il contorno nuovo del tracciato, senza le linee tratteggiate',
      'La sagoma del davanti è il contorno nuovo del tracciato: fondo a cinquanta centimetri e fianchi allargati. Le linee tratteggiate non si usano.')
    pl=samp(top,6)+samp(rside,6)[1:]+samp(hem11[::-1],6)[1:]
    f.poly(pl,c=INK,w=3,closed=True,fill=SAG)
    f.step('Il <b>centro davanti</b> è il lato dritto a sinistra',
      'Il lato dritto è il centro davanti.')
    f.line(top[0],c11((21,459.5)),c=INK,w=6)
    f.step('Il <b>fianco</b> è allargato di 2 cm; la cerniera è sul fianco e arriva fino al termine della cintura',
      'Il fianco è allargato di due centimetri. La cerniera è sul fianco e prosegue fino al termine della cintura.')
    f.curve(rside,c=INK,w=6)
    return f.build()

# ---- il volant ----
R11=33.5
def cerchio():
    f=FX('Il volant: la circonferenza')
    f.step('Si punta il compasso nel punto <b>A</b>, il centro del cerchio',
      'Il volant richiede tessuto doppio. Si punta il compasso nel punto centrale A, che è il punto medio del diametro.')
    f.pt('A',0,0,-32,34,GREY); f.line((-0.8,0),(0.8,0),c=INK,w=3)
    f.step('Apertura del compasso: <b>33,5 cm</b> (il raggio)',
      'Il compasso si apre di trentatré centimetri e mezzo. Questa è la misura del raggio.')
    f.line((0,0),(R11*math.cos(math.radians(-35)),R11*math.sin(math.radians(-35))),c=RED,w=3,dash=DSH)
    f.text(R11*0.5*math.cos(math.radians(-35))+1.5,R11*0.5*math.sin(math.radians(-35))+6,'33,5 cm',c=RED)
    f.step('Si traccia la circonferenza',
      'Si traccia la circonferenza.')
    f.circle(0,0,R11,c=INK,w=3)
    f.step('Il diametro <b>BC</b> misura <b>67 cm</b>: la lunghezza della gonna (50 cm) più un terzo (circa 17 cm), per la ricaduta del volant',
      'I punti B e C sono le estremità del diametro. Il diametro è lungo sessantasette centimetri. Si ottiene sommando alla lunghezza della gonna, cinquanta centimetri, un terzo della stessa, circa diciassette centimetri, per permettere la ricaduta del volant.')
    f.line((0,-R11),(0,R11),c=INK,w=3); f.pt('B',0,-R11,-8,-14,GREY); f.pt('C',0,R11,-8,40,GREY)
    f.text(2,-R11*0.55,'67 cm',c=GRN)
    return f.build()
def piega():
    f=FX('Il volant: piegatura e divisione')
    D_=(0,-R11+2*R11/3); E_=(0,-R11+4*R11/3)
    Dy=-R11+R11*2/3; Dy=-R11+ (2*R11)/3
    Dp=(0,-R11/3); Ep=(0,R11/3)
    Fp=(-math.sqrt(R11**2-(R11/3)**2),-R11/3)
    f.step('Si <b>piega il cerchio</b> lungo il diametro <b>BC</b>',
      'Si piega il cartamodello sulla linea del diametro, B C. Resta un semicerchio.')
    f.arc(0,0,R11,-90,-270,c=INK,w=3); f.line((0,-R11),(0,R11),c=INK,w=3)
    f.pt('B',0,-R11,12,-8,GREY); f.pt('C',0,R11,12,32,GREY)
    f.step('Si divide il diametro in <b>3 segmenti uguali</b>: <b>BD</b>, <b>DE</b>, <b>EC</b>',
      'Si divide il diametro in tre segmenti uguali: B D, D E ed E C. A è il centro, tra D ed E.')
    for nm,p in (('D',Dp),('A',(0,0)),('E',Ep)):
        f.line((-1.2,p[1]),(1.2,p[1]),c=INK,w=3); f.text(2.4,p[1]+1.2,nm,c=GREY)
    f.step('Da <b>D</b> si traccia la <b>perpendicolare</b> al diametro fino alla circonferenza: punto <b>F</b>',
      'Dal punto D si traccia un segmento perpendicolare al diametro, fino a incontrare la circonferenza nel punto F.')
    f.line(Dp,Fp,c=INK,w=3); f.pt('F',*Fp,-30,-12,GREY)
    f.step('La sezione <b>B-D-F</b> è lo <b>sviluppo di un cono</b>',
      'La sezione ottenuta, in alto, rappresenta lo sviluppo di un cono.')
    f.arc(0,0,R11,-90,-180+math.degrees(math.asin((R11/3)/R11)),c=RED,w=5)
    f.step('Si <b>cuce</b> lungo il tratto <b>DF</b>',
      'Si esegue una cucitura lungo il tratto D F.')
    f.text(-R11*0.45,-R11/3-1.5,'cucitura',c=GREY,anchor='middle')
    return f.build()
def coni():
    k=6.0; u=lambda p:(p[0]/k,p[1]/k)
    def arrow(a,b,L=11,W=4.5):
        d=math.hypot(b[0]-a[0],b[1]-a[1]); ux,uy=(b[0]-a[0])/d,(b[1]-a[1])/d
        base=(b[0]-ux*L,b[1]-uy*L); n=(-uy*W,ux*W)
        f.line(u(a),u(base),c=INK,w=3)
        f.poly([u(b),u((base[0]+n[0],base[1]+n[1])),u((base[0]-n[0],base[1]-n[1]))],c=INK,w=2,closed=True,fill=INK)
    f=FX('Il volant: si aprono i coni')
    f.step('Si aprono i coni ottenuti. In alto il cono con la punta <b>D</b>',
      'Si aprono i coni ottenuti. In alto c’è il cono con la punta D.')
    D_=u((208,117)); L1=u((116,190)); R1=u((302,189)); B_=u((208,207))
    f.poly([L1,D_,R1],c=INK,w=3); f.curve([L1,u((160,203)),B_,u((256,203)),R1],c=INK,w=3)
    f.text(*D_,'D',c=GREY,dx=12,dy=-14); f.text(*B_,'B',c=GREY,dx=-8,dy=-12)
    f.step('<b>Parte alta fissata alla gonna</b>',
      'La parte alta si fissa alla gonna, mediante cucitura a mano o a macchina, lungo il tratto D E, partendo dalla cintura nella zona della ripresa.')
    f.text(*u((256,98)),'Parte alta fissata',c=GREY); f.text(*u((256,98)),'alla gonna',c=GREY,dy=40)
    arrow((255,107),(214,118))
    f.step('Sotto, i due lembi aperti, uniti nel punto <b>F</b>',
      'Sotto si vedono i due lembi, aperti. Sono uniti nel punto F, sotto B.')
    Fp=u((209,279)); Ar=u((50,235)); Br=u((369,236))
    f.line(B_,Fp,c=INK,w=3); f.text(*Fp,'F',c=GREY,dx=-8,dy=34)
    f.curve([L1,u((125,225)),u((150,257)),Fp],c=INK,w=3); f.curve([R1,u((290,230)),u((260,264)),Fp],c=INK,w=3)
    f.line(L1,Ar,c=INK,w=3); f.line(R1,Br,c=INK,w=3)
    f.curve([Ar,u((70,232)),u((110,243)),u((160,266)),Fp,u((255,266)),u((300,245)),u((340,232)),Br],c=INK,w=3)
    f.curve([Ar]+[u(p) for p in [(58,256),(68,272),(80,288),(94,304),(112,320),(136.5,336),(150,342),(160,346),(180,351),(200,353),(220,353),(240,350),(260,345),(281.5,336),(295,328),(306,320),(316,312),(324,304),(338,288),(350,272),(358,256)]]+[Br],c=INK,w=3)
    f.text(*u((209.5,353)),'C',c=GREY,dx=-8,dy=40)
    f.step('<b>Cucitura con i due lembi in aperto</b>',
      'La cucitura si fa con i due lembi in aperto.')
    f.text(*u((10,138)),'Cucitura con i due',c=GREY); f.text(*u((10,138)),'lembi in aperto',c=GREY,dy=36)
    arrow((75,168),(205,237))
    return f.build()
FIGS=[dict(slug='T11_davanti',title='Il tracciato del davanti',build=davanti11,voice='FIG_11_DAVANTI'),
      dict(slug='T11_sagoma_davanti',title='La sagoma del davanti',build=sagoma11,voice='FIG_11_SAGOMA'),
      dict(slug='T11_cerchio',title='Il volant: la circonferenza',build=cerchio,voice='FIG_11_CERCHIO'),
      dict(slug='T11_piega',title='Il volant: piegatura e divisione',build=piega,voice='FIG_11_PIEGA'),
      dict(slug='T11_coni',title='Il volant: si aprono i coni',build=coni,voice='FIG_11_CONI')]
