"""Argomento 8: gonna con pannello a sovrapposizione (PDF pp. 34-36). Lunghezza finita 63 cm (UA x 3), vestibilità nulla."""
from sk_base import *

LEN=63.0; HIP=UA-3.0; BASEHEM=58.0
GAP=14.0                                  # distanza tra le due mappe (solo disegno)

def geom(kind):
    P=base(kind); BD=P['BD']; W0=P['A1']; F1=P['F1']
    G=(0.0,W0[1]+15.0); H=(BD,HIP)
    I=(0.0,G[1]+23.0); L=(BD,I[1]); M=(BD+2.0,I[1])
    return dict(P=P,BD=BD,W0=W0,F1=F1,G=G,H=H,I=I,L=L,M=M,
                GH=cr_sample([G,((G[0]+H[0])/2,(G[1]+H[1])/2-1.3),H],14),
                SIDE=cr_sample(P['side'],14),DX=P['G'][0])
GD=geom('davanti'); GB=geom('dietro')

def mapx(k,x):
    """davanti: centro a sinistra (x invariato); dietro: specchiato, centro a destra"""
    return x if k=='davanti' else GD['BD']+GAP+GB['BD']-x
def mp(k,p): return (mapx(k,p[0]),p[1])
def draw_map(f,k):
    g=GD if k=='davanti' else GB
    m=lambda p:mp(k,p); W0=g['W0']; F1=g['F1']; BD=g['BD']
    dx=g['DX']
    f.poly([m(W0),m((dx-0.6,W0[1]-(dx-0.6)*(W0[1]-F1[1])/F1[0])),m((dx,W0[1]-dx*(W0[1]-F1[1])/F1[0]-0.55)),m((dx+0.6,W0[1]-(dx+0.6)*(W0[1]-F1[1])/F1[0])),m(F1)],INK,3)
    f.poly([m(p) for p in g['SIDE']],INK,3)
    f.line(m(g['H']),m((BD,LEN)),INK,3); f.line(m(W0),m((0,LEN)),INK,3)
    f.line(m((0,LEN)),m((BD,LEN)),INK,3)
def lbl(f,k,name,p,where,dy):
    """where='c' punto sul centro, 's' sul fianco; la scritta sta dal lato esterno della mappa"""
    q=mp(k,p); w=19*len(name)+6
    right=(where=='s')==(k=='davanti') if where!='in' else (k!='davanti')
    f.pt(name,q[0],q[1],12 if right else -12-w,dy)

