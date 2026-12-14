# Mappe del docente (Puntinismo/Divisionismo e Futurismo italiano): stessa struttura, stesse parole, ridisegnate in vettoriale.
from PIL import ImageFont
FD='/root/.fonts';FS=34;LH=1.22
_f={}
def font(fs,b='SemiBold'):
    k=(fs,b)
    if k not in _f:_f[k]=ImageFont.truetype(f'{FD}/Figtree-{b}.ttf',fs)
    return _f[k]
def lines(text,w,fs=FS):
    f=font(fs);inner=w-38-14;n=0
    for par in text.split('\n'):
        cur='';n+=1
        for wd in par.split():
            t=(cur+' '+wd).strip()
            if f.getlength(t)>inner and cur:n+=1;cur=wd
            else:cur=t
    return n
def hh(text,w,fs=FS):return int(lines(text,w,fs)*round(fs*LH)+24)
class Map:
    def __init__(s,title,voce):
        s.title=title;s.voce=voce;s.boxes={};s.arrows={};s.steps=[];s.cur=None
    def step(s,si):s.cur=(si,[],[]);s.steps.append(s.cur)
    def box(s,k,x,y,w,col,text,h=None,fs=FS):
        h=h or hh(text,w,fs);s.boxes[k]=(x,y,w,h,col,text);s.cur[1].append(k);return (x,y,w,h)
    def arrow(s,k,x1,y1,x2,y2,line=False):
        s.arrows[k]=(x1,y1,x2,y2)+(('n',) if line else ());s.cur[2].append(k)
    def d(s):return dict(title=s.title,boxes=s.boxes,arrows=s.arrows,steps=[(a,b,c) for a,b,c in s.steps],voce=s.voce)
