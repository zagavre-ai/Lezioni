"""Argomento 6: minigonna a portafoglio con baschina asimmetrica (PDF pp. 25-28). Lunghezza finita 42 cm (UA x 2)."""
from sk_base import *

# ================= DIETRO =================
PD_=base('dietro'); BDd=PD_['BD']
W0=PD_['A1']; F1=PD_['F1']; G1=PD_['G1']; G2=PD_['G2']; GM=PD_['G']; APX=PD_['I']
PEAK=(GM[0],GM[1]-0.6)
SIDE_D=cr_sample(PD_['side'],14)
HIP=UA-3.0
B=(0,58.0); Dh=(BDd-1,58.0); B1=(0,42.0)
D1=(BDd-(BDd-(BDd-1))*(42-HIP)/(58-HIP),42.0)      # fianco (retta bacino-fondo) a 42 cm
A1p=(0,W0[1]+5.0)                                  # 5 cm sotto A
uW=(F1[0]-W0[0],F1[1]-W0[1])
A1q=(A1p[0]+uW[0],A1p[1]+uW[1])                    # direzione parallela alla vita
C1=curve_line_inter(SIDE_D,A1p,A1q)
Ee=curve_line_inter([G2,APX],A1p,A1q); Ff=curve_line_inter([G1,APX],A1p,A1q)   # E1, F1

def dietro_outline(f,upto=42.0):
    f.poly([W0,G1,PEAK,G2,F1],INK,3)
    f.smooth(PD_['side'],INK)
    f.line((BDd,HIP),D1,INK,3); f.line(W0,B1,INK,3)
    f.line((BDd,HIP),(BDd-0.8,HIP),INK,2)      # tacca del livello bacino
    f.poly([G1,APX,G2],INK,2)                   # ripresa

def dietro():
    f=RFig('Mappa del dietro',mirror=True)
    f.step('Si copia il tracciato della <b>gonna base</b> con la ripresa <b>E-F-G</b>','Si copia il tracciato del dietro della gonna base. La ripresa ha i punti E ed F in alto e il punto G in basso.')
    dietro_outline(f)
    f.pt('A',*W0,12,-10); f.pt('C',*F1,-30,-12); f.pt('E',*G2,-32,-12); f.pt('F',*G1,10,-14); f.pt('G',*APX,-10,40)
    f.step('Lunghezza: da <b>B</b> si sale di <b>16 cm</b> (<b>B1</b>); retta parallela al bacino fino a <b>D1</b>','Per la lunghezza della gonna si sale di sedici centimetri dal punto B sul segmento A B e si fissa il punto B uno. Poi si traccia una retta parallela al livello del bacino fino al fianco, nel punto D uno. La lunghezza finita è quarantadue centimetri.')
    f.line(B1,D1,INK,3)
    f.line(B1,B,RED,3,'10 7'); f.line(D1,Dh,RED,3,'10 7'); f.line(B,Dh,RED,3,'10 7')
    f.pt('B1',*B1,12,8); f.pt('D1',*D1,-52,8); f.pt('B',*B,12,8); f.pt('D',*Dh,-34,10)
    f.step('Paramontura: da <b>A</b> si scende di <b>5 cm</b> (<b>A1</b>)','Per la paramontura, si scende di cinque centimetri dal punto A e si fissa il punto A uno.')
    f.pt('A1',*A1p,12,10)
    f.step('Retta parallela alla vita da <b>A1</b> fino al fianco (<b>C1</b>) e alla ripresa (<b>E1</b>, <b>F1</b>)','Da A uno si traccia una retta parallela al livello della vita. Arriva al fianco, nel punto C uno, e incontra la ripresa nei punti E uno ed F uno.')
    f.line(A1p,C1,INK,3)
    f.pt('C1',*C1,-52,10); f.pt('E1',*Ee,-46,36); f.pt('F1',*Ff,10,36)
    f.step('Segno del drittofilo','Sulla mappa si riporta anche il segno del drittofilo, cioè la direzione del filo del tessuto.')
    f.line((9.9,23),(9.9,32.5),INK,2); f.line((9.9,32.5),(9.2,32.5),INK,2)
    return f.build()

