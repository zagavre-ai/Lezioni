# Approfondimenti animati (diagrammi che si costruiscono con la voce) e schermi di ripasso
import sys; sys.path.insert(0,'/home/user/w/b')
from gfx2 import *
CSSA=f""".bx{{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;border-radius:20px;border:4px solid rgba(255,255,255,.35);background:rgba(255,255,255,.09);color:#fff;font-weight:700;font-size:46px;line-height:1.15;padding:10px 22px}}
.bx.y{{background:{GIALLO};color:{NOTTE};border-color:{GIALLO}}} .bx.w{{background:#fff;color:{NOTTE};border-color:#fff}} .bx.g{{background:rgba(255,255,255,.04);color:#C9D5EE;border-style:dashed}}
.bx.cur{{box-shadow:0 0 0 7px {GIALLO}}} .ar{{position:absolute;font-size:70px;color:{GIALLO};font-weight:800;line-height:1}}
.tg{{position:absolute;font-weight:700;font-size:38px;color:{GIALLO}}} .hd{{position:absolute;left:120px;top:96px}}"""
def A(n,k):
    """approfondimento n, passo k (0..); elementi con step<=k visibili, quello == k evidenziato"""
    E_=[]
    def bx(step,x,y,w,h,t,cl=''): E_.append((step,f"<div class='bx {cl}' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px'>{t}</div>"))
    def ar(step,x,y,t='↓'): E_.append((step,f"<div class='ar' style='left:{x}px;top:{y}px'>{t}</div>"))
    def tg(step,x,y,t): E_.append((step,f"<div class='tg' style='left:{x}px;top:{y}px'>{t}</div>"))
    if n==1:
        T="Dalla crisi alla rinascita"
        for i,t in enumerate(["PESTILENZE","CARESTIE","GUERRE"]): bx(1,120+i*590,300,540,90,t)
        ar(2,935,395); bx(2,330,470,1260,100,"un forte senso di PRECARIETÀ")
        ar(2,935,572); bx(2,330,650,1260,100,"si cerca una via di RINASCITA")
        bx(3,330,770,1260,110,"FIDUCIA nelle capacità umane: l'uomo al centro",'y')
        bx(4,120,905,460,100,"gli antichi"); bx(4,1340,905,460,100,"la loro epoca"); bx(4,620,905,680,100,"ETÀ DI MEZZO = Medioevo",'w')
        tg(5,600,1010,"per loro: mille anni di buio")
        tg(6,1240,1010,"ma non solo buio")
    if n==2:
        T="Pico della Mirandola"
        bx(1,120,290,900,110,"creature divine",'g'); bx(1,120,470,900,150,"L'UOMO: posizione mediana",'y'); bx(1,120,690,900,110,"creature più basse",'g')
        bx(2,1100,290,700,150,"libero arbitrio"); ar(2,1370,445,'↑ rigenerarsi'); ar(2,1370,640,'↓ degenerare')
        bx(3,120,840,1680,130,"«faber fortunae suae»: artefice del proprio destino",'w')
        tg(4,120,990,"il timor di Dio resta, ma la rigida mentalità medievale comincia a essere superata")
        T2="Discorso sulla dignità dell'uomo (De hominis dignitate)"
    if n==3:
        T="La prospettiva e il nuovo ruolo dell'artista"
        bx(1,120,290,560,130,"pittura, scultura, architettura",'g'); ar(1,700,320,'→'); bx(1,790,290,360,130,"arti a sé",'y')
        bx(2,120,470,820,100,"artigiano anonimo",'g'); ar(2,960,470,'→'); bx(2,1060,470,740,100,"intellettuale riconosciuto",'y')
        for i,t in enumerate(["Leonardo da Vinci","Michelangelo","Raffaello"]): bx(2,120+i*600,590,560,80,t,'w')
        E_.append((3,f"<svg style='position:absolute;left:1180px;top:290px' width='700' height='150'><g stroke='#FFE600' stroke-width='4' fill='none'><rect x='20' y='10' width='660' height='130' stroke='#fff'/><line x1='20' y1='10' x2='350' y2='75'/><line x1='680' y1='10' x2='350' y2='75'/><line x1='20' y1='140' x2='350' y2='75'/><line x1='680' y1='140' x2='350' y2='75'/><circle cx='350' cy='75' r='8' fill='#FFE600'/></g></svg>"))
        bx(3,120,720,1680,110,"spazio tridimensionale su un supporto bidimensionale: natura in modo realistico",'')
        bx(4,420,870,1080,110,"La Scuola di Atene · Raffaello",'y')
    if n==4:
        T="La stampa a caratteri mobili"
        bx(1,120,290,1680,110,"1455 · Magonza · Johann Gutenberg",'y')
        bx(2,120,440,700,150,"PRIMA: libri scritti a mano",'g'); ar(2,860,480,'→'); bx(3,960,440,840,150,"ORA: migliaia di copie, tempi ridotti, costi contenuti",'')
        tg(3,960,605,"nascono le tipografie")
        bx(4,120,690,1680,130,"Venezia · Aldo Manuzio: il libro di piccolo formato, il tascabile",'w')
        bx(5,120,860,1680,110,"cultura più indipendente dai dogmi religiosi: esame critico",'')
    els=''.join(h.replace("class='bx ","class='bx cur ") if (s==k and ('class=\'bx' in h)) and 'cur' not in h else h for s,h in E_ if s<=k)
    sub=f"<div class='tg' style='left:120px;top:210px;font-size:34px;color:#C9D5EE'>{E(T2)}</div>" if n==2 else ''
    body=f"<div class='k' style='left:120px;top:122px;font-size:30px'>APPROFONDIMENTO</div><div class='big' style='top:160px;font-size:68px'>{E(T)}</div>{sub}{els}<div class='fl2' style='bottom:20px'>STORIA</div>"
    return dark(body,CSSA)
