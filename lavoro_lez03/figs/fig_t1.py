from figlib import *
from gonnageo import *

def lab(f,n,p,side='R',v='m',c=BLU):
    """punto con lettera: side R/L = lettera a destra/sinistra, v = a/m/b (sopra, a livello, sotto)"""
    w=len(n)*17+8
    dx={'R':12,'L':-12-w,'C':-w/2+2}[side]
    dy={'a':-14,'m':9,'b':34}[v]
    f.pt(n,p[0],p[1],dx,dy,c)

def tracciato(kind):
    d=(kind=='dietro'); P=geo(kind); f=Fig('Il tracciato del '+kind)
    A,B,C,D,E,F,F1,A1,E1,G,G1,G2,H,I=[P[k] for k in 'A B C D E F F1 A1 E1 G G1 G2 H I'.split()]
    cs='R' if d else 'L'     # lato del centro
    fs='L' if d else 'R'     # lato del fianco
    bd=P['BD']
    f.step('Angolo retto con vertice in <b>A</b>','Si traccia un angolo retto con il vertice nel punto A.')
    f.line(A,(A[0],A[1]+22),INK); f.line(A,(A[0]+(-1 if d else 1)*(bd if d else bd),A[1]),RED,3,'10 7'); lab(f,'A',A,cs,'a')
    f.step('Livello bacino <b>B</b>: UA – 3 cm = <b>18 cm</b><br><small>UA = unità antropometrica = 21 cm</small>',
           'Scendendo da A si trova il livello bacino, il punto B: UA meno tre centimetri, cioè diciotto centimetri. UA è l\'unità antropometrica, ventuno centimetri.')
    f.line(A,B,INK); lab(f,'B',B,cs,'m')
    f.step('Lunghezza gonna <b>C</b>: UA × 3 – 5 cm = <b>58 cm</b>',
           'Il punto C fissa la lunghezza gonna: cinquantotto centimetri.')
    f.line(B,C,INK); lab(f,'C',C,cs,'b')
    wid='½ semicirconferenza bacino – 0,5 cm = <b>23 cm</b>' if d else '½ semicirconferenza bacino + 0,5 cm = <b>24 cm</b>'
    f.step('Larghezza bacino <b>BD</b>: '+wid,
           ('Da B si traccia B D, perpendicolare alla verticale: metà della semicirconferenza bacino meno zero virgola cinque centimetri, cioè ventitré centimetri. Il dietro è un poco più stretto del davanti.' if d else
            'Da B si traccia B D, perpendicolare alla verticale: metà della semicirconferenza bacino più zero virgola cinque centimetri, cioè ventiquattro centimetri. Il davanti è un poco più largo del dietro.'))
    f.line(B,D,RED,3,'10 7'); lab(f,'D',D,fs,'m')
    f.step('Rettangolo: <b>CE</b> e <b>AF</b> uguali a <b>BD</b>; si uniscono <b>F</b>, <b>D</b>, <b>E</b>',
           'Si completa il rettangolo: C E e A F misurano come B D. Si uniscono F, D ed E.')
    f.line(C,E,INK); f.line(A,F,RED,3,'10 7'); f.line(F,E,RED,3,'10 7'); lab(f,'F',F,fs,'a'); lab(f,'E',E,fs,'b')
    f1txt='½ semicirconferenza vita – 0,5 cm + 3 cm (entità della ripresa) = <b>19,5 cm</b>' if d else '½ semicirconferenza vita + 0,5 cm + 2 cm (entità della ripresa) = <b>19,5 cm</b>'
    a1txt='1,5 cm' if d else '1 cm'
    f.step('Vita: <b>F1</b> su AF a 19,5 cm da A; <b>A1</b> '+a1txt+' sotto A',
           ('Su A F si fissa F uno: metà della semicirconferenza vita, meno zero virgola cinque, più tre centimetri di ripresa, cioè diciannove virgola cinque centimetri da A. Da A si scende di uno virgola cinque centimetri: è A uno. Si unisce A uno con F uno.' if d else
            'Su A F si fissa F uno: metà della semicirconferenza vita, più zero virgola cinque, più due centimetri di ripresa, cioè diciannove virgola cinque centimetri da A. Da A si scende di un centimetro: è A uno. Si unisce A uno con F uno.'))
    f.curve(P['waist_all'],INK,3); lab(f,'F1',F1,fs,'a'); lab(f,'A1',A1,cs,'m')
    dn='3 cm' if d else '2 cm'; dl='UA – 9 cm = <b>12 cm</b>' if d else 'UA – 11 cm = <b>10 cm</b>'
    f.step('Ripresa: <b>G</b> punto medio di A1–F1, <b>H</b> punto medio di BD',
           'G è il punto medio del segmento A uno, F uno. H è il punto medio di B D. Si unisce G con H.')
    f.line(G,H,RED,3,'10 7'); lab(f,'G',G,'C','a'); lab(f,'H',H,'C','b')
    f.step('Larghezza <b>G1–G2</b>: '+dn+' &nbsp;·&nbsp; lunghezza <b>GI</b>: '+dl+'<br><small>UA = unità antropometrica = 21 cm</small>',
           ('G uno e G due stanno a uno virgola cinque centimetri da G: la ripresa è larga tre centimetri. La lunghezza, il punto I, è sul segmento G H, a UA meno nove centimetri da G: dodici centimetri. UA è l\'unità antropometrica, ventuno centimetri.' if d else
            'G uno e G due stanno a un centimetro da G: la ripresa è larga due centimetri. La lunghezza, il punto I, è sul segmento G H, a UA meno undici centimetri da G: dieci centimetri. UA è l\'unità antropometrica, ventuno centimetri.'))
    f.poly([G1,I,G2],INK,3); lab(f,'G1',G1,'L','a'); lab(f,'G2',G2,'R','a'); lab(f,'I',I,'R','m')
    ft='L' if d else 'R'
    f.step('Fondo: da E si rientra di <b>1 cm</b> (<b>E1</b>); fianco curvo da F1 a D, poi dritto fino a E1',
           ('Per la linea a tubo, da E si rientra di un centimetro: è E uno. Si unisce E uno con D. Il fianco è curvo da F uno a D, poi scende dritto fino a E uno.' if d else
            'Sul fondo, da E si può rientrare di un centimetro: è E uno. Passaggio facoltativo, ma utile per la linea a tubo: evita l\'effetto sbandierante del tessuto. Si unisce E uno con D. Il fianco è curvo da F uno a D, poi dritto fino a E uno.'))
    f.poly(P['side'],INK,3); f.line(D,E1,INK,3); f.line(E1,C,INK,3); lab(f,'E1',E1,'R' if d else 'L','b')
    return f.build()

