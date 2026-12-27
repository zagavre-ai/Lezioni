"""Argomento 7: maxi gonna con contropiega centrale e spacco vis-à-vis davanti (PDF pp. 29-33). Lunghezza finita 100 cm (5 UA - 5 cm), vestibilità +1 cm."""
from sk_base import *

LEN=100.0; HIP=UA-3.0
def rlines(f,x,y,lines,size=24,gap=1.5,c=WHT,ang=-90):
    """scritta ruotata su piu' righe (come nelle sagome piccole della prof); x = centro del gruppo"""
    n=len(lines)
    for i,t in enumerate(lines): f.rtext(x+(i-(n-1)/2)*gap,y,t,ang,c,size)
def dfmark(f,x,y0,y1,c=WHT,hook=-1.0):
    f.line((x,y0),(x,y1),c,3); f.line((x,y1),(x+hook,y1),c,3)

# ================= DIETRO =================
PD=base('dietro'); BD=PD['BD']
W0=PD['A1']; F1=PD['F1']; G1=PD['G1']; G2=PD['G2']; GM=PD['G']; APX=PD['I']
PEAK=(GM[0],GM[1]-0.6)
SIDES=cr_sample(PD['side'],14)
Gb=(0.0,W0[1]+15.0)                                   # G: 15 cm sotto A
Hb=(x_at_y(PD,10.0),10.0)                             # H: 10 cm sotto C, sul fianco
mid=((Gb[0]+Hb[0])/2,(Gb[1]+Hb[1])/2+0.8)
BLs=cr_sample([Gb,mid,Hb],20)                          # linea della baschina
# prolungamento della ripresa: asse dalla meta' della vita (GM) attraverso l'apice fino alla baschina
AX2=(GM[0]+(APX[0]-GM[0])*3,GM[1]+(APX[1]-GM[1])*3)
APX2=curve_line_inter(BLs,GM,AX2)

def dietro_base(f,upto=58.0,hem=True):
    f.poly([W0,G1,PEAK,G2,F1],INK,3)
    f.smooth(PD['side'],INK)
    f.line((BD,HIP),(BD,upto),INK,3); f.line(W0,(0,upto),INK,3)
    f.line((BD,HIP),(BD-0.8,HIP),INK,2)                 # tacca del bacino
    f.poly([G1,APX,G2],INK,2)
def dietro():
    f=RFig('Mappa del dietro',mirror=True)
    f.step('Si copia il tracciato della <b>gonna base</b> completo di ripresa','La costruzione del dietro inizia copiando il tracciato della gonna base, completo di ripresa. La linea tratteggiata B D è la lunghezza della gonna base.')
    dietro_base(f,58.0)
    f.line((0,58),(BD,58),RED,3,'10 7')
    f.pt('A',*W0,12,-10); f.pt('C',*F1,-30,-12); f.pt('B',0,58,12,-8); f.pt('D',BD,58,-34,-8)
    f.step('Lunghezza: i punti <b>E</b> ed <b>F</b> a <b>100 cm</b> sul prolungamento del centro e del fianco','Per la lunghezza della gonna, si fissano i punti E ed F a cento centimetri, sul prolungamento della semiretta verticale e della linea del fianco.')
    f.line((0,58),(0,LEN),INK,3); f.line((BD,58),(BD,LEN),INK,3); f.line((0,LEN),(BD,LEN),INK,3)
    f.pt('E',0,LEN,12,-8); f.pt('F',BD,LEN,-34,-8)
    f.step('Baschina: da <b>A</b> si scende di <b>15 cm</b> (<b>G</b>), da <b>C</b> di <b>10 cm</b> (<b>H</b>)','La baschina si ottiene scendendo di quindici centimetri dal punto A, al centro vita, per fissare il punto G. Poi si scende di dieci centimetri dal punto C, al fianco vita, per fissare il punto H.')
    f.pt('G',*Gb,12,8); f.pt('H',*Hb,-34,6)
    f.step('Si uniscono <b>G</b> e <b>H</b> con una linea: è la linea della baschina','Si uniscono G e H con una linea. È la linea della baschina.')
    f.poly(BLs,INK,3)
    f.step('La <b>ripresa</b> si prolunga fino alla linea della baschina','Si prolunga la ripresa esistente fino a incontrare la linea della baschina.')
    f.line(APX,APX2,CEL,2,'8 6'); f.poly([G1,APX2,G2],INK,3)
    ib=min(range(len(BLs)),key=lambda i:abs(BLs[i][0]-14.8)); f.scissors(BLs[ib][0],BLs[ib][1],-10,1.1)
    f.step('Segno del drittofilo','Sulla mappa c’è anche il segno del drittofilo, la direzione del filo del tessuto.')
    f.line((5.4,26),(5.4,43),INK,2); f.line((5.4,43),(6.2,43),INK,2)
    return f.build()

