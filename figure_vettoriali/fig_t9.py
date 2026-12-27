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

# ---------- N=9  maxigonna a sirena con strascico dietro ----------
K=3.79   # px per cm nel disegno della prof (dietro)
def rm(pts,pa,pb,qa,qb): return remap(pts,pa,pb,qa,qb)

# punti del dietro (cm; A=(0,0) centro dietro in vita, x a sinistra negativo, y in basso)
A=(0,0); B=(0,105); D=(-21,105); C=(-19,-1)
E_=(0,135); F_=(-21,135); G_=(-9.8,0); H_=(-9.8,135); I_=(20,135)
L_=(0,50); M_=(-9.8,50); N_=(-21,130); O_=(-21,110); P_=(-41,110); Q_=(-21,50)
R_=(-9.8,130); S_=(R_[0]+(R_[0]-N_[0]),130)
DL=(-11.9,0); DR=(-7.7,0); APEX=(-10.6,13.7)

def waist_back(f,c=INK):
    f.poly([C,DL,(-9.8,-0.6),DR,A],c=c,w=3)
    f.line(DL,APEX,c=c,w=3); f.line(DR,APEX,c=c,w=3)

curve_CQ=[C,(-21.5,9),(-22.4,22),(-22,37),Q_]
curve_QP=smooth(rm([(80,180),(79,205),(72,250),(63,300),(50,350),(33,400),(14,444)],(80,180),(14,444),Q_,P_),by='y')
curve_PS=smooth(rm([(14,443),(20,452),(30,462),(40,470),(50,477),(60,483),(70,488),(80,492),(100,499),(122,503),(140,505),(157,505)],(14,443),(157,505),P_,S_),deg=5,n=13,by='x')
curve_MN=smooth(rm([(115,180),(113,250),(111,300),(103,400),(90,480),(83,505)],(115,180),(83,505),M_,N_),by='y')
curve_MS=smooth(rm([(115,180),(118,220),(120,250),(123,300),(127,340),(134,400),(144,460),(155,500),(157,505)],(115,180),(157,505),M_,S_),deg=4,n=11,by='y')
curve_LI=smooth(rm([(160,180),(162,220),(164,260),(171,320),(179,360),(189,400),(203,440),(220,480),(228,500),(238,528)],(160,180),(238,528),L_,I_),deg=4,n=11,by='y')
curve_NI=smooth(rm([(83,505),(99,510),(120,515),(145,520),(180,525),(210,527.5),(238,528)],(83,505),(238,528),N_,I_),deg=4,n=9,by='x')