MAPPE={}
# ---------------- M1 ----------------
def m1():
    m=Map("Che cos'è il Divisionismo?",'MAPPA_1');m.step(0)
    m.step(1)
    cy=315
    m.box('B1',780,250,360,'pesca',"Puntinismo\nDivisionismo",h=130,fs=44)
    h2=hh("pittura sviluppata dopo l'Impressionismo",480);m.box('B2',60,cy-h2//2,480,'paglierino',"pittura sviluppata dopo l'Impressionismo")
    m.arrow('A1',778,cy,544,cy);m.box('L1',590,cy-33,150,'paglierino',"cos'è",h=66)
    h3=hh("fine '800 - inizio '900",360);m.box('B3',1520,cy-h3//2,360,'celeste',"fine '800 - inizio '900")
    m.arrow('A2',1142,cy,1516,cy);m.box('L2',1180,cy-33,290,'paglierino',"dove e quando",h=66)
    def branch(prefix,hx,head,fl,x0,w,rows):
        # head
        pass
    # --- Puntinismo (sinistra)
    m.step(2)
    m.box('B4',300,412,340,'paglierino',"Puntinismo",h=66);m.arrow('A3',860,384,560,408)
    X=80;W=980;y=500
    spx=40
    m.arrow('SL0',298,445,spx,445,True)
    h=hh("in Francia; prima corrente artistica post impressionismo",W-0);m.box('F1',X,y,W,'paglierino',"in Francia; prima corrente artistica post impressionismo")
    m.arrow('SLa',spx,445,spx,y+h//2,True);m.arrow('Sa',spx,y+h//2,X-4,y+h//2);last=y+h//2;y+=h+10
    m.step(3)
    t1="applicano alla pittura studi sulla percezione visiva";t2="piccoli punti di colori per ottenere un terzo colore percepito"
    w1,w2=350,370;hT=max(hh(t1,w1),hh(t2,w2))
    m.box('LT1',X,y+hT//2-33,170,'paglierino',"tecnica",h=66)
    m.box('T1',X+210,y,w1,'paglierino',t1,h=hT);m.box('T2',X+210+w1+16,y,w2,'celeste',t2,h=hT)
    m.arrow('SLb',spx,last,spx,y+hT//2,True);m.arrow('Sb',spx,y+hT//2,X-4,y+hT//2)
    m.arrow('At1',X+172,y+hT//2,X+206,y+hT//2);last=y+hT//2;y+=hT+10
    m.step(4)
    tc="due colori complementari: affiancati si esaltano, mescolati si spengono"
    m.box('C1',X+210,y,w1+w2+16,'paglierino',tc);hc=hh(tc,w1+w2+16)
    y+=hc+10
    m.step(5)
    ha=hh("Georges Seurat",380)
    m.box('LA1',X,y+ha//2-33,170,'paglierino',"artisti",h=66)
    m.box('S1',X+210,y,w1,'menta',"Georges Seurat");m.box('S2',X+210+w1+16,y,w2,'menta',"Paul Signac")
    m.arrow('SLc',spx,last,spx,y+ha//2,True);m.arrow('Sc',spx,y+ha//2,X-4,y+ha//2);m.arrow('Aa1',X+172,y+ha//2,X+206,y+ha//2)
    left_bottom=y+ha
    # --- Divisionismo (destra)
    m.step(6)
    X=1096;W=784;y=500;spx=1062
    m.box('B5',1300,412,340,'paglierino',"Divisionismo",h=66);m.arrow('A4',1060,384,1400,408)
    m.arrow('SR0',1298,445,spx,445,True)
    h=hh("in Italia; interesse ai problemi sociali",W);m.box('F2',X,y,W,'paglierino',"in Italia; interesse ai problemi sociali")
    m.arrow('SRa',spx,445,spx,y+h//2,True);m.arrow('Ra',spx,y+h//2,X-4,y+h//2);last=y+h//2;y+=h+10
    m.step(7)
    t3="simile al puntinismo ma: più libera nell'uso del colore; meno regole scientifiche";t4="filamenti di colori stesi"
    w3,w4=360,220;hT=max(hh(t3,w3),hh(t4,w4))
    m.box('LT2',X,y+hT//2-33,170,'paglierino',"tecnica",h=66)
    m.box('T3',X+206,y,w3,'paglierino',t3,h=hT);m.box('T4',X+206+w3+14,y,w4,'pesca',t4,h=hT)
    m.arrow('SRb',spx,last,spx,y+hT//2,True);m.arrow('Rb',spx,y+hT//2,X-4,y+hT//2);m.arrow('At2',X+172,y+hT//2,X+202,y+hT//2)
    last=y+hT//2;y+=hT+10
    m.step(8)
    p1="Giuseppe Pellizza da Volpedo";p2="Giovanni Segantini";ha=max(hh(p1,w3),hh(p2,w4))
    m.box('LA2',X,y+ha//2-33,170,'paglierino',"artisti",h=66)
    m.box('P1',X+206,y,w3,'menta',p1,h=ha);m.box('P2',X+206+w3+14,y,w4,'menta',p2,h=ha)
    m.arrow('SRc',spx,last,spx,y+ha//2,True);m.arrow('Rc',spx,y+ha//2,X-4,y+ha//2);m.arrow('Aa2',X+172,y+ha//2,X+202,y+ha//2)
    return m
# ---------------- M2 ----------------
def m2():
    m=Map("Che cos'è il Futurismo italiano?",'MAPPA_2');m.step(0)
    cy=315
    m.step(1)
    m.box('B1',780,250,360,'pesca',"Futurismo\nitaliano",h=130,fs=44)
    t="un movimento artistico e culturale italiano, dell'inizio del 1900";h=hh(t,520)
    m.box('B2',60,cy-h//2,520,'paglierino',t);m.arrow('A1',778,cy,584,cy);m.box('L1',610,cy-33,130,'paglierino',"cos'è",h=66)
    # colonna sinistra
    X=100;spx=44;y=420;last=None
    def row(m,key,label,text,col,lw=170,bw=520,step=None):
        nonlocal y,last
        h=hh(text,bw);yc=y+h//2
        m.box('L'+key,X,yc-33,lw,'paglierino',label,h=66);m.box('B'+key,X+lw+40,y,bw,col,text,h=h)
        m.arrow('S'+key,spx,(last if last else yc),spx,yc,True);m.arrow('s'+key,spx,yc,X-4,yc);m.arrow('a'+key,X+lw+2,yc,X+lw+36,yc)
        last=yc;y+=h+10
    m.step(2);row(m,'F',"fondato","dal poeta Tommaso Marinetti a Parigi nel 1909",'paglierino')
    m.arrow('A2',900,384,spx,420,True) if False else None
    m.arrow('Atop0',860,380,860,404,True);m.arrow('Atop',860,404,spx,404,True);m.arrow('Atop1',spx,404,spx,473,True)
    m.step(3);row(m,'T',"la teoria",'1909 - Marinetti\n"Manifesto del futurismo"','celeste')
    m.step(4);row(m,'R',"rifiuta","tutte le forme artistiche tradizionali",'paglierino')
    m.step(5)
    # esalta: due scatole affiancate
    t1="velocità, energia, automobile, aereo";t2="la guerra (vicino al Fascismo)";w1=300;w2=300;h=max(hh(t1,w1),hh(t2,w2));yc=y+h//2
    m.box('LE',X,yc-33,170,'paglierino',"esalta",h=66);m.box('E1',X+210,y,w1,'paglierino',t1,h=h);m.box('E2',X+210+w1+16,y,w2,'lilla',t2,h=h)
    m.arrow('SE',spx,last,spx,yc,True);m.arrow('sE',spx,yc,X-4,yc);m.arrow('aE',X+172,yc,X+206,yc)
    # artisti (destra, accanto al centro)
    m.step(8)
    ta="Umberto Boccioni, Giacomo Balla, Fortunato Depero, Carlo Carrà, Gino Severini";h=hh(ta,500)
    m.box('BA',1380,cy-h//2,500,'menta',ta);m.arrow('A3',1142,cy,1376,cy);m.box('LA',1180,cy-33,190,'paglierino',"artisti",h=66)
    # colonna destra
    X2=960;spx2=914;y=420
    m.step(6)
    t1="forza, giovinezza, sfida, battaglia";t2="Sport\nciclismo, automobilismo, corse di cavalli, calcio, ecc.";w1=340;w2=350;h=max(hh(t1,w1),hh(t2,w2));yc=y+h//2
    m.box('LI',X2,yc-33,150,'paglierino',"ideali",h=66);m.box('I1',X2+190,y,w1,'paglierino',t1,h=h);m.box('I2',X2+190+w1+16,y,w2,'paglierino',t2,h=h)
    m.arrow('Atop2',1040,386,1034,476);m.arrow('sI',spx2,yc,X2-4,yc);m.arrow('aI',X2+152,yc,X2+186,yc);lastr=yc;y+=h+10
    m.step(7)
    p=[("linee-forza: rappresentano il movimento",'paglierino'),("scomposizione del movimento",'paglierino'),("scomposizione di luce e colori",'paglierino'),("colori vivaci",'paglierino')]
    hp1=max(hh(p[0][0],w1),hh(p[1][0],w2));hp2=max(hh(p[2][0],w1),hh(p[3][0],w2));hp=hp1+10+hp2;yc=y+hp//2
    m.box('LP',X2,yc-33,150,'paglierino',"pittura",h=66)
    m.box('P1',X2+190,y,w1,'paglierino',p[0][0],h=hp1);m.box('P2',X2+190+w1+16,y,w2,'paglierino',p[1][0],h=hp1)
    m.box('P3',X2+190,y+hp1+10,w1,'paglierino',p[2][0],h=hp2);m.box('P4',X2+190+w1+16,y+hp1+10,w2,'paglierino',p[3][0],h=hp2)
    m.arrow('SI2',spx2,lastr,spx2,yc,True);m.arrow('sP',spx2,yc,X2-4,yc);m.arrow('aP',X2+152,yc,X2+186,yc)
    m.steps.sort(key=lambda s:s[0])
    return m
for k,f in (('M1',m1),('M2',m2)):
    mm=f();MAPPE[k]=mm.d()
if __name__=='__main__':
    for k,M in MAPPE.items():
        print(k,'bottom',max(b[1]+b[3] for b in M['boxes'].values()),'right',max(b[0]+b[2] for b in M['boxes'].values()))