# ---- sagome estratte (dietro)
def rotate_side(pts):
    phi=ang(APX,G1)-ang(APX,G2)
    return [rot(p,APX,phi) for p in pts]
def sagome_dietro():
    f=RFig('Sagome del dietro',mirror=True)
    ox,oy=30.0,0.0                       # paramontura a sinistra (sullo schermo)
    sd=SIDE_D[SIDE_D.index(F1) if F1 in SIDE_D else 0:]
    side_to_c1=[p for p in SIDE_D if p[1]<C1[1]]+[C1]
    par=[W0,G1,PEAK,G2,F1]+side_to_c1[1:]+[A1p]
    f.step('<b>Paramontura interna</b> con la ripresa originale, estratta dalla mappa','Dalla mappa si estrae la paramontura interna, con la ripresa originale ancora aperta.')
    f.poly(shift(par,ox,oy+0),INK,3,True,'none')
    f.line((G1[0]+ox,G1[1]+oy),(Ff[0]+ox,Ff[1]+oy),INK,2); f.line((G2[0]+ox,G2[1]+oy),(Ee[0]+ox,Ee[1]+oy),INK,2)
    f.line((2.0+ox,A1p[1]-2.4+oy),(2.0+ox,A1p[1]-0.6+oy),INK,2)
    f.step('Si <b>chiude la ripresa</b>: <b>F</b> accanto a <b>E</b>, <b>F1</b> accanto a <b>E1</b>; sagoma rimodellata','Si immagina di chiudere la ripresa: il punto F si accosta al punto E, e il punto F uno al punto E uno. I punti si raccordano con linee armoniche. Si ottiene la sagoma della paramontura rimodellata.')
    oy2=15.0
    sidep=side_to_c1
    rs=rotate_side([F1]+sidep[1:]+[Ee])
    clo=[W0,G1]+rs+[Ff,A1p]
    f.poly(shift(clo,ox,oy2),GRY,2,True,CY)
    f.rtext(1.2+ox,A1p[1]*0.55+oy2,'DF',-90,WHT,30)
    f.step('<b>Sagoma del dietro</b>: <b>Gonna 1e</b>, centro dietro <b>DF</b>','Sul dietro si scrive il nome del modello, gonna uno e, e il centro dietro, che si abbrevia con D F. La ripresa del dietro rimane aperta. Sul fianco c’è la tacca del livello bacino.')
    d=[W0,G1,APX,G2,F1]+[p for p in SIDE_D[1:]]+[(BDd,HIP),D1,B1]
    f.poly(d,GRY,2,True,CY)
    f.line((BDd,HIP),(BDd-0.8,HIP),WHT,3)
    f.text(9,26,'Gonna 1e',30,WHT,'middle')
    f.rtext(1.5,33,'centro dietro DF',-90,WHT,28)
    return f.build()

# ================= DAVANTI =================
PF=base('davanti'); BDf=PF['BD']
FW=PF['A1']; FF1=PF['F1']
FS=PF['side']; FSS=cr_sample(FS,14)
FG1=PF['G1']; FG2=PF['G2']; FGM=PF['G']; FAP=PF['I']       # ripresa del davanti (lato destro della mappa)
HIPf=UA-3.0
L58=58.0; L42=42.0
def hx(p): return (-p[0],p[1])
A_=hx(FF1); C_=FF1
A1d=(-x_at_y(PF,16.0),16.0); C1d=(x_at_y(PF,8.0),8.0)
M_=FAP                                  # apice della ripresa destra (sulla linea della baschina)
Hap=hx(FAP)                             # apice della ripresa sinistra
# prolungamento dell'asse G-H sinistro fino alla linea della baschina (altezza di A1: 16 cm)
axis_dir=(FAP[0]-FGM[0],FAP[1]-FGM[1])
H1=(-(FGM[0]+axis_dir[0]*(16.0-FGM[1])/axis_dir[1]),16.0)
BAS=[A1d,(-17.8,16.1),H1,(-5.8,15.2),(0,14.2),(5.6,12.4),M_,(16.5,9.0),C1d]
Npt=(M_[0],L42)
def d_left(): return dict(E=hx(FG2),F=hx(FG1),G=(-FGM[0],FGM[1]),H=Hap)
def davanti_outline(f,hem=L42):
    for sg in (1,-1):
        sx=lambda p:(sg*p[0],p[1])
        g1,g2,gm,ap=sx(FG1),sx(FG2),sx(FGM),sx(FAP)
        f.poly([sx((0,FW[1])),g1,(gm[0],gm[1]-0.6),g2,sx(FF1)] if sg==1 else [sx((0,FW[1])),g1,(gm[0],gm[1]-0.6),g2,sx(FF1)],INK,3)
        f.smooth([sx(p) for p in FS],INK)
        f.line(sx((BDf,HIPf)),sx((BDf,hem)),INK,3)
        f.line(sx((BDf,HIPf)),sx((BDf-0.8,HIPf)),INK,2)
        f.poly([g1,ap,g2],INK,2)