def dietro():
    f=FX('Il tracciato del dietro')
    f.step('Si parte dalla <b>gonna base</b> e si allunga il fondo fino a <b>105 cm</b>',
      'Si parte dalla gonna base del dietro e si allunga il fondo fino a centocinque centimetri: punti B e D.')
    waist_back(f); f.pt('A',0,0,10,-10); f.pt('C',*C,-34,-8); f.pt('G',*G_,-12,-16)
    f.line(A,B,c=CEL,w=3,dash=DSH); f.poly([C,(-21.5,9),(-22.4,22),(-22,37),Q_,(-21,70),D],c=CEL,w=3,dash=DSH)
    dashes(f,D,B); f.pt('D',*D,-34,-4,GREY); f.pt('B',*B,8,-6,GREY)
    f.step('Dai punti B e D si scende di <b>30 cm</b>: punti <b>E</b> ed <b>F</b>',
      'Dai punti B e D si scende di trenta centimetri. Si fissano E ed F e si uniscono: è lo strascico.')
    dashes(f,B,E_); dashes(f,D,F_); dashes(f,F_,E_)
    f.pt('E',*E_,10,30,GREY); f.pt('F',*F_,-30,30,GREY)
    f.step('Il punto <b>G</b> è in vita, al centro della ripresa. La parallela al centro dietro <b>AE</b> dà il punto <b>H</b>',
      'Il punto G è in vita, al centro della ripresa. Da G una parallela al centro dietro AE, fino al fondo, dà il punto H.')
    dashes(f,G_,H_); f.pt('H',*H_,-10,30,GREY)
    f.step('Si prolunga <b>EF</b> di <b>20 cm</b>: punto <b>I</b>',
      'Per l’ampiezza dello strascico si prolunga EF di venti centimetri e si fissa I.')
    dashes(f,E_,I_); f.pt('I',*I_,10,28);
    f.step('Sul centro dietro si scende di <b>50 cm</b> da <b>A</b>: punto <b>L</b>, unito a <b>I</b> con una linea sinuosa',
      'Da A si scende di cinquanta centimetri: punto L, unito a I con una linea sinuosa.')
    f.pt('L',*L_,12,-6); f.line(A,L_,c=INK,w=4); f.curve(curve_LI,c=INK,w=4);
    f.step('Da <b>G</b> si scende di <b>50 cm</b>: punto <b>M</b>. Da <b>F</b> si sale di <b>5 cm</b>: punto <b>N</b>. <b>N</b> si unisce a <b>M</b> e a <b>I</b>',
      'Da G si scende di cinquanta centimetri: punto M. Da F si sale di cinque centimetri: punto N. N si unisce a M con una linea sinuosa e a I con una curva.')
    f.pt('M',*M_,-30,-6); f.pt('N',*N_,-34,-2); f.curve(curve_MN,c=INK,w=4); f.curve(curve_NI,c=INK,w=4)
    f.step('Sul fianco: da <b>D</b> si scende di <b>5 cm</b> (<b>O</b>), parallela al fondo di <b>20 cm</b> (<b>P</b>); da <b>C</b> si scende di <b>50 cm</b> (<b>Q</b>), unito a <b>P</b>',
      'Sul fianco si scende da D di cinque centimetri: punto O. Una parallela al fondo, lunga venti centimetri, dà P. Da C, in vita, si scende di cinquanta centimetri: punto Q, unito a P.')
    dashes(f,D,O_); dashes(f,O_,P_); dashes(f,Q_,(-21,105)); dashes(f,Q_,N_) if False else None
    f.pt('O',*O_,-34,30,GREY); f.pt('P',*P_,-30,-6); f.pt('Q',*Q_,-34,-4)
    f.curve(curve_CQ,c=INK,w=4); f.curve(curve_QP,c=INK,w=4)
    f.step('Il punto <b>R</b> sulla linea <b>GH</b>; la misura <b>NR</b> si riporta sul prolungamento: punto <b>S</b>, raccordato a <b>M</b> e a <b>P</b>',
      'Infine si prende il punto R sulla linea GH. La misura NR si riporta sul prolungamento e dà S. S si raccorda a M con una linea sinuosa e a P con una curva.')
    dashes(f,N_,S_); f.pt('R',*R_,-6,-12,GREY); f.pt('S',*S_,14,-12)
    f.curve(curve_MS,c=INK,w=4); f.curve(curve_PS,c=INK,w=4)
    return f.build()

# ---- davanti ----
KD=4.32
def cf(p): return ((p[0]-96)/KD,(p[1]-28)/KD)
AD=(0,0); CD=(18.75,-1.85); BD=(0,105); DD=(22.5,105); ED=(0,110); FD=(22.5,110); GD=(-20,110); HD=(42.5,110)
ID=(0,50); LD=(22.5,50)
dl=(8.1,0); dp=(9.5,-1.4); dr=(11.3,-0.7); dapex=(10.6,9.9)
cur_CL=smooth(rm([(177,20),(181,24),(184,34),(187,44),(190,60),(194,100),(194,160),(193,215)],(177,20),(193,215),CD,LD),deg=4,n=10,by='y')
cur_IG=smooth(rm([(96,212),(95,240),(93,260),(87,300),(79,340),(69,380),(56,420),(41,460),(22,500),(16,512)],(96,212),(16,512),ID,GD),deg=4,n=11,by='y')
cur_LH=smooth(rm([(193,215),(195,240),(198,260),(205,300),(213,340),(224,380),(237,420),(251,460),(269,500),(275,512)],(193,215),(275,512),LD,HD),deg=4,n=11,by='y')
hemD=[GD,(-10,111.5),(0,112.2),(11.25,112.5),(22.5,112.2),(33,111.5),HD]
def waist_front(f,c=INK):
    f.poly([AD,dl,dp,dr,CD],c=c,w=3); f.line(dl,dapex,c=c,w=3); f.line(dr,dapex,c=c,w=3)
