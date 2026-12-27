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

# ---------- N=12  gonna a quattro teli ----------
UA=21; Lh=58; HIP=94; WAIST=68
A1=(0,0); A_=(HIP/4,0); A2=(HIP/8,0)
A3=(A2[0]-WAIST/8,0); A4=(A2[0]+WAIST/8,0)
B1=(0,UA-3); B_=(HIP/4,UA-3); C1=(0,Lh); C_=(HIP/4,Lh); C2=(HIP/8,Lh)
C3=(-3,Lh); C4=(HIP/4+3,Lh)
dfl=Lh   # drittofilo A2-C2
def along(p,q,t):
    d=math.hypot(q[0]-p[0],q[1]-p[1]); return (p[0]+(q[0]-p[0])*t/d,p[1]+(q[1]-p[1])*t/d)
_mm=0.5
_l1=math.hypot(B1[0]-A3[0],B1[1]-A3[1]); C5=along(B1,C3,dfl-_mm-_l1)
_l2=math.hypot(B_[0]-A4[0],B_[1]-A4[1]); C6=along(B_,C4,dfl-_mm-_l2)
hem=[(C5[0]+(C6[0]-C5[0])*i/10, C2[1]+(C5[1]-C2[1])*((C5[0]+(C6[0]-C5[0])*i/10-C2[0])/(C5[0]-C2[0]))**2) for i in range(11)]   # arco (parabola) per C5, C2, C6
def tracciato():
    f=FX('Il tracciato del singolo telo')
    f.step('<b>Impostazione</b>: angolo retto con origine <b>A</b>; livello bacino <b>B</b> a <b>18 cm</b> (unità antropometrica – 3 cm); lunghezza gonna <b>C</b> a <b>58 cm</b>',
      'Si traccia un angolo retto con origine in A. Il livello del bacino, B, è a diciotto centimetri, cioè l’unità antropometrica meno tre. La lunghezza della gonna, C, è cinquantotto centimetri.')
    dashes(f,A_,B_); dashes(f,B_,C_); f.pt('A',*A_,10,-8,GREY); f.pt('B',*B_,10,-4); f.pt('C',*C_,-8,40,GREY)
    f.step('<b>Larghezza bacino</b>: <b>B-B1</b> è un quarto della circonferenza bacino (23,5 cm). Per <b>B1</b> la parallela ad <b>AC</b> dà <b>A1</b> e <b>C1</b>',
      'Il segmento B B uno è un quarto della circonferenza del bacino. Per B uno una parallela ad A C dà A uno, in alto, e C uno, sul fondo.')
    dashes(f,B_,B1); dashes(f,A1,C1); dashes(f,A1,A_); dashes(f,C1,C_)
    f.pt('A1',*A1,-52,-8,GREY); f.pt('B1',*B1,-52,-4); f.pt('C1',*C1,-6,40)
    f.step('<b>Drittofilo</b>: i punti medi <b>A2</b> (su A-A1) e <b>C2</b> (su C-C1). La linea che li unisce è il drittofilo del telo',
      'I punti medi A due e C due, uniti da una linea, danno il drittofilo del telo.')
    dashes(f,A2,C2); f.pt('A2',*A2,-20,-12); f.pt('C2',*C2,-20,40)
    f.step('<b>Larghezza vita</b>: da <b>A2</b>, <b>A3</b> e <b>A4</b> a 1/8 della circonferenza vita per parte. <b>A3</b> si unisce a <b>B1</b>, <b>A4</b> a <b>B</b>',
      'Da A due, a destra e a sinistra, si fissano A tre e A quattro, a un ottavo della circonferenza vita ciascuno. A tre si unisce a B uno e A quattro a B.')
    f.pt('A3',*A3,-22,-12); f.pt('A4',*A4,-22,-12)
    f.line(A3,A4,c=INK,w=4); f.line(A3,B1,c=INK,w=4); f.line(A4,B_,c=INK,w=4)
    f.step('<b>Svasatura del fondo</b>: da <b>C1</b> si esce di <b>3 cm</b> (<b>C3</b>) e da <b>C</b> di <b>3 cm</b> (<b>C4</b>). Si unisce <b>C3</b> con <b>B1</b> e <b>C4</b> con <b>B</b>',
      'Da C uno si esce di tre centimetri: C tre. Da C si esce di tre centimetri: C quattro. La misura varia con l’ampiezza desiderata. Poi C tre si unisce a B uno e C quattro a B.')
    dashes(f,C3,C4); f.pt('C3',*C3,-34,40,GREY); f.pt('C4',*C4,-2,40,GREY)
    f.line(B1,C3,c=INK,w=3,dash='4 6'); f.line(B_,C4,c=INK,w=3,dash='4 6')
    f.step('<b>Raccordo del fondo</b>: la misura del drittofilo A2-C2, diminuita di qualche millimetro, si riporta sulle linee oblique: punti <b>C5</b> e <b>C6</b>. Il fondo è una curva <b>C5, C2, C6</b>',
      'Per compensare l’allungamento del tessuto in sbieco, la misura del drittofilo si riporta sulle linee oblique, diminuita di qualche millimetro: C cinque e C sei. Il fondo è una curva che unisce C cinque, C due e C sei.')
    f.line(B1,C5,c=INK,w=4); f.line(B_,C6,c=INK,w=4); f.curve(hem,c=INK,w=4)
    f.pt('C5',*C5,-52,-4); f.pt('C6',*C6,6,-4)
    return f.build()
def sagoma12():
    f=FX('La sagoma del singolo telo')
    f.step('La <b>sagoma del singolo telo</b>: il contorno nuovo, con la vita, i fianchi svasati e il fondo curvo',
      'Si estrae la sagoma del singolo telo. Ha la vita stretta, i fianchi svasati e il fondo curvo.')
    pl=[A3,A4,C6]+samp([C6,C2,C5],8)[1:]+[B1] if False else None
    hemp=samp(hem,10)
    pts=[A3,A4,B_,C6]+hemp[::-1][1:-1]+[C5,B1]
    # ordine: A3 -> A4 -> B -> C6 -> fondo -> C5 -> B1 -> A3
    hemrev=samp(hem[::-1],4)
    pts=[A3,A4,B_,C6]+hemrev[1:-1]+[C5,B1]
    f.poly(pts,c=INK,w=3,closed=True,fill=SAG)
    f.step('Si segna il <b>drittofilo DF</b>',
      'Sulla sagoma si riporta la linea del drittofilo.')
    f.line(A2,C2,c='#3B6E8F',w=3); f.rtext(A2[0]-1.0,45.4,'DF',-90)
    f.step('Il nome del pezzo: <b>Gonna 4</b>',
      'Si scrive il nome del pezzo: Gonna quattro.')
    f.rtext(A2[0]+6.2,29,'Gonna 4',0)
    return f.build()
FIGS=[dict(slug='T12_telo',title='Il tracciato del singolo telo',build=tracciato,voice='FIG_12_TELO'),
      dict(slug='T12_sagoma',title='La sagoma del singolo telo',build=sagoma12,voice='FIG_12_SAGOMA')]