# ---- sagome del dietro: baschina
def bas_pieces():
    sideH=[p for p in SIDES if p[1]<Hb[1]]+[Hb]
    ax=APX2[0]
    BL_l=[p for p in BLs if p[0]<=ax]; BL_r=[p for p in BLs if p[0]>ax]
    top_open=[W0,G1,PEAK,G2,F1]
    return sideH,BL_l,BL_r,top_open
def sagome_baschina():
    f=RFig('Sagome del dietro: baschina',mirror=True)
    sideH,BL_l,BL_r,top=bas_pieces()
    phi=ang(APX2,G1)-ang(APX2,G2); R=lambda p:rot(p,APX2,phi)
    f.step('<b>Baschina con ripresa</b> ancora da chiudere, estratta dalla mappa','Si taglia lungo la linea della baschina. La baschina del dietro, con la ripresa ancora da chiudere, si estrae dalla mappa.')
    f.poly(top+sideH[1:]+(BL_r[::-1]+BL_l[::-1]),INK,3,True)
    f.poly([G1,APX2,G2],INK,2)
    oy=24.0
    f.step('Si <b>chiude la ripresa</b> e si ricopiano i due pezzi uniti, compensando le punte','Si chiude la ripresa e si ricopiano i due pezzi uniti, compensando eventuali punte che potrebbero crearsi.')
    def _ms(P,k=8,it=3):
        P=list(P)
        for _ in range(it):
            Q=[P[0]]
            for i in range(1,len(P)-1):
                m=min(k,i,len(P)-1-i); a=i-m; b=i+m
                Q.append((sum(p[0] for p in P[a:b+1])/(b-a+1),sum(p[1] for p in P[a:b+1])/(b-a+1)))
            Q.append(P[-1]); P=Q
        return P
    # raccordo morbido (la prof compensa le punte a mano): alto e fondo ammorbiditi, angoli del contorno fissi
    top_s=cr_sample([W0,G1,R(F1)],12)
    bot_s=_ms([R(p) for p in BL_r[::-1]]+BL_l[::-1])
    clo=top_s[:-1]+[R(F1)]+[R(p) for p in sideH[1:]]+bot_s[1:]
    f.poly(shift(clo,0,oy),INK,3,True)
    f.step('<b>Sagoma della baschina</b> con ripresa chiusa: <b>Gonna 1f</b>, <b>Baschina</b>, centro dietro <b>DF</b>','Ecco la sagoma della baschina con la ripresa chiusa. Porta le scritte gonna uno f, baschina, e centro dietro, D F.')
    f.poly(shift(clo,0,2*oy),GRY,2,True,CY)
    f.text(12.9,4.9+2*oy,'Gonna 1f',30,WHT,'middle'); f.text(12.5,8.7+2*oy,'Baschina',30,WHT,'middle')
    rlines(f,3.0,8+2*oy,['dietro DF','centro'],26,3.0)
    f.line((6.1,4.0+2*oy),(6.1,12.0+2*oy),WHT,2)
    return f.build()

def sagoma_inferiore():
    f=RFig('Sagoma della parte inferiore del dietro',mirror=True)
    sideD=[p for p in SIDES if p[1]>Hb[1]]
    poly=BLs+sideD+[(BD,HIP),(BD,LEN),(0,LEN)]
    f.step('<b>Sagoma della parte inferiore</b> del dietro, sotto la linea della baschina','Dalla mappa si estrae anche la parte inferiore del dietro, quella sotto la linea della baschina.')
    f.poly(poly,GRY,2,True,CY)
    f.line((BD,HIP),(BD-0.8,HIP),WHT,3)
    f.step('Il nome del modello <b>Gonna 1f</b> e il <b>drittofilo</b> <b>DF</b>','Sulla sagoma si scrivono il nome del modello, gonna uno f, e si segna il drittofilo, D F.')
    dfmark(f,5.5,17.5,37.5,WHT,0.9)
    f.text(11.5,44,'Gonna 1f',30,WHT,'middle')
    f.step('Il <b>centro dietro DF</b>','Infine si scrive il centro dietro, D F, lungo il bordo del centro.')
    f.rtext(1.6,78,'centro dietro DF',-90,WHT,30)
    return f.build()