def davanti():
    f=FX('Il tracciato del davanti')
    f.step('Gonna base del davanti: si allunga il fondo a <b>105 cm</b>',
      'Il davanti parte dalla gonna base. Il fondo si allunga fino a centocinque centimetri.')
    waist_front(f); f.pt('A',0,0,-30,-8); f.pt('C',*CD,8,-8)
    f.line(AD,BD,c=CEL,w=3,dash=DSH); f.line(LD,DD,c=CEL,w=3,dash=DSH)
    dashes(f,BD,DD); f.pt('B',*BD,-30,-6,GREY); f.pt('D',*DD,10,-6,GREY);
    f.step('Da <b>B</b> e da <b>D</b> si scende di <b>5 cm</b>: punti <b>E</b> ed <b>F</b>, per i tacchi',
      'Dai punti B e D si scende di cinque centimetri e si fissano E ed F. In questo modo la gonna è abbastanza lunga per le scarpe con il tacco.')
    dashes(f,BD,ED); dashes(f,DD,FD); dashes(f,GD,HD); f.pt('E',*ED,10,28,GREY); f.pt('F',*FD,-14,30,GREY)
    f.step('Si prolunga <b>EF</b> di <b>20 cm</b> verso l’esterno: punti <b>G</b> e <b>H</b>',
      'Per la svasatura del fondo si prolunga il segmento EF di venti centimetri verso l’esterno, da entrambe le parti. Si trovano i punti G e H.')
    f.pt('G',*GD,-12,34); f.pt('H',*HD,-6,34);
    f.step('Dal centro davanti <b>A</b> si scende di <b>50 cm</b>: punto <b>I</b>. Dal fianco <b>C</b> si scende di <b>50 cm</b>: punto <b>L</b>',
      'Per la linea a sirena si scende di cinquanta centimetri dal punto A, che è il centro davanti, e si fissa I. Si scende di cinquanta centimetri anche dal punto C, sul fianco, e si fissa L.')
    dashes(f,ID,ED); dashes(f,LD,FD); f.pt('I',*ID,-30,-6); f.pt('L',*LD,12,-6);
    f.step('<b>G</b> si unisce a <b>I</b> e <b>H</b> a <b>L</b> con linee sinuose',
      'Si unisce G con I e H con L con linee sinuose.')
    f.line(AD,ID,c=INK,w=4); f.curve(cur_CL,c=INK,w=4); f.curve(cur_IG,c=INK,w=4); f.curve(cur_LH,c=INK,w=4)
    f.step('Il fondo è una curva più lunga di <b>2,5 cm</b> al centro',
      'La linea del fondo si completa con una curva. Al centro è più lunga di due centimetri e mezzo.')
    f.curve(hemD,c=INK,w=4);
    return f.build()

# ---- sagome dietro ----
def tel_lat():
    top=[C,DL,(-9.8,-0.6)]  # C -> sommita' della ripresa (fianco)
    # telo laterale: C..Q..P sinistra; ripresa; M..S destra; fondo P..S
    left=samp(curve_CQ)+samp(curve_QP)[1:]
    hem=samp(curve_PS)
    right_dart=[DL,APEX]
    right=samp(curve_MS)
    # contorno: C -> DL -> apex -> M -> S -> (fondo a ritroso) P -> Q -> C
    return [C,DL,APEX]+right+hem[::-1][1:]+left[::-1][1:-1]