def davanti():
    f=RFig('Mappa del davanti')
    f.step('Tracciato <b>intero</b> della gonna base: parte destra e sinistra unite al centro','Si parte dal tracciato intero del davanti della gonna base, con la parte destra e la parte sinistra unite al centro. Il punto A è la vita sul fianco sinistro, il punto C la vita sul fianco destro.')
    davanti_outline(f,58.0)
    f.pt('A',*A_,-30,-12); f.pt('C',*C_,10,-12)
    f.pt('E',*hx(FG2),-32,-12); f.pt('F',*hx(FG1),6,-14); f.pt('G',-FGM[0],FGM[1]-0.6,-12,-52); f.pt('H',*Hap,10,30)
    f.pt('I',*FG1,-22,-14); f.pt('L',*FG2,10,-14); f.pt('M',*FAP,12,30)
    f.pt('B',-BDf,58.0,-34,10); f.pt('D',BDf,58.0,12,10)
    f.line((-BDf,58),(BDf,58),INK,2,'8 6')
    f.step('Lunghezza: da <b>B</b> si sale di <b>16 cm</b> (<b>B1</b>); retta parallela fino a <b>D1</b> sul fianco','Per la lunghezza si sale di sedici centimetri dal punto B e si fissa il punto B uno. Si traccia una linea parallela fino al punto D uno sul fianco. La lunghezza finita è quarantadue centimetri, cioè UA, unità antropometrica, per due.')
    f.line((-BDf,L42),(BDf,L42),INK,3)
    f.line((-BDf,L42),(-BDf,58),RED,3,'10 7'); f.line((BDf,L42),(BDf,58),RED,3,'10 7'); f.line((-BDf,58),(BDf,58),RED,3,'10 7')
    f.pt('B1',-BDf,L42,-52,-8); f.pt('D1',BDf,L42,12,-8)
    f.step('Baschina: <b>A1</b> a <b>16 cm</b> da <b>A</b>, <b>C1</b> a <b>8 cm</b> da <b>C</b>; linea <b>C1-M-A1</b>','Per la baschina si scende di sedici centimetri dal punto A sulla linea A B e si fissa A uno. Si scende di otto centimetri dal punto C sulla linea C D e si fissa C uno. Poi si uniscono i punti C uno, M e A uno con una linea adeguata.')
    f.smooth(BAS,INK,3)
    f.pt('A1',*A1d,-52,10); f.pt('C1',*C1d,12,-4)
    f.step('Da <b>G</b> si prolunga <b>GH</b> fino alla baschina: punto <b>H1</b>','Dal punto G si prolunga il segmento G H fino a incontrare la linea della baschina nel punto H uno.')
    f.line((-FGM[0],FGM[1]),H1,RED,2,'8 6'); f.pt('H1',*H1,10,36)
    f.step('Riprese chiuse sulla mappa: <b>E</b> e <b>F</b> con <b>H1</b>, <b>I</b> e <b>L</b> con <b>M</b>','Nella mappa di trasformazione le riprese si chiudono. I punti E ed F si congiungono con H uno. I punti I ed L si congiungono con M.')
    f.line(hx(FG2),H1,RED,3); f.line(hx(FG1),H1,RED,3)
    f.step('Apertura del portafoglio: da <b>M</b> una retta parallela al centro davanti fino al fondo (<b>N</b>)','L’apertura del portafoglio si ottiene partendo dal punto M e scendendo con una retta parallela al centro davanti, fino a incontrare il fondo nel punto N.')
    f.line(M_,Npt,INK,3); f.pt('N',*Npt,12,-8)
    f.line((0.8,24),(0.8,36),INK,2); f.line((0.8,36),(1.8,36),INK,2); f.rtext(-0.6,30,'centro davanti DF',-90,INK,28)
    return f.build()