# ================= DAVANTI =================
PF=base('davanti'); BDf=PF['BD']
FW=PF['A1']; FC=PF['F1']; FG1=PF['G1']; FG2=PF['G2']; FGM=PF['G']; FAP=PF['I']
FSAMP=cr_sample(PF['side'],14)
Hd=(-10.0,FW[1]); Id=(-14.0,LEN)
Ld=along(Id,Hd,30.0)
Md=along((0.0,FW[1]),FC,3.0)                          # 3 cm da A misurati lungo la linea di vita
Nd=(BDf,HIP+6.0)
Od=(0.0,FW[1]+8.0)
Pd=(BDf,Nd[1]+6.0)
# curva O-P: il PDF non dà misure; punti letti dal disegno della prof (forma a S), normalizzati su O=(0;9) e P=(24;30)
SAC=cr_sample([Od,(2.0,9.5),(4.2,11.7),(5.6,14.9),(6.1,18.1),(7.9,22.6),(11.1,26.2),(15.2,28.2),(19.7,29.4),Pd],14)
Qd=(x_at_y(PF,10.0),10.0)
def line_at_y(p,q,y): return (p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1]),y)
Rd=inter(Qd,(Qd[0]+FC[0]-FW[0],Qd[1]+FC[1]-FW[1]),Md,Nd)      # R: la parallela alla vita da Q (stessa pendenza della vita) incontra MN
def curve_y_at_x(S,x):
    for a,b in zip(S,S[1:]):
        if a[0]<=x<=b[0]: return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
Sd=(Rd[0],curve_y_at_x(SAC,Rd[0]))
def davanti_base(f,upto):
    f.poly([FW,FG1,(FGM[0],FGM[1]-0.6),FG2,FC],INK,3)
    f.smooth(PF['side'],INK)
    f.line((BDf,HIP),(BDf,upto),INK,3); f.line(FW,(0,upto),INK,3)
    f.line((BDf,HIP),(BDf-0.8,HIP),INK,2)
    f.poly([FG1,FAP,FG2],INK,2)