def sagoma(kind):
    d=(kind=='dietro'); P=geo(kind); f=Fig('Sagoma del '+kind); R=Rot()
    pts=contorno(P)
    f.step('Si ripassa il contorno del '+kind+': vita con la ripresa, fianco, fondo, centro',
           'Si ripassa il contorno del tracciato: la vita con la ripresa aperta, il fianco, il fondo e la linea del centro.')
    f.poly(pts,INK,3,True)
    f.step('Sagoma del '+kind+' in azzurro','Poi la sagoma si colora di azzurro: è il cartamodello da ritagliare.')
    f.poly(pts,GR,2,True,AZ)
    cx=(P['A'][0]+P['E'][0])/2
    f.step('Diciture: <b>Gonna 1</b>, <b>v.v. 0°</b> (valore della vestibilità), <b>'+kind.capitalize()+'</b>',
           'Si scrive il nome del modello, Gonna uno. Si scrive il valore della vestibilità, v v zero gradi: la vestibilità è nulla. E si scrive se il pezzo è il '+kind+'.')
    f.text(cx,27.5,'Gonna 1',30,'#fff','middle'); f.text(cx,31.5,'v.v. 0°',30,'#fff','middle'); f.text(cx,35.5,kind.capitalize(),30,'#fff','middle')
    f.step('Scritta tecnica: <b>centro '+kind+' DF</b>',
           'Sul lato del centro si riporta la scritta tecnica: centro '+kind+', D F.')
    R.add(f,P['C'][0]+(-1.7 if d else 1.7),42.5,'centro '+kind+' DF',30,'#fff',-90)
    return R.build(f)