# ---- baschina
def baschina():
    f=RFig('Baschina asimmetrica')
    sideL=[(-x,y) for x,y in FSS if y<16.0]+[A1d]            # fianco sinistro da A ad A1
    sideR=[p for p in FSS if p[1]<C1d[1]]+[C1d]               # fianco destro da C a C1
    bas=cr_sample(BAS,10)
    bas_l=[p for p in bas if p[0]<H1[0]]; bas_m=[p for p in bas if H1[0]<=p[0]<=M_[0]]; bas_r=[p for p in bas if p[0]>M_[0]]
    wE,wF,wI,wL=hx(FG2),hx(FG1),FG1,FG2
    # 1: le due parti, con le riprese ancora aperte
    f.step('Le <b>due parti di baschina</b> estratte dalla mappa, con le riprese ancora aperte','Dalla mappa si estraggono le due parti di baschina, avvicinate, con le due riprese ancora aperte.')
    top=[A_,wE,(-FGM[0],FGM[1]-0.6),wF,wI,(FGM[0],FGM[1]-0.6),wL,C_]
    f.poly(top+sideR[1:]+bas[::-1][1:-1]+sideL[::-1],INK,3,True)
    f.line((-FGM[0],FGM[1]),H1,INK,2)
    f.poly([wE,Hap,wF],INK,2); f.poly([wI,FAP,wL],INK,2)
    # 2: riprese chiuse (la parte laterale ruota attorno al vertice H1 / M) e linee morbide
    oy=22.0
    phiL=ang(H1,wF)-ang(H1,wE); phiR=ang(M_,wI)-ang(M_,wL)
    RL=lambda p:rot(p,H1,phiL); RR=lambda p:rot(p,M_,phiR)
    topc=[RL(A_),wF,wI,RR(C_)]
    f.step('Le <b>riprese si chiudono</b> e la baschina si rimodella con linee morbide','Si chiudono le riprese: E ed F si congiungono con H uno, I ed L con M. La sagoma si ammorbidisce, smussando dove serve. Il drittofilo della baschina si ottiene ponendo le due estremità della vita sullo stesso piano.')
    left_side=[RL(p) for p in sideL]; right_side=[RR(p) for p in sideR]
    bottom=[RL(p) for p in bas_l]+bas_m+[RR(p) for p in bas_r]
    # raccordo morbido del fondo (la prof lo ammorbidisce a mano): media mobile con estremi fissi
    def _msmooth(P,k=7,it=3):
        P=list(P)
        for _ in range(it):
            Q=[P[0]]
            for i in range(1,len(P)-1):
                a=max(0,i-k); b=min(len(P)-1,i+k); m=min(i-a,b-i); a=i-m; b=i+m
                Q.append((sum(p[0] for p in P[a:b+1])/(b-a+1),sum(p[1] for p in P[a:b+1])/(b-a+1)))
            Q.append(P[-1]); P=Q
        return P
    bottom=_msmooth(bottom)
    f.smooth(shift(topc,0,oy),INK,3,n=10)
    f.poly(shift(left_side[::-1],0,oy),INK,3)
    f.poly(shift(right_side,0,oy),INK,3)
    f.poly(shift(bottom,0,oy),INK,3)
    # 3: sagoma blu col nuovo drittofilo
    oy3=2*oy
    f.step('<b>Sagoma della baschina asimmetrica</b> col nuovo drittofilo <b>DF</b>','Ecco la sagoma della baschina asimmetrica, rimodellata, con il nuovo drittofilo, D F.')
    topS=cr_sample(topc,10)
    # contorno chiuso: alto (liscio), fianco destro, fondo (da destra a sinistra), fianco sinistro (da A1 ad A)
    outline=topS+right_side[1:]+bottom[::-1]+left_side[::-1][1:]
    f.poly(shift(outline,0,oy3),GRY,2,True,CY)
    f.line((6,5+oy3),(6,10+oy3),WHT,3); f.rtext(7.6,7.5+oy3,'DF',-90,WHT,30)
    return f.build()

