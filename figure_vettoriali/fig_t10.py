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

# ---------- N=10  gonna corta con linea jeans ----------
K=7.6
def c10(p): return ((p[0]-236)/K,(p[1]-36)/K)
A=(0,0); C=c10((78,29)); B=(0,12)
# D: dal fianco si scende di 8 cm (UA-13) lungo il fianco
_dl=math.hypot(14,39); _d=(-14/_dl,39/_dl); D=(C[0]+8*_d[0],C[1]+8*_d[1])
E_=((B[0]+D[0])/2,(B[1]+D[1])/2)
B1=(B[0],B[1]+2); D1=(D[0],D[1]+2)
Fm=((B1[0]+D1[0])/2,(B1[1]+D1[1])/2)
_l=math.hypot(B1[0]-D1[0],B1[1]-D1[1]); u=((B1[0]-D1[0])/_l,(B1[1]-D1[1])/_l)   # versore D1->B1
nn=(-u[1],u[0])  # perpendicolare verso il basso
if nn[1]<0: nn=(-nn[0],-nn[1])
G_=(Fm[0]+11*nn[0],Fm[1]+11*nn[1])
F1=(Fm[0]-5*u[0],Fm[1]-5*u[1]); F2=(Fm[0]+5*u[0],Fm[1]+5*u[1])
I_=(F1[0]+9.5*nn[0],F1[1]+9.5*nn[1]); H_=(F2[0]+9.5*nn[0],F2[1]+9.5*nn[1])
M1=c10((25,409)); M1=(M1[0],50); N1=(0.5,math.sqrt(50**2-0.5**2)); N_=(N1[0],N1[1]+8)   # AN1=50 esatto, N1N=8 esatto
_m=math.hypot(0.5,8); M_=(M1[0]-0.5/_m*8,M1[1]+8*8/_m)   # M1M=8 esatto
DLg=c10((152,36)); DLg=(DLg[0],0); DRg=(c10((163,36))[0],0); DMid=(c10((157,36))[0],0)
APEX=E_
side=smooth(remap([(64,68),(55,110),(45,150),(40,192),(36,260),(30,340),(25,409)],(64,68),(25,409),D,M1),by='y')
hem=[M1,(-23.0,50.6),(-9.0,50.95),(-1.5,50.8),N1]
hem_dash=[M_,(-20.3,58.6),(-9.0,58.9),(0.0,58.6),N_]