def davanti():
    f=RFig('Mappa del davanti')
    f.step('Si copia la <b>gonna base</b> con la ripresa e la <b>tacca del bacino</b> (<b>E</b>)','La costruzione del tracciato del davanti richiede la copia della gonna base con la ripresa e l’indicazione della tacca del livello bacino, il punto E.')
    davanti_base(f,58.0); f.line((0,58),(BDf,58),INK,2,'8 6')
    f.pt('A',0,FW[1],-30,-14); f.pt('C',*FC,10,-12); f.pt('E',BDf,HIP,12,6); f.pt('B',0,58,-30,-6); f.pt('D',BDf,58,12,-6)
    f.step('Lunghezza <b>100 cm</b>: i punti <b>F</b> e <b>G</b> sui prolungamenti delle linee verticali','La lunghezza viene portata a cento centimetri, fissando i punti F e G sui prolungamenti delle linee verticali.')
    f.line((0,58),(0,LEN),INK,3); f.line((BDf,58),(BDf,LEN),INK,3); f.line((0,LEN),(BDf,LEN),INK,3)
    f.pt('F',0,LEN,6,32); f.pt('G',BDf,LEN,10,32)
    f.step('Contropiega: <b>AH</b> = <b>10 cm</b> dal centro davanti <b>A</b>, <b>FI</b> = <b>14 cm</b> dal centro fondo <b>F</b>; si uniscono <b>H</b> e <b>I</b>','Per la contropiega, dal punto A, il centro davanti, si traccia il segmento A H, lungo dieci centimetri. Dal punto F, il centro fondo, si traccia il segmento F I, lungo quattordici centimetri. Poi si uniscono i punti H e I.')
    f.line((0,FW[1]),Hd,INK,3); f.line((0,LEN),Id,INK,3); f.line(Hd,Id,INK,3)
    f.pt('H',*Hd,-30,-12); f.pt('I',*Id,-30,32)
    f.step('Spacco vis-à-vis: da <b>I</b> si sale di <b>30 cm</b> su <b>HI</b>: punto <b>L</b>','Lo spacco vis-à-vis si individua spostandosi di trenta centimetri dal punto I, sul segmento H I, per fissare il punto L.')
    f.pt('L',*Ld,-30,-10)
    f.text(Ld[0]-2.2,Ld[1]+3.5,'APERTURA',30,INK,'end'); f.text(Ld[0]-2.4,Ld[1]+8,'SPACCO',30,INK,'end'); f.text(Ld[0]-2.6,Ld[1]+12.5,'VIS-À-VIS',30,INK,'end')
    f.step('Tasca francese: <b>M</b> a <b>3 cm</b> da <b>A</b> verso il fianco; <b>N</b> a <b>6 cm</b> sotto la tacca del bacino; si unisce <b>MN</b>','La tasca francese si definisce spostandosi di tre centimetri dal punto A verso il fianco, punto M, e scendendo di sei centimetri dalla tacca del bacino, punto N. Poi si uniscono M e N.')
    f.line(Md,Nd,INK,3); f.pt('M',*Md,6,-14); f.pt('N',*Nd,12,10)
    f.scissors(*(line_at_y(Md,Nd,5.6)),52,1.1); f.scissors(*(line_at_y(Md,Nd,17.8)),52,1.1)
    f.step('Sacco della tasca: <b>O</b> a <b>8 cm</b> sotto <b>A</b>, <b>P</b> a <b>6 cm</b> sotto <b>N</b> sul fianco','Il sacco della tasca si ottiene scendendo di otto centimetri dal punto A, punto O, e di sei centimetri dal punto N sul fianco, punto P. Una curva unisce O e P.')
    f.poly(SAC,INK,3); f.pt('O',*Od,-30,10); f.pt('P',*Pd,12,10)
    f.step('Tasca a toppa: <b>Q</b> a <b>10 cm</b> sotto <b>C</b>; parallela alla vita fino a <b>R</b>; da <b>R</b> parallela al centro fino a <b>S</b>','Per la tasca a toppa, si scende di dieci centimetri dal fianco vita, punto C, per fissare Q. Da lì si traccia una parallela alla vita fino a incontrare la linea della tasca francese, nel punto R. Da R si scende con una parallela al centro davanti fino al sacco della tasca, nel punto S.')
    f.line(Qd,Rd,INK,3); f.line(Rd,Sd,INK,3,'10 7')
    f.pt('Q',*Qd,12,-6); f.pt('R',*Rd,10,-12); f.pt('S',*Sd,-30,30)
    return f.build()

def sagome_tasche():
    f=RFig('Sagome della tasca francese')
    top=[FW,(FGM[0]-0.6,FGM[1]),(FGM[0],FGM[1]-0.6),(FGM[0]+0.6,FGM[1]),FC]
    ctr=top+FSAMP[1:]+[(BDf,HIP),Pd]+SAC[::-1]
    f.step('<b>Controtasca</b>: sopra la linea del sacco, dal centro al fianco','Dalla mappa si estraggono le sagome della tasca francese. Questa è la controtasca: va dal centro al fianco, sopra la linea del sacco. Su ciascuna sagoma si riportano il drittofilo e le diciture tecniche.')
    f.poly(ctr,GRY,2,True,CY)
    f.line((BDf,HIP),(BDf-0.8,HIP),WHT,3)
    f.step('Controtasca: <b>Gonna 1f</b>, <b>Controtasca</b>, drittofilo <b>DF</b>','La controtasca porta il nome del modello, gonna uno f, la dicitura controtasca e il drittofilo, D F.')
    f.text(11,4.4,'Gonna 1f',30,WHT,'middle'); f.text(11,9.0,'Controtasca',30,WHT,'middle')
    dfmark(f,15.4,11.5,20.5,WHT,0); f.rtext(14.0,16,'DF',-90,WHT,30)
    ox3=30.0
    sac=[FW,Md,Nd,Pd]+SAC[::-1]
    f.step('<b>Sacco della tasca</b>: <b>Gonna 1f</b>, <b>Sacco tasca</b>, drittofilo <b>DF</b>','Infine il sacco della tasca, con il nome del modello, gonna uno f, la dicitura sacco tasca e il drittofilo, D F.')
    f.poly(shift(sac,ox3,0),GRY,2,True,CY)
    f.text(ox3+11.6,17.4,'Gonna 1f',30,WHT,'middle'); f.text(ox3+13.8,21.2,'Sacco',30,WHT,'middle'); f.text(ox3+13.8,25.0,'tasca',30,WHT,'middle')
    dfmark(f,ox3+9.0,10,15,WHT,0); f.rtext(ox3+7.6,12.5,'DF',-90,WHT,30)
    return f.build()