def cintura():
    f=Fig('La cintura'); W=71.25; Hh=6.0   # proporzioni misurate sull'originale (475x40 px): la lunghezza non ha un numero nel PDF
    C=(0,0); Aa=(W,0); Dd=(0,Hh); Bb=(W,Hh)
    f.step('Rettangolo di carta alto <b>6 cm</b>','Per la cintura si prepara un rettangolo di carta alto sei centimetri. Piegato a metà, darà una cintura finita alta tre centimetri.')
    f.line(C,Dd,GR,3); f.line(Aa,Bb,GR,3); f.text(W/2,4.0,'6 cm',30,GRN,'middle')
    f.step('Lunghezza: <b>2 × semicirconferenza vita</b> (+ sormonti e vestibilità)','La lunghezza totale è il doppio della semicirconferenza vita. A questa si sommano eventuali valori per i sormonti di chiusura e per la vestibilità.')
    f.poly([C,Aa,Bb,Dd],GR,3,True,'none')
    f.pt('C',C[0],C[1],-34,-12,GR); f.pt('A',Aa[0],Aa[1],10,-12,GR); f.pt('D',Dd[0],Dd[1],-34,34,GR); f.pt('B',Bb[0],Bb[1],10,34,GR)
    f.text(W/2,21.3,'2 × semicirconferenza vita (+ sormonti e vestibilità)',30,GRN,'middle')
    f.step('Il rettangolo azzurro è il cartamodello della cintura','Il rettangolo, in azzurro, è il cartamodello della cintura. Ha i punti C, A, D e B.')
    f.poly([(0,11.55),(W,11.55),(W,11.55+Hh),(0,11.55+Hh)],GR,3,True,AZ)
    return f.build()

def vv(P,sh=0.5):
    """Vestibilita' -2: centro e fianco rientrano di sh cm ciascuno (dietro, A a destra)."""
    A1,F1,C,E1,G1,G2,I=P['A1'],P['F1'],P['C'],P['E1'],P['G1'],P['G2'],P['I']
    F1n=(F1[0]+sh,F1[1]); A1n=(A1[0]-sh,A1[1]); Cn=(C[0]-sh,C[1]); E1n=(E1[0]+sh,E1[1])
    side=[(p[0]+sh,p[1]) for p in P['side']]
    kF=(G1[0]-F1n[0])/(G1[0]-F1[0]); kA=(A1n[0]-G2[0])/(A1[0]-G2[0])
    wF=[(G1[0]+(p[0]-G1[0])*kF,p[1]) for p in P['waistF']]
    wA=[(G2[0]+(p[0]-G2[0])*kA,p[1]) for p in P['waistA']]
    cont=wA+[I]+wF+side[1:]+[E1n,Cn]
    return dict(F1=F1n,A1=A1n,C=Cn,E1=E1n,side=side,wF=wF,wA=wA,cont=cont)