def dietro():
    f=FX('Il tracciato del dietro, con la tasca')
    f.step('Si parte dalla <b>gonna con piccola svasatura</b> (scheda 1a). Dal fondo base si sale di <b>8 cm</b>: <b>M1</b> ed <b>N1</b>',
      'Si parte dalla gonna con piccola svasatura. La lunghezza gonna si ottiene salendo di otto centimetri dai punti M ed N del fondo base: M uno ed N uno.')
    f.poly([C,DLg,(DLg[0]+0.6,-0.3),DRg,A],c=INK,w=3); f.line(DLg,APEX,c=INK,w=3); f.line(DRg,APEX,c=INK,w=3); f.line(DMid,(DMid[0],5.4),c=INK,w=3)
    f.line(A,B,c=INK,w=4); f.line(B,N1,c=INK,w=4)
    f.curve([C,D]+side[1:],c=INK,w=4); f.curve(hem,c=INK,w=4)
    dashes(f,M1,M_); dashes(f,N1,N_); f.curve(hem_dash,c=RED,w=3,dash=DSH)
    f.pt('A',0,0,10,-8); f.pt('C',*C,-34,-6); f.pt('M',*M_,-34,10,GREY); f.pt('N',*N_,10,26,GREY); f.pt('M1',*M1,-52,8); f.pt('N1',*N1,10,8)
    f.step('<b>Baschina</b>: da <b>A</b> si scende di <b>12 cm</b> (unità antropometrica – 9 cm): <b>B</b>. Dal fianco si scende di <b>8 cm</b> (unità antropometrica – 13 cm): <b>D</b>. Si unisce <b>B</b> con <b>D</b>',
      'Dal punto A si scende di dodici centimetri, cioè l’unità antropometrica meno nove: punto B. Dal fianco si scende di otto centimetri, cioè l’unità antropometrica meno tredici: punto D. Si unisce B con D.')
    f.line(B,D,c=INK,w=4); f.pt('B',*B,10,-6,GREY); f.pt('D',*D,-30,-4); f.pt('E',*E_,14,-4,GREY)
    f.step('<b>Tasca</b>: <b>E</b> è il punto medio di <b>BD</b>. Da <b>B</b> e da <b>D</b> si scende di <b>2 cm</b>: <b>B1</b> e <b>D1</b>',
      'E è il punto medio di B D. Da B e da D si scende di due centimetri: B uno e D uno, uniti da un segmento.')
    dashes(f,D1,B1); f.pt('B1',*B1,10,28,GREY); f.pt('D1',*D1,-62,16,GREY)
    f.step('Sul segmento <b>B1-D1</b> si trova il punto medio <b>F</b>. La perpendicolare lunga <b>11 cm</b> dà <b>G</b>',
      'Sul segmento B uno D uno si trova il punto medio F. La perpendicolare lunga undici centimetri dà G: è la lunghezza della tasca.')
    dashes(f,Fm,G_); f.pt('F',*Fm,12,36,GREY); f.pt('G',*G_,-6,32)
    f.step('Lato tasca: <b>F1</b> e <b>F2</b> a <b>5 cm</b> da <b>F</b>; due perpendicolari lunghe <b>9,5 cm</b> danno <b>H</b> e <b>I</b>. Si unisce <b>I</b> con <b>G</b> e <b>G</b> con <b>H</b>',
      'F uno ed F due sono a cinque centimetri da F. Due perpendicolari a B uno D uno, lunghe nove centimetri e mezzo, danno H e I. Si completa unendo I con G e G con H.')
    f.poly([F1,I_,G_,H_,F2],c=INK,w=4); f.pt('F1',*F1,-56,14); f.pt('F2',*F2,6,36); f.pt('I',*I_,-26,8); f.pt('H',*H_,10,8)
    f.step('Si chiude la ripresa della baschina e si raccordano le linee di <b>vita</b> e <b>bacino</b>',
      'Si conclude chiudendo la ripresa della baschina e raccordando le linee di vita e di bacino.')
    f.line(DLg,APEX,c=RED,w=5); f.line(DRg,APEX,c=RED,w=5)
    return f.build()

# ---- baschina ----
P1=[C,DLg,APEX,D]; P2=[DRg,A,B,APEX]
def rot(p,o,a):
    ca,sa=math.cos(a),math.sin(a); x,y=p[0]-o[0],p[1]-o[1]
    return (o[0]+x*ca-y*sa,o[1]+x*sa+y*ca)
_a1=math.atan2(DLg[1]-APEX[1],DLg[0]-APEX[0]); _a2=math.atan2(DRg[1]-APEX[1],DRg[0]-APEX[0])
TH=_a2-_a1
P1c=[rot(p,APEX,TH) for p in P1]
def baschina():
    f=FX('La baschina'); Y2=24
    f.step('La <b>baschina estratta dalla mappa</b>: due pezzi, divisi dalla ripresa',
      'Dalla mappa si estrae la baschina. È divisa in due pezzi dalla ripresa.')
    f.poly(P1,c=INK,w=3,closed=True); f.poly(P2,c=INK,w=3,closed=True); f.text(-9.5,15,'Baschina estratta dalla mappa',anchor='middle')
    f.step('Il pezzo di sinistra <b>ruota attorno alla punta della ripresa</b> fino a chiuderla',
      'Il pezzo di sinistra ruota attorno alla punta della ripresa, finché la ripresa si chiude.')
    r=7.5
    a0=math.degrees(_a1); a1=math.degrees(_a2)
    f.arc(APEX[0],APEX[1],r,a0,a1,c=RED,w=4)
    f.line((APEX[0]+r*math.cos(_a2)-0.5,APEX[1]+r*math.sin(_a2)-0.2),(APEX[0]+r*math.cos(_a2),APEX[1]+r*math.sin(_a2)),c=RED,w=4)
    f.step('La <b>baschina con ripresa chiusa</b>: la linea di vita diventa dritta',
      'Ora la ripresa è chiusa. I due pezzi sono uniti e la linea di vita diventa dritta.')
    f.poly([(x,y+Y2) for x,y in P1c],c=INK,w=3,closed=True); f.poly([(x,y+Y2) for x,y in P2],c=INK,w=3,closed=True)
    f.text(-9.5,Y2+17,'Baschina con ripresa chiusa',anchor='middle')
    f.step('La <b>sagoma della baschina</b>, rimodellata sulla linea vita e sul fondo, con il <b>centro dietro DF</b>',
      'Si rimodellano la linea di vita e il fondo, e si ottiene la sagoma della baschina. Si scrive centro dietro, D F, cioè drittofilo, e il nome del pezzo: Gonna due.')
    sh=lambda p:((p[0]-290)/K+12,(p[1]-325)/K+22)
    top=samp([(314,325),(335,333),(370,341),(387,345),(412,347),(456,346)],8)
    f.poly([sh(p) for p in top+[(457,449),(290,367)]],c=INK,w=3,closed=True,fill=SAG)
    f.rtext(*sh((365,367)),'Gonna 2',0,size=28)
    f.rtext(*sh((446,398)),'centro dietro DF',-90,size=20)
    f.text(23,Y2+17.8,'Sagoma della baschina',anchor='middle',size=26); f.text(23,Y2+21.8,'rimodellata sulla linea vita',anchor='middle',size=26); f.text(23,Y2+25.8,'e sul fondo',anchor='middle',size=26)
    return f.build()