# ---- sagome del davanti: telo destro e telo sinistro
def sagome_davanti():
    f=RFig('Sagome del davanti')
    bas_l=[p for p in cr_sample(BAS,10) if p[0]<=M_[0]]
    bas_r=[p for p in cr_sample(BAS,10) if p[0]>=M_[0]]
    telo_d=bas_l+[Npt,(-BDf,L42)]
    f.step('<b>Telo destro</b> del davanti: <b>Gonna 1e, Davanti</b>, drittofilo <b>DF</b>','Dalla mappa si estraggono i due teli del davanti. Questo è il telo destro, con il nome del modello, gonna uno e, davanti, e il drittofilo.')
    f.poly(telo_d,GRY,2,True,CY)
    f.text(-6,28,'Gonna 1e',30,WHT,'middle'); f.text(-6,33,'Davanti',30,WHT,'middle'); f.text(-6,38,'Telo destro',30,WHT,'middle')
    f.line((M_[0]-3.8,30),(M_[0]-3.8,38),WHT,3); f.line((M_[0]-3.8,38),(M_[0]-5.0,38),WHT,3); f.rtext(M_[0]-2.0,34,'DF',-90,WHT,30)
    ox=2.0
    telo_s=bas_r+[p for p in FSS if p[1]>C1d[1]]+[(BDf,L42),Npt]
    f.step('<b>Telo sinistro</b> del davanti, più stretto','Questo è il telo sinistro, più stretto. Sulle sagome estratte, cioè i due teli del davanti, destro e sinistro, e la baschina rimodellata, vanno inserite tutte le indicazioni tecniche necessarie.')
    f.poly(shift(telo_s,ox,0),GRY,2,True,CY)
    f.line((BDf+ox,HIPf),(BDf+ox-0.8,HIPf),WHT,3)
    f.step('Telo sinistro: <b>Gonna 1e, Davanti, Telo sinistro</b>, drittofilo <b>DF</b>','Il telo sinistro porta le scritte gonna uno e, davanti, telo sinistro, e il drittofilo, D F.')
    cx=(M_[0]+BDf)/2+ox
    f.text(cx,15,'Gonna 1e',30,WHT,'middle'); f.text(cx,19.5,'Davanti',30,WHT,'middle'); f.text(cx,24,'Telo sinistro',30,WHT,'middle')
    f.line((BDf+ox-3.4,30),(BDf+ox-3.4,38),WHT,3); f.line((BDf+ox-3.4,38),(BDf+ox-4.4,38),WHT,3); f.rtext(BDf+ox-2.2,34,'DF',-90,WHT,30)
    return f.build()

FIGS=[dict(slug='T6_DIETRO',title='Mappa del dietro con lettere di trasformazione',build=dietro,voice='FIG_6_DIETRO'),
      dict(slug='T6_SAGOME_DIETRO',title='Paramontura e sagoma del dietro',build=sagome_dietro,voice='FIG_6_SAGOME_DIETRO'),
      dict(slug='T6_DAVANTI',title='Mappa del davanti con lettere di trasformazione',build=davanti,voice='FIG_6_DAVANTI'),
      dict(slug='T6_BASCHINA',title='Baschina asimmetrica',build=baschina,voice='FIG_6_BASCHINA'),
      dict(slug='T6_SAGOME_DAVANTI',title='Sagome del davanti',build=sagome_davanti,voice='FIG_6_SAGOME_DAVANTI')]