def mappa_vv2():
    f=Fig('Mappa di trasformazione'); P=geo('dietro'); N=vv(P)
    A1,F1,E1,C=P['A1'],P['F1'],P['E1'],P['C']
    f.step('Il tracciato del dietro con v.v. 0°: i punti <b>A</b>, <b>B</b>, <b>C</b>, <b>D</b>',
           'Si parte dal tracciato del dietro, con vestibilità zero. Il fianco e il centro, tratteggiati in rosso, sono le linee di partenza. I loro punti sono A, B, C e D.')
    f.poly(P['side']+[E1],RED,3,False,'none','10 7'); f.line(A1,C,RED,3,'10 7')
    f.pt('A',A1[0],A1[1],14,-6,GR); f.pt('B',F1[0],F1[1],-30,-14,GR); f.pt('C',C[0],C[1],14,34,GR); f.pt('D',E1[0],E1[1],-34,34,GR)
    f.step('Vestibilità –2: il centro rientra di <b>0,5 cm</b>',
           'Con la vestibilità meno due gradi, il dietro perde un centimetro in tutto. Questo centimetro si divide a metà: zero virgola cinque centimetri al centro e zero virgola cinque centimetri al fianco. Il centro rientra di zero virgola cinque centimetri.')
    f.line(N['A1'],N['C'],GR,3); f.pt('A1',N['A1'][0],N['A1'][1],-50,36,BLU); f.pt('C1',N['C'][0],N['C'][1],-50,34,BLU)
    f.dim(A1,N['A1'],'0,5',off=0.0) if False else None
    f.step('Vestibilità –2: il fianco rientra di <b>0,5 cm</b>',
           'Anche il fianco rientra di zero virgola cinque centimetri, e si trovano i punti B uno e D uno.')
    f.poly(N['side']+[N['E1']],GR,3); f.pt('B1',N['F1'][0],N['F1'][1],6,-14,BLU); f.pt('D1',N['E1'][0],N['E1'][1],10,34,BLU)
    f.step('Si uniscono i nuovi punti: vita con la ripresa invariata','Si unisce il nuovo punto B uno con il nuovo A uno lungo la vita, tenendo la ripresa com\'è, e si ottiene il nuovo contorno.')
    f.poly(N['wF'],GR,3); f.poly(N['wA'],GR,3); f.poly([P['G1'],P['I'],P['G2']],GR,3)
    f.line(N['E1'],N['C'],GR,3)   # fondo D1-C1 (presente nel disegno della prof)
    return f.build()

def sagoma_vv2():
    f=Fig('Sagoma del dietro'); P=geo('dietro'); N=vv(P); R=Rot()
    f.step('Il contorno con v.v. 0° (grigio) e quello con v.v. –2° (nuovo)','In grigio, il contorno del dietro con vestibilità zero. All\'interno, il contorno nuovo, con vestibilità meno due gradi.')
    f.poly(contorno(P),GR,2,True)
    f.poly(N['cont'],INK,3,True)
    f.step('Sagoma del dietro in azzurro','La sagoma del dietro si colora di azzurro. Resta un bordo grigio attorno: è il contorno di partenza.')
    f.poly(N['cont'],GR,2,True,AZ)
    f.step('Diciture: <b>Gonna 1</b>, <b>v.v. –2°</b>, <b>Dietro</b>','Si scrivono Gonna uno, v v meno due gradi, e Dietro.')
    cx=11.5
    f.text(cx,27.5,'Gonna 1',30,'#fff','middle'); f.text(cx,31.5,'v.v. –2°',30,'#fff','middle'); f.text(cx,35.5,'Dietro',30,'#fff','middle')
    f.step('Scritta tecnica: <b>centro dietro DF</b>','Sul lato del centro, la scritta tecnica: centro dietro, D F.')
    R.add(f,21.1,42.5,'centro dietro DF',30,'#fff',-90)
    return R.build(f)