def tel_cen(dx=0):
    left=samp(curve_MN); hem=samp(curve_NI); right=samp(curve_LI)
    return [(x+dx,y) for x,y in [DR,A,L_]+right[1:]+hem[::-1][1:]+left[::-1][1:]+[APEX]]
def sagome_dietro():
    f=FX('Le sagome del dietro'); X=48; f.pad=24
    f.step('Dalla mappa si estrae il <b>telo laterale</b> del dietro',
      'Dalla mappa di trasformazione si estraggono le sagome del dietro. La prima è il telo laterale, dal fianco alla linea della ripresa.')
    f.poly(tel_lat(),c=INK,w=3,closed=True,fill=SAG)
    f.rtext(-18.0,76,'DF',-90)
    f.rtext(-21.5,107.5,'Gonna 1h',0,anchor='middle',size=30); f.rtext(-21.5,114,'Telo laterale',0,anchor='middle',size=30)
    f.step('Poi il <b>telo centrale</b> del dietro, con il centro dietro',
      'La seconda sagoma è il telo centrale del dietro.')
    f.poly(tel_cen(X),c=INK,w=3,closed=True,fill=SAG)
    f.rtext(-6.4+X,76,'DF',-90)
    f.rtext(-1.6+X,121.5,'Gonna 1h',0,anchor='middle',size=30); f.rtext(-1.6+X,128,'Telo centrale',0,anchor='middle',size=30)
    f.step('Su ogni sagoma si segna il <b>drittofilo</b> (<b>DF</b>), cioè la direzione del filo del tessuto',
      'Su ogni sagoma si riporta il drittofilo, che si scrive D F. È la direzione del filo del tessuto.')
    f.line((-16.2,37.2),(-16.2,86.5),c='#1F4E6B',w=4); f.line((-4.4+X,37.2),(-4.4+X,86.5),c='#1F4E6B',w=4)
    return f.build()
def sagoma_davanti():
    f=FX('La sagoma del davanti')
    f.step('La sagoma del <b>davanti</b> è il contorno del tracciato, in un solo pezzo',
      'Il davanti è composto da due teli uniti lungo il centro, quindi la sagoma è un pezzo solo.')
    poly=[AD,dl,dapex,dr,CD]+samp(cur_CL)[1:]+samp(cur_LH)[1:]+samp(hemD)[::-1][1:]+samp(cur_IG)[::-1][1:-1]
    f.poly(poly,c=INK,w=3,closed=True,fill=SAG)
    f.step('Si riporta il <b>drittofilo</b> (<b>DF</b>) e la scritta tecnica',
      'Sulla sagoma si segna il drittofilo, cioè la direzione del filo del tessuto. Si scrive anche il nome del pezzo: davanti.')
    f.line((7.4,21.9),(7.4,67.7),c='#1F4E6B',w=4); f.rtext(6.7,60.2,'DF',-90)
    f.step('Il nome del pezzo: <b>Gonna 1h</b>, davanti',
      'Si scrive il nome del pezzo: Gonna uno h, davanti.')
    f.rtext(10.5,95,'Gonna 1h',0); f.rtext(10.5,101.5,'Davanti',0)
    return f.build()
FIGS=[dict(slug='T9_dietro',title='Il tracciato del dietro',build=dietro,voice='FIG_9_DIETRO'),
      dict(slug='T9_davanti',title='Il tracciato del davanti',build=davanti,voice='FIG_9_DAVANTI'),
      dict(slug='T9_sagome_dietro',title='Le sagome del dietro',build=sagome_dietro,voice='FIG_9_SAGOMEDIETRO'),
      dict(slug='T9_sagoma_davanti',title='La sagoma del davanti',build=sagoma_davanti,voice='FIG_9_SAGOMADAVANTI')]