def sagoma_taschino():
    f=RFig('Sagoma del taschino a toppa')
    sideQP=[p for p in FSAMP if Qd[1]<=p[1]<=HIP]
    SACr=[p for p in SAC if Rd[0]<=p[0]]
    tp=[Rd,Qd]+sideQP[1:]+[(BDf,HIP),Pd]+SACr[::-1]
    f.step('<b>Taschino a toppa</b>: la forma estratta dalla mappa','Questo è il taschino a toppa, con i punti Q, R ed S. Una parte è inserita direttamente nel fianco.')
    f.poly(tp,GRY,2,True,CY)
    f.step('<b>Gonna 1f</b>, <b>Taschino a toppa</b>','Porta il nome del modello, gonna uno f, e la dicitura taschino a toppa.')
    f.text(Rd[0]+7.0,Rd[1]+2.4,'Gonna 1f',30,WHT,'middle'); f.text(Rd[0]+7.0,Rd[1]+5.4,'Taschino',30,WHT,'middle'); f.text(Rd[0]+7.0,Rd[1]+8.4,'a toppa',30,WHT,'middle')
    f.step('Il <b>drittofilo</b> <b>DF</b>','Infine il drittofilo, D F. Le sagome estratte dalla mappa comprendono anche il dietro inferiore, la baschina del dietro, il davanti intero, il sacco della tasca e la controtasca.')
    dfmark(f,Rd[0]+3.6,Rd[1]+6,Rd[1]+14,WHT,0); f.rtext(Rd[0]+2.2,Rd[1]+10,'DF',-90,WHT,30)
    return f.build()

def sagoma_davanti():
    f=RFig('Sagoma del davanti')
    poly=[Hd,Md,Nd,(BDf,LEN),Id]
    f.step('<b>Sagoma del davanti</b>: dalla vita <b>H-M</b>, apertura <b>M-N</b>, fino al fondo','Ecco la sagoma del davanti, intero. Parte dalla vita, tra i punti H ed M, segue l’apertura della tasca francese, tra M ed N, e scende fino al fondo. Il fondo è a cento centimetri.')
    f.poly(poly,GRY,2,True,CY)
    f.step('Il <b>centro davanti DF</b>','Sulla sagoma si riporta il centro davanti, D F.')
    f.line((0,FW[1]),(0,LEN),GRY,2)
    f.rtext(-1.8,60,'centro davanti DF',-90,WHT,30)
    f.step('<b>Gonna 1f</b> e il <b>drittofilo</b> <b>DF</b>','Infine il nome del modello, gonna uno f, e il drittofilo, D F.')
    f.text(13,76,'Gonna 1f',30,WHT,'middle'); dfmark(f,5.8,32,65.5,WHT,0)
    return f.build()

FIGS=[dict(slug='T7_DIETRO',title='Mappa del dietro con lettere di trasformazione',build=dietro,voice='FIG_7_DIETRO'),
      dict(slug='T7_BASCHINA_DIETRO',title='Sagome della baschina del dietro',build=sagome_baschina,voice='FIG_7_BASCHINA_DIETRO'),
      dict(slug='T7_INFERIORE_DIETRO',title='Sagoma della parte inferiore del dietro',build=sagoma_inferiore,voice='FIG_7_INFERIORE_DIETRO'),
      dict(slug='T7_DAVANTI',title='Mappa del davanti con lettere di trasformazione',build=davanti,voice='FIG_7_DAVANTI'),
      dict(slug='T7_TASCHE',title='Sagome della tasca francese: controtasca e sacco',build=sagome_tasche,voice='FIG_7_TASCHE'),
      dict(slug='T7_TASCHINO',title='Sagoma del taschino a toppa',build=sagoma_taschino,voice='FIG_7_TASCHINO'),
      dict(slug='T7_SAGOMA_DAVANTI',title='Sagoma del davanti',build=sagoma_davanti,voice='FIG_7_SAGOMA_DAVANTI')]