# ---- sagome dietro: tasca + parte inferiore ----
def sagome_dietro():
    f=FX('Le sagome del dietro')
    f.step('La <b>sagoma della tasca</b>, con il drittofilo <b>DF</b>',
      'La sagoma della tasca ha il drittofilo, la linea che segue il filo del tessuto.')
    T=[(518,38),(592,64),(583,128),(538,134),(505,102)]
    tt=lambda p:((p[0]-505)/K,(p[1]-38)/K)
    f.poly([tt(p) for p in T],c=INK,w=3,closed=True,fill=SAG)
    f.line(tt((572,56)),tt((570,129)),c='#3B6E8F',w=3)
    f.text(6,16,'Sagoma della tasca',anchor='middle',size=26)
    f.step('Sulla tasca si scrive <b>DF</b> e il nome del pezzo: <b>Gonna 2</b>',
      'Sulla sagoma della tasca si scrivono il drittofilo, D F, e il nome del pezzo: Gonna due.')
    f.rtext(*tt((566,84)),'DF',-90,size=26); f.rtext(*tt((540,108)),'Gonna 2',0,size=26)
    f.step('La <b>sagoma della parte inferiore del dietro</b>, con il <b>centro dietro DF</b>',
      'Poi la sagoma della parte inferiore del dietro. Ha il fianco curvo, il fondo leggermente curvo e il centro dietro dritto. Si scrive Gonna due e centro dietro D F, cioè drittofilo.')
    ox=24
    s_=samp([(598,410),(604,330),(613,192),(630,100),(642,66)],8)
    bot=samp([(811,414),(750,418),(700,418),(650,413),(598,410)],8)
    pl=[(642,66),(811,129),(811,414)]+bot[1:]+s_[1:-1]
    pl=[((x-598)/K+ox,(y-66)/K) for x,y in pl]
    f.poly(pl,c=INK,w=3,closed=True,fill=SAG)
    f.rtext((802-598)/K+ox,(320-66)/K,'centro dietro DF',-90,size=30); f.rtext((712-598)/K+ox,(204-66)/K,'Gonna 2',0)
    f.text(ox+14,(440-66)/K,'Sagoma della parte inferiore del dietro',anchor='middle',size=26)
    return f.build()