def mappa():
    f=RFig('Mappa del davanti e del dietro')
    f.step('Mappa del <b>davanti</b> (a sinistra) e del <b>dietro</b> (a destra): tracciati base con la ripresa non chiusa','Si parte dai tracciati base del davanti e del dietro. Le riprese originali non vengono chiuse: servono per creare l’effetto di piccoli sbuffi.')
    for k in ('davanti','dietro'): draw_map(f,k)
    for k in ('davanti','dietro'):
        g=GD if k=='davanti' else GB
        lbl(f,k,'A',g['W0'],'c',-12); lbl(f,k,'C',g['F1'],'s',-12)
    f.step('Lunghezza: da <b>B</b> e <b>D</b> si scende di <b>5 cm</b>: <b>E</b> al centro, <b>F</b> sul fianco','Per la lunghezza della gonna si scende di cinque centimetri dai punti B e D, e si fissano il punto E sul fondo del centro e il punto F sul fondo del fianco. La lunghezza finita è sessantatré centimetri, UA, cioè unità antropometrica, per tre.')
    for k in ('davanti','dietro'):
        g=GD if k=='davanti' else GB; BD=g['BD']
        f.line(mp(k,(0,BASEHEM)),mp(k,(BD,BASEHEM)),RED,3,'10 7')
        lbl(f,k,'B',(0,BASEHEM),'c',-6); lbl(f,k,'D',(BD,BASEHEM),'s',-6)
        lbl(f,k,'E',(0,LEN),'c',30); lbl(f,k,'F',(BD,LEN),'s',30)
    f.step('Baschina: da <b>A</b> si scende di <b>15 cm</b> (<b>G</b>), da <b>C</b> di <b>18 cm</b> (<b>H</b>); linea leggermente arcuata','La baschina si definisce scendendo di quindici centimetri dal punto A, sulla linea del centro, per trovare il punto G. Si scende poi di diciotto centimetri dal punto C, sul fianco, per fissare il punto H. Si uniscono i due punti con una linea leggermente arcuata.')
    for k in ('davanti','dietro'):
        g=GD if k=='davanti' else GB
        f.poly([mp(k,p) for p in g['GH']],INK,3)
        lbl(f,k,'G',g['G'],'c',-8); lbl(f,k,'H',g['H'],'s',-4)
    f.step('Telo centrale: da <b>G</b> si scende di <b>23 cm</b> (<b>I</b>); parallela al fondo fino al fianco (<b>L</b>)','Il telo centrale a sovrapposizione si costruisce partendo dal punto G e scendendo sulle linee del centro di ventitré centimetri, per fissare il punto I. Da questo punto si traccia una linea parallela al fondo fino a intersecare la linea del fianco, nel punto L.')
    for k in ('davanti','dietro'):
        g=GD if k=='davanti' else GB
        f.line(mp(k,g['I']),mp(k,g['L']),INK,3)
        lbl(f,k,'I',g['I'],'c',8); lbl(f,k,'L',g['L'],'in',-12)
    f.step('Il segmento <b>IL</b> si prolunga di <b>2 cm</b> verso l’esterno: <b>M</b>, collegato a <b>H</b>','Il segmento I L viene prolungato verso l’esterno di due centimetri, per individuare il punto M, che si collega infine al punto H.')
    for k in ('davanti','dietro'):
        g=GD if k=='davanti' else GB
        f.line(mp(k,g['L']),mp(k,g['M']),INK,3); f.line(mp(k,g['H']),mp(k,g['M']),INK,3)
        lbl(f,k,'M',g['M'],'s',30)
    f.step('Segni del drittofilo','Sulle mappe si riportano i segni del drittofilo, la direzione del filo del tessuto.')
    for k in ('davanti','dietro'):
        f.line(mp(k,(10.1,21.6)),mp(k,(10.1,31.5)),INK,2)
        f.line(mp(k,(0,47.0)),mp(k,(0.8,47.0)),INK,2)      # tacca sul centro (c'è nel disegno della prof)
    return f.build()

# ---- sagome: per ciascun pezzo, davanti (a sinistra) e dietro (a destra, specchiato) come nel disegno della prof
XC=GD['BD']+7.0+GB['BD']
def place(kind,pts):
    return pts if kind=='davanti' else [(XC-x,y) for x,y in pts]
def px(kind,x): return x if kind=='davanti' else XC-x
def piece_geoms(g):
    W0,F1,BD,G,H,I,L,M=g['W0'],g['F1'],g['BD'],g['G'],g['H'],g['I'],g['L'],g['M']
    dx=g['DX']
    wpk=lambda x:W0[1]-x*(W0[1]-F1[1])/F1[0]
    top=[W0,(dx-0.6,wpk(dx-0.6)),(dx,wpk(dx)-0.55),(dx+0.6,wpk(dx+0.6)),F1]
    bas=top+list(g['SIDE'][1:])+g['GH'][::-1][1:]      # baschina: vita, fianco fino a H, arco H-G
    telo=g['GH']+[M,I]                                 # telo centrale: arco G-H, H-M, M-I, I-G
    sotto=g['GH']+[(BD,LEN),(0,LEN)]                   # sottogonna: arco G-H, fianco, fondo
    return bas,telo,sotto
