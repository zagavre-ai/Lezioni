from figlib import *
from gonnageo import *
CY='#27AEE6'

def lab(f,n,p,side='R',v='m',c=BLU):
    w=len(n)*17+8
    dx={'R':12,'L':-12-w,'C':-w/2+2}[side]
    dy={'a':-14,'m':9,'b':34}[v]
    f.pt(n,p[0],p[1],dx,dy,c)

def punti():
    P=geo('davanti')            # davanti della gonna base: dart 2 cm, UA-11 = 10 cm
    A=P['A1']; G=P['G']; I=P['I']; Fm=P['F1']
    ac=math.hypot(G[0]-A[0],G[1]-A[1])    # AC = lunghezza del segmento A-centro della ripresa (G), misurata lungo la vita
    # vita rimodellata a specchio: la retta A1-F1 ribaltata sul centro davanti; all'ascissa di C sale di ac*(A1.y-F1.y)/(F1.x-A1.x)
    Cc=(A[0]-ac,A[1]-ac*(A[1]-Fm[1])/(Fm[0]-A[0]))
    Z=dict(P=P,A=A,B=(0.0,53.0),C=(A[0]-ac,A[1]),Cc=Cc,D=(-ac,53.0),D1=(-ac,52.5),E=(24.0,58.0),Hm=(24.0,53.0),ac=ac)
    base=P['waistA']+[I]+P['waistF']+P['side'][1:]
    Z['cont']=[Z['Cc']]+base+[Z['Hm'],Z['B'],Z['D1']]
    return Z

def mappa():
    Z=punti(); P=Z['P']; f=Fig('Mappa di trasformazione'); R=Rot()
    A,B,C,D,D1,Hm=Z['A'],Z['B'],Z['C'],Z['D'],Z['D1'],Z['Hm']
    f.step('Il tracciato del davanti della gonna base: vita con la ripresa, fianco, centro davanti',
           'Si parte dal tracciato del davanti della gonna base, con la ripresa, il fianco e il centro davanti.')
    f.poly(P['waistA']+[P['I']]+P['waistF']+P['side'][1:],INK,3)
    f.line(A,B,INK,3)
    f.poly([P['D'],P['E1'],P['C']],RED,3,False,'none','10 7')    # fianco e fondo di partenza
    f.line(B,(0,58),RED,3,'10 7')
    f.step('Fianco dritto e fondo accorciato di <b>5 cm</b>: lunghezza finita <b>53 cm</b><br><small>UA × 3 – 5 cm – 5 cm; UA = unità antropometrica = 21 cm</small>',
           'Il fianco si modifica: sul fondo si riporta la stessa ampiezza del livello bacino, così la linea cade diritta. Il fondo si accorcia di cinque centimetri. La lunghezza finita è cinquantatré centimetri. È la lunghezza classica, UA per tre meno cinque, meno altri cinque centimetri. UA è l\'unità antropometrica, ventuno centimetri.')
    f.line((-Z['ac'],58),(24,58),RED,3,'10 7'); f.line(P['D'],(24,58),RED,3,'10 7')   # lato del rettangolo D-E (nel disegno della prof)
    f.line(P['D'],Hm,INK,3); f.line(Hm,B,INK,3); lab(f,'B',B,'R','b')
    f.step('Punto <b>C</b>: da A si arriva al centro della ripresa; segmento <b>AC</b>',
           'Si trova l\'ampiezza del portafoglio. Si parte dal punto A, il centro davanti, e si arriva al centro della ripresa. Questa è la misura del segmento A C: il punto C è sulla linea della vita, a sinistra di A.')
    f.line(C,A,RED,3,'10 7'); lab(f,'A',A,'R','a'); lab(f,'C',C,'L','a'); f.line(A,B,RED,3,'10 7')
    f.step('Punto <b>D</b>: dal punto B la stessa misura; si uniscono <b>C</b> e <b>D</b>',
           'Allo stesso modo si parte dal punto B, all\'estremità del segmento del bacino, e si riporta la stessa misura sul fondo: così si trova il punto D. Poi si uniscono i punti C e D.')
    f.line(B,D,RED,3,'10 7'); f.line((D[0],58),(D[0],53),RED,3,'10 7'); lab(f,'D',D,'L','b')
    f.line(C,D,INK,3)
    f.step('Dal punto D ci si alza di <b>0,5 cm</b>: <b>D1</b>',
           'Dal punto D ci si alza di zero virgola cinque centimetri e si fissa il punto D uno. Serve perché i due sormonti non risultino visibili quando si indossa la gonna. Il fondo va da B a D uno.')
    lab(f,'D1',D1,'L','a'); f.line(B,D1,INK,3)
    f.step('Si piega sul centro davanti e si rimodella a specchio la <b>linea della vita</b>',
           'Si piega il modello sul centro davanti e si rimodella a specchio la linea della vita, da C ad A. Sul centro davanti si scrive la dicitura: centro davanti.')
    f.line(Z['Cc'],A,INK,3); f.line(Z['Cc'],C,INK,3)
    R.add(f,-1.5,28,'centro davanti',30,CY,-90)
    return R.build(f)

def sagoma():
    Z=punti(); f=Fig('Sagoma ottenuta dalla trasformazione'); R=Rot()
    f.step('Si ripassa il contorno: vita con la ripresa, fianco, fondo, sormonto','Si ripassa il contorno della sagoma: la vita con la ripresa, il fianco dritto, il fondo e il sormonto del portafoglio.')
    f.poly(Z['cont'],INK,3,True)
    f.step('La sagoma in azzurro','La sagoma si colora di azzurro: è il cartamodello del davanti.')
    f.poly(Z['cont'],GR,2,True,AZ)
    f.step('Dicitura: <b>Gonna 1c</b>','Si scrive il nome del modello: Gonna uno c.')
    f.text(12.0,22,'Gonna 1c',30,'#fff','middle')
    f.step('Scritta tecnica: <b>sormonto del portafoglio DF</b>','Sul lato del sormonto si scrive: sormonto del portafoglio, D F.')
    R.add(f,-7.6,27,'sormonto del portafoglio DF',30,'#fff',-90)
    return R.build(f)

FIGS=[dict(slug='T4_mappa',title='Mappa di trasformazione',build=mappa,voice='FIG_4_MAPPA'),
      dict(slug='T4_sagoma',title='Sagoma ottenuta dalla trasformazione',build=sagoma,voice='FIG_4_SAGOMA')]