# ---------- davanti N10 ----------
def d10(p): return ((p[0]-199)/K,(p[1]-14)/K)
WL=d10((27,22)); WA=(0.0,0.0)
Ad=(0,0); Bd=d10((222,64)); Cd=d10((246,175))
Dd=d10((199-76,17.6)); Ed=d10((100,19))
Fd=(Ed[0],Cd[1]+(Cd[0]-Ed[0])*0.047)
cur_DB=remap([(109,21),(112,37),(123,53),(150,62),(187,63),(222,64)],(109,21),(222,64),Dd,Bd)
side_d=smooth([d10(p) for p in [(222,64),(231,95),(240,130),(246,175),(251,300),(256,407)]],by='y',deg=4,n=10)
cur_waist=[WL,d10((86,21)),d10((140,19)),d10((196,14)),Ad]
left_d=[d10((27,22)),d10((21,416))]
hem_d=[d10(p) for p in [(21,416),(60,419),(100,418),(150,416),(200,413),(256,407)]]
hem_dd=[d10(p) for p in [(19,474),(70,477),(140,478),(200,476),(258,472)]]
Hn=d10((256,407))
def davanti():
    f=FX('Il tracciato del davanti')
    f.step('Stessa lunghezza del dietro: <b>fondo accorciato</b> (tratteggio rosso). Si toglie metà della ripresa sul fianco; l’altra metà è lentezza da assorbire nella cintura',
      'Il davanti ha la stessa lunghezza del dietro. Si elimina metà della ripresa sul fianco. L’altra metà è lentezza, da assorbire nella cintura.')
    f.poly([WL,Ed],c=INK,w=3); f.poly([Ed,d10((140,19)),d10((196,14))],c=INK,w=3); f.line(d10((193,14)),Bd,c=INK,w=3)
    f.line(d10((196,14)),d10((199,14)),c=INK,w=3)
    f.line(WL,left_d[1],c=INK,w=4); f.curve(hem_d,c=INK,w=4); f.curve([Ad]+side_d[0:1]+side_d[1:],c=INK,w=4)
    f.line(d10((199,14)),Bd,c=INK,w=3)
    dashes(f,left_d[1],hem_dd[0]); dashes(f,Hn,hem_dd[-1]); f.curve(hem_dd,c=RED,w=3,dash=DSH)
    f.pt('A',0,0,8,-10)
    f.step('<b>Apertura tasca</b> (<b>AB</b>): sulla linea del fianco, da <b>A</b> si scende di <b>7 cm</b> (unità antropometrica – 14 cm): <b>B</b>',
      'Per l’apertura della tasca, sulla linea del fianco, partendo da A, si scende di sette centimetri, cioè l’unità antropometrica meno quattordici. Si fissa il punto B.')
    f.pt('B',*Bd,12,-4)
    f.step('<b>Profondità sacco tasca</b> (<b>BC</b>): da <b>B</b> si scende di <b>14 cm</b> (unità antropometrica – 7 cm): <b>C</b>',
      'Per la profondità del sacco della tasca, da B si scende di quattordici centimetri, cioè l’unità antropometrica meno sette. Si fissa il punto C.')
    f.pt('C',*Cd,12,8)
    f.step('<b>Larghezza apertura tasca</b> (<b>AD</b>): sulla linea della vita, da <b>A</b>, <b>10 cm</b> (unità antropometrica – 11 cm): <b>D</b>. <b>B</b> si unisce a <b>D</b> con una curva',
      'Per la larghezza dell’apertura, sulla linea della vita, da A si riportano dieci centimetri, cioè l’unità antropometrica meno undici. Si fissa D. Poi si unisce B con D con una linea curva.')
    f.pt('D',*Dd,-8,-12); f.curve(cur_DB,c=INK,w=4)
    f.step('<b>Larghezza sacco tasca</b>: si avanza fino a <b>E</b>; da <b>E</b> si scende in perpendicolare fino a <b>F</b>, sulla parallela alla vita tracciata da <b>C</b>. L’angolo si arrotonda',
      'Per la larghezza del sacco, da D si avanza fino al punto E. Da E si scende in perpendicolare fino al punto F, che incontra la parallela alla vita tracciata da C. L’angolo si arrotonda a piacere.')
    r=1.9
    f.line(Ed,(Ed[0],Fd[1]-r),c=INK,w=4); f.pt('E',*Ed,-8,-12)
    f.curve([(Ed[0],Fd[1]-r),(Ed[0]+0.25,Fd[1]-0.6),(Ed[0]+0.9,Fd[1]-0.15),(Ed[0]+r,Fd[1])],c=INK,w=4)
    f.line((Ed[0]+r,Fd[1]),Cd,c=INK,w=4); f.pt('F',*Fd,-30,6)
    return f.build()