def fig_pezzo(idx,titolo,nome_pezzo,righe,voce):
    stack=(idx==0)          # baschina: davanti sopra e dietro sotto, cosi' la scritta del centro entra a 30 px
    def build():
        f=RFig('Sagome: '+titolo)
        polys={}
        DY=22.0
        def pl(kind,pts):
            if not stack: return place(kind,pts)
            return pts if kind=='davanti' else [(24.0-x,y+DY) for x,y in pts]
        def pxx(kind,x):
            if not stack: return px(kind,x)
            return x if kind=='davanti' else 24.0-x
        for kind in ('davanti','dietro'):
            g=GD if kind=='davanti' else GB
            polys[kind]=piece_geoms(g)[idx]
            f.step('<b>%s</b>, parte del %s'%(titolo,kind),voce[kind])
            f.poly(pl(kind,polys[kind]),GRY,2,True,CY)
        f.step('Scritte tecniche: <b>Gonna 1g</b>, <b>%s</b>, centro davanti <b>DF</b> e centro dietro <b>DF</b>'%titolo,'Su ogni sagoma si riportano chiaramente le indicazioni tecniche: il nome del modello, gonna uno g, il centro davanti, D F, e il centro dietro, D F.')
        for kind in ('davanti','dietro'):
            ys=[p[1] for p in polys[kind]]; yc=[p[1] for p in polys[kind] if p[0]<0.01]; ymid=(min(ys)+max(ys))/2+(DY if (stack and kind=='dietro') else 0)
            ymt=(min(yc)+max(yc))/2+(DY if (stack and kind=='dietro') else 0)
            cx=pxx(kind,12.5)
            for n,t in enumerate(righe):
                f.text(cx,ymid-(len(righe)-1)*2.5+n*5.0-(3 if idx==0 else 0),t,30,WHT,'middle')
            f.rtext(pxx(kind,1.6),ymt,'centro %s DF'%kind,-90,WHT,30)
        return f.build()
    return build
VOCE_B=dict(davanti='Dalla mappa si estraggono le sagome. Questa è la baschina del davanti. Porta il nome del modello, gonna uno g, e il centro davanti, D F.',
            dietro='Questa è la baschina del dietro, con il nome del modello, gonna uno g, e il centro dietro, D F.')
VOCE_T=dict(davanti='Dalla mappa di trasformazione si estraggono le diverse sagome. Poi il telo centrale a sovrapposizione del davanti: è il pannello che parte dal punto G e scende di ventitré centimetri. Su ogni sagoma si riportano il centro davanti, D F, e la direzione del drittofilo.',
            dietro='E il telo centrale del dietro, con il centro dietro, D F, e la direzione del drittofilo.')
VOCE_S=dict(davanti='Infine la sottogonna del davanti, che arriva fino al fondo. Per la cintura si prepara un rettangolo di carta, alto tre centimetri, misura finita, e lungo quanto il doppio della semicirconferenza vita, con gli eventuali valori per la vestibilità.',
            dietro='E la sottogonna del dietro, con il centro dietro, D F e la direzione del drittofilo.')
sagome_b=fig_pezzo(0,'Baschina','Baschina',['Gonna 1g','Baschina'],VOCE_B)
sagome_t=fig_pezzo(1,'Telo centrale','Telo centrale',['Gonna 1g','Telo centrale'],VOCE_T)
sagome_s=fig_pezzo(2,'Sottogonna','Sottogonna',['Gonna 1g','Sottogonna'],VOCE_S)

FIGS=[dict(slug='T8_MAPPA',title='Mappa del davanti e del dietro con lettere di trasformazione',build=mappa,voice='FIG_8_MAPPA'),
      dict(slug='T8_BASCHINA',title='Sagome della baschina, davanti e dietro',build=sagome_b,voice='FIG_8_BASCHINA'),
      dict(slug='T8_TELO',title='Sagome del telo centrale, davanti e dietro',build=sagome_t,voice='FIG_8_TELO'),
      dict(slug='T8_SOTTOGONNA',title='Sagome della sottogonna, davanti e dietro',build=sagome_s,voice='FIG_8_SOTTOGONNA')]