def strisce():
    f=Fig('Davanti e dietro in dieci strisce'); Pd=geo('davanti'); Pt=geo('dietro')
    gap=2.2; sx=Pd['BD']+gap
    def sh(pts,dx): return [(p[0]+dx,p[1]) for p in pts]
    def piece(P,dx,name):
        cont=contorno(P,'E'); G1,G2,G=P['G1'],P['G2'],P['G']
        pk=(G[0],G[1]-0.6)
        # contorno con il picco della ripresa chiusa
        c=[]
        for p in cont:
            c.append(p)
            if p is P['I']: pass
        return cont,pk
    out=[]
    for P,dx,nm in ((Pd,0.0,'davanti'),(Pt,sx,'dietro')):
        out.append((P,dx,nm))
    f.step('Il davanti (a sinistra) e il dietro (a destra), affiancati sul fianco',
           'Il davanti e il dietro del tracciato sono disegnati vicini, uniti sul fianco. Si vedono la vita con la ripresa, il fianco e il fondo.')
    for P,dx,nm in out:
        cont=contorno(P,'E'); f.poly(sh(cont,dx),GR,2,True)
    f.step('La linea orizzontale segna il livello bacino','Una linea orizzontale segna il livello bacino, uno e l\'altro pezzo.')
    for P,dx,nm in out:
        f.line((P['B'][0]+dx,18),(P['D'][0]+dx,18),GR,2)
    f.line((Pd['D'][0],18),(sx+Pt['D'][0],18),GR,2)
    f.step('Dieci strisce verticali, numerate dal centro verso il fianco','Ogni pezzo è diviso in dieci strisce verticali della stessa larghezza. Le strisce sono numerate da uno a dieci, partendo dal centro e andando verso il fianco.')
    for P,dx,nm in out:
        BD=P['BD']; w=BD/10
        for k in range(1,10):
            xs=(k*w) if nm=='davanti' else BD-k*w     # x nel sistema del pezzo
            # y della vita in quel punto
            wa=P['waist_all']; ys=None
            for q0,q1 in zip(wa,wa[1:]):
                if min(q0[0],q1[0])<=xs<=max(q0[0],q1[0]) and q0[0]!=q1[0]:
                    ys=q0[1]+(q1[1]-q0[1])*(xs-q0[0])/(q1[0]-q0[0]); break
            if ys is None:
                sd=P['side']
                for q0,q1 in zip(sd,sd[1:]):
                    if min(q0[0],q1[0])<=xs<=max(q0[0],q1[0]) and q0[0]!=q1[0]:
                        ys=q0[1]+(q1[1]-q0[1])*(xs-q0[0])/(q1[0]-q0[0]); break
            G1,G2,I=P['G1'],P['G2'],P['I']
            if G1[0]<xs<G2[0]:
                leg=(G1,I) if xs<I[0] else (G2,I)
                a,b=leg
                if (b[0]-a[0])!=0 and min(a[0],b[0])<=xs<=max(a[0],b[0]): ys=a[1]+(b[1]-a[1])*(xs-a[0])/(b[0]-a[0])
            f.line((xs+dx,ys),(xs+dx,58),GR,2)
    for P,dx,nm in out:
        BD=P['BD']; w=BD/10
        for k in range(1,11):
            xs=(k-0.5)*w if nm=='davanti' else BD-(k-0.5)*w
            f.text(xs+dx,20.2,str(k),30,GR,'middle')
    return f.build()

FIGS=[dict(slug='T1_mappa_vv2',title='Mappa di trasformazione, v.v. –2°',build=mappa_vv2,voice='FIG_1_MAPPA_VV2'),
      dict(slug='T1_sagoma_vv2',title='Sagoma del dietro, v.v. –2°',build=sagoma_vv2,voice='FIG_1_SAGOMA_VV2'),
      dict(slug='T1_strisce',title='Davanti e dietro in dieci strisce',build=strisce,voice='FIG_1_STRISCE'),
      dict(slug='T1_dietro',title='Il tracciato del dietro',build=lambda:tracciato('dietro'),voice='FIG_1_DIETRO_V2'),
      dict(slug='T1_davanti',title='Il tracciato del davanti',build=lambda:tracciato('davanti'),voice='FIG_1_DAVANTI_V2'),
      dict(slug='T1_sagoma_dietro',title='La sagoma del dietro',build=lambda:sagoma('dietro'),voice='FIG_1_SAGOMA_DIETRO'),
      dict(slug='T1_sagoma_davanti',title='La sagoma del davanti',build=lambda:sagoma('davanti'),voice='FIG_1_SAGOMA_DAVANTI'),
      dict(slug='T1_cintura',title='La cintura',build=cintura,voice='FIG_1_CINTURA'),
]