def sagome_davanti():
    f=FX('Le sagome del davanti')
    f.step('La <b>sagoma della parte principale del davanti</b>, con il <b>centro davanti DF</b>',
      'La sagoma della parte principale del davanti ha il centro davanti dritto e il fondo leggermente curvo. Si scrive Gonna due e centro davanti D F, cioè drittofilo.')
    kk=7.6
    top=samp([(386,23),(430,21),(467,19)],6)
    pk=samp([(467,20),(470,36),(476,46),(482,52),(488,56),(494,59),(500,61),(506,62),(512,63),(525,63)],6)
    rt=samp(smooth([(578,63),(584,73),(590,88),(596,108),(598,120),(602,140),(605,160),(607,180),(608,200),(610,220),(611,240),(612,260),(613,280),(615,300),(616,320),(617,340),(618,360),(619,380),(620.5,407)],deg=6,n=22,by='y'),3)
    hem=samp([(622,407),(580,412),(520,418),(470,421),(430,422),(384,421)],6)
    pl=top+pk[1:]+[(578,63)]+rt[1:]+hem[1:]
    P0=lambda p:((p[0]-386)/kk,(p[1]-19)/kk)
    f.poly([P0(p) for p in pl],c=INK,w=3,closed=True,fill=SAG)
    f.rtext(P0((495,168))[0],P0((495,168))[1],'Gonna 2',0)
    f.rtext(P0((396,287))[0]+1.5,P0((396,287))[1],'centro davanti DF',-90,size=30)
    f.text(15.5,58.5,'Sagoma della parte',anchor='middle',size=30); f.text(15.5,63,'principale del davanti',anchor='middle',size=30)
    ox=P0((622,0))[0]+6
    f.step('La <b>sagoma del controtasca</b>, con il drittofilo <b>DF</b>',
      'Poi la sagoma del controtasca, con il drittofilo D F.')
    pc=samp([(76,184),(228,174)],2)
    ct=[(62,19),(173,11),(204,74),(213,97),(228,174)]+[(76,183)]
    cr=samp([(76,183),(64,178),(60,168)],4)
    q=lambda p,ox,oy:((p[0]-60)/kk+ox,(p[1]-11)/kk+oy)
    oy=0
    f.poly([q(p,ox,oy) for p in [(62,19),(173,11),(204,74),(213,97),(228,174),(76,184)]+cr[1:]],c=INK,w=3,closed=True,fill=SAG)
    f.rtext(q((83,122),ox,oy)[0],q((83,122),ox,oy)[1],'DF',-90,size=30)
    f.rtext(q((137,59),ox,oy)[0],q((137,59),ox,oy)[1],'Gonna 2',0,size=30); f.rtext(q((137,90),ox,oy)[0],q((137,90),ox,oy)[1],'controtasca',0,size=30)
    f.text(ox+11,27.5,'Sagoma del controtasca',anchor='middle',size=30)
    f.step('La <b>sagoma dell’interno tasca</b>, con il drittofilo <b>DF</b>',
      'Infine la sagoma dell’interno tasca. Ha un lato curvo, che è l’apertura, e il drittofilo D F.')
    oy2=31
    cu=samp([(429,12),(432,32),(440,42),(460,52),(475,55)],6)
    cb=samp([(425,176),(412,176),(404,160)],4)
    pts=[(406,13),(429,12)]+cu[1:]+[(543,55),(558,89),(572,167),(425,176)]+cb[1:]
    q2=lambda p:((p[0]-404)/kk+ox,(p[1]-12)/kk+oy2)
    f.poly([q2(p) for p in pts],c=INK,w=3,closed=True,fill=SAG)
    f.rtext(q2((423,117))[0],q2((423,117))[1],'DF',-90,size=30)
    f.rtext(q2((498,90))[0],q2((498,90))[1],'Gonna 2',0,size=30); f.rtext(q2((498,121))[0],q2((498,121))[1],'interno tasca',0,size=30)
    f.text(ox+11,oy2+26.5,'Sagoma dell’interno tasca',anchor='middle',size=30)
    return f.build()

FIGS=[dict(slug='T10_dietro',title='Il tracciato del dietro, con la tasca',build=dietro,voice='FIG_10_DIETRO'),
      dict(slug='T10_baschina',title='La baschina',build=baschina,voice='FIG_10_BASCHINA'),
      dict(slug='T10_sagome_dietro',title='Le sagome del dietro',build=sagome_dietro,voice='FIG_10_SAGOMEDIETRO'),
      dict(slug='T10_davanti',title='Il tracciato del davanti',build=davanti,voice='FIG_10_DAVANTI'),
      dict(slug='T10_sagome_davanti',title='Le sagome del davanti',build=sagome_davanti,voice='FIG_10_SAGOMEDAVANTI')]
