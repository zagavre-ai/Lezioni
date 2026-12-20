from scena import box,text,arrow
import lez
def cam_els(t0=0.0):
    return [text(1428,148,412,'',t0,st='height:309px;border-radius:18px;box-shadow:0 14px 34px rgba(60,70,90,.28);background:#f4f6fa;opacity:1'),
            text(1428,462,416,'<div style="font-family:BG;font-weight:800;font-size:30px;line-height:1.1">Giorgio Mazzotti</div><div style="font-weight:800;font-size:20px;letter-spacing:.06em;margin-top:2px">PROF. DI PSICOLOGIA</div>',t0,st='padding:14px 22px;background:#FFE600;transform:rotate(-1.4deg);box-shadow:0 8px 20px rgba(60,70,90,.22);border-radius:4px;width:416px')]
def cop(prof,t0=0.3,step=0.25):
    e=[text(80,300,1000,'PSICOLOGIA · VIDEOLEZIONE',t0,fs=26,c='#2060AF',st='letter-spacing:.2em;font-weight:700'),
       text(80,345,1300,'LA MEMORIA',t0+.2,fs=150,st="font-family:'BG';font-weight:800;line-height:1;color:#0B1530"),
       text(80,520,90,'',t0+.5,st='height:8px;background:#2060AF;border-radius:4px'),
       text(80,585,1260,'',t0+.6,st='height:350px;background:#F4F7FC;border-radius:22px;box-shadow:0 10px 30px rgba(60,70,90,.12)'),
       text(116,610,400,'ARGOMENTI',t0+.7,fs=22,c='#2060AF',st='letter-spacing:.2em;font-weight:800')]
    for i,(a,_) in enumerate(lez.ARG):
        e.append(text(116,660+i*68,1180,'<span style="color:#2060AF;font-weight:800">%d</span>&nbsp;&nbsp; %s'%(i+1,a),t0+.9+i*step,fs=34,al='left'))
    if prof:e+=cam_els(0)
    return e
def argomenti(st):
    """st: tempi frase (0: «Ecco gli argomenti…», 1..4 un argomento ciascuno)"""
    e=[text(80,150,1700,'Gli argomenti della lezione',st[0][0]+.1,fs=64,st="font-family:'BG';font-weight:800;color:#2060AF")]
    for i,(a,b) in enumerate(lez.ARG):
        s,en=st[i+1]
        e.append(box('g%d'%i,80,260+i*165,1760,135,'bianco','<span style="color:#2060AF;font-weight:800;font-size:52px;margin-right:28px">%d</span><span style="text-align:left;font-size:42px">%s</span>'%(i+1,a),s,fs=42,lit=[(s,en)],st='justify-content:flex-start;padding-left:40px'))
    return e
import scena as S
def _T(e,t1):
    e['t1']=t1;return e
def ap(n,st):
    """st = [(a,b)] per frase; restituisce (titolo, els)"""
    A=lambda i:st[i][0];Z=lambda i:st[i][1]+0.2;els=[]
    if n==1:
        X=[80,450,820,1190,1560]
        defs=[('grigio','STIMOLI dagli organi di senso',''),('pagl','ATTENZIONE','seleziona gli stimoli interessanti, gli altri restano sullo sfondo'),('celeste','MEMORIA SENSORIALE','fotografia istantanea: un tempo brevissimo'),('menta','MEMORIA A BREVE TERMINE','circa 30 secondi · circa 7 pezzi'),('lilla','MEMORIA DI LAVORO','manipola le informazioni: comprendere un testo, fare un calcolo')]
        for i,(c,h,cap) in enumerate(defs):
            els.append(S.box('b%d'%i,X[i],300,290,210,c,h,A(i),fs=34,lit=[(A(i),Z(i))]))
            if i:els.append(S.arrow([[X[i-1]+290,405],[X[i],405]],A(i),.45))
            if cap:els.append(S.text(X[i]-10,540,310,cap,A(i)+.3,fs=34,al='center',st='font-weight:500'))
        for j in range(7):els.append(S.box('q%d'%j,1190+j*40-0,800,30,30,'menta','',A(3)+.6+j*.12,fs=20))
        els.append(S.text(1100,840,480,'7 pezzi',A(3)+1.6,fs=34,al='center'))
        return 'Approfondimento · dallo stimolo al ricordo',els
    if n==2:
        els.append(S.box('c0',560,240,800,96,'pesca','MEMORIA A LUNGO TERMINE: un archivio con cinque cassetti',A(0),fs=34,lit=[(A(0),Z(0))]))
        D=[('pagl','MEMORIA SEMANTICA','una formula chimica, la lunghezza di un fiume'),('menta','MEMORIA EPISODICA',"un'uscita con un amico"),('lilla','MEMORIA EMOZIONALE','i ricordi piacevoli o dolorosi degli eventi più significativi'),('celeste','MEMORIA PROCEDURALE','guidare la bicicletta, suonare uno strumento'),('bianco','MEMORIA PROSPETTICA','agenda interna: le azioni che dobbiamo compiere')]
        for i,(c,h,ex) in enumerate(D):
            x=80+i*356;a=A(i+1)
            els.append(S.arrow([[960,340],[960,380],[x+160,380],[x+160,426]],a,.5))
            els.append(S.box('d%d'%i,x,430,330,150,c,h,a,fs=34,lit=[(a,Z(i+1))]))
            els.append(S.text(x,610,330,ex,a+.4,fs=34,al='center',st='font-weight:500'))
        return 'Approfondimento · i cinque cassetti della memoria a lungo termine',els
    if n==3:
        els.append(S.box('e0',80,260,800,100,'pagl','Ebbinghaus: liste di sillabe senza senso',A(0),fs=34,lit=[(A(0),Z(0))],t1=A(3)))
        els.append(dict(S.arrow([[160,820],[160,420]],A(1),.5),t1=A(3)));els.append(dict(S.arrow([[160,820],[960,820]],A(1),.5),t1=A(3)))
        els.append(S.text(60,380,200,'ricordo',A(1),fs=34,t1=A(3)));els.append(S.text(780,840,200,'tempo',A(1),fs=34,t1=A(3)))
        els.append(dict(k='curve',d='M170,440 C230,700 330,760 520,790 S800,812 940,816',sw=8,c='#2060AF',t0=A(1)+.3,d_=0,t1=A(3),**{}) if False else dict(k='curve',d='M170,440 C230,700 330,760 520,790 S800,812 940,816',sw=8,c='#2060AF',t0=A(1)+.3,t1=A(3)))
        els.append(S.text(260,470,620,"l'oblio è rapidissimo nelle prime ore, poi si stabilizza",A(1)+.8,fs=34,st='font-weight:500',t1=A(3)))
        hs=[300,280,110,90,80,100,120,260,300]
        for i,h in enumerate(hs):
            els.append(dict(S.box('s%d'%i,1050+i*82,820-h,68,h,'menta' if h>200 else 'grigio','',A(2)+.2+i*.1,fs=20),t1=A(3)))
        els.append(S.text(1040,840,300,'inizio',A(2)+1.2,fs=34,t1=A(3)));els.append(S.text(1590,840,300,'fine',A(2)+1.2,fs=34,al='right',t1=A(3)))
        els.append(S.text(1050,330,780,"effetto seriale: si ricordano meglio gli elementi iniziali e finali",A(2)+.4,fs=34,al='center',st='font-weight:500',t1=A(3)))
        els.append(S.box('b0',80,380,640,170,'pagl','Bartlett: storie e racconti con un significato',A(3),fs=34,lit=[(A(3),Z(3))],t1=A(4)))
        els.append(S.arrow([[720,465],[1000,465]],A(3)+.8,.5))
        els.append(S.box('b1',1000,380,840,170,'lilla','ricordare è ricostruire: si accorcia, si semplifica, si adatta ai propri schemi mentali e culturali',A(3)+1.2,fs=34,t1=A(4)))
        for i,(c,h) in enumerate([('pagl','un interesse moderato'),('menta','il materiale ben organizzato'),('lilla','agende e promemoria')]):
            els.append(S.box('f%d'%i,80+i*600,430,560,200,c,h,A(4)+.3+i*.9,fs=40,lit=[(A(4)+.3+i*.9,A(4)+1.2+i*.9)]))
        return 'Approfondimento · come funziona il ricordo',els
    if n==4:
        T=lambda e:_T(e,A(4))
        els+= [T(S.arrow([[100,520],[1820,520]],A(0),.8)),T(S.box('tr',700,360,520,110,'lilla','TRAUMA · malattia · forte stress',A(0)+.3,fs=34,lit=[(A(0),Z(0))])),
               T(S.text(140,560,600,'prima',A(0)+.6,fs=40,st='font-weight:800')),T(S.text(1180,560,600,'dopo',A(0)+.6,fs=40,al='right',st='font-weight:800'))]
        els.append(_T(S.box('r1',100,620,780,150,'celeste','AMNESIA RETROGRADA: non si ricordano gli eventi precedenti al trauma',A(1),fs=34,lit=[(A(1),Z(1))]),A(3)))
        els.append(_T(S.box('r2',1040,620,780,150,'menta','AMNESIA ANTEROGRADA: non si fissano gli eventi nuovi successivi al trauma',A(2),fs=34,lit=[(A(2),Z(2))]),A(3)))
        els.append(_T(S.box('r3',100,800,1720,120,'pesca','AMNESIA RETROANTEROGRADA: sono colpiti entrambi i periodi',A(3),fs=34,lit=[(A(3),Z(3))]),A(4)))
        for i,(c,h) in enumerate([('menta','AMNESIA PSICOGENA: il cervello è integro'),('lilla','forti stati di agitazione emotiva'),('pagl',"l'accesso ai ricordi è bloccato")]):
            a=A(4)+.3+i*1.4
            els.append(_T(S.box('p%d'%i,80+i*620,380,540,170,c,h,a,fs=34,lit=[(a,a+1.4)]),A(5)))
            if i:els.append(_T(S.arrow([[80+i*620-70,465],[80+i*620-8,465]],a,.4),A(5)))
        for i,(c,h) in enumerate([('pagl',"DEMENZA DI ALZHEIMER: perdita della memoria a breve termine"),('lilla','confusione, afasia e agnosia'),('pesca',"perdita dell'autosufficienza")]):
            a=A(5)+.3+i*2.2
            els.append(S.box('z%d'%i,80+i*620,380,540,190,c,h,a,fs=34,lit=[(a,a+2.2)]))
            if i:els.append(S.arrow([[80+i*620-70,475],[80+i*620-8,475]],a,.4))
        return 'Approfondimento · quando la memoria si interrompe',els
def glossario(st):
    T=[("Attenzione","strumento di selezione psicologica: sceglie gli stimoli interessanti ed evita la dispersione delle energie mentali"),
       ("Memoria sensoriale","fotografia istantanea della realtà: trattiene informazioni visive o acustiche per un tempo brevissimo"),
       ("Memoria a breve termine","registra i dati utili nel momento presente; dura circa 30 secondi e contiene circa 7 pezzi di informazione"),
       ("Memoria di lavoro","permette di manipolare temporaneamente le informazioni durante compiti complessi"),
       ("Memoria a lungo termine","il contenitore dei ricordi stabili, che in teoria non si dimenticano mai"),
       ("Oblio","la perdita dei ricordi; è una funzione fisiologica che fa spazio a nuove informazioni"),
       ("Effetto seriale","di una lista si ricordano meglio gli elementi iniziali e finali"),
       ("Amnesia","perdita parziale o totale della memoria dovuta a patologie"),
       ("Afasia","incapacità di formulare e comprendere le parole"),
       ("Agnosia","mancata capacità di riconoscere oggetti, luoghi, familiari e volti delle persone care")]
    els=[]
    for i,(t,d) in enumerate(T):
        a=st[i+1][0];z=st[i+1][1]+0.5;cols=['pagl','celeste','menta','lilla','pesca'][i%5]
        els.append(S.box('g%d'%i,200,330,1520,170,cols,t,a,fs=76,t1=z,st='font-family:BG;font-weight:800'))
        els.append(S.text(200,540,1520,d[0].upper()+d[1:]+'.',a+.5,fs=50,al='center',st='font-weight:500;line-height:1.3',t1=z))
        els.append(S.text(200,900,1520,'%d / %d'%(i+1,len(T)),a,fs=30,al='center',c='#2060AF',t1=z))
    return 'Glossario',els
def compiti(st,C,fs=38):
    els=[]
    for i,c in enumerate(C):
        a,b=st[i+1]
        els.append(S.box('k%d'%i,80,250+i*170,1760,150,'bianco','<span style="color:#2060AF;font-weight:800;margin-right:22px">%d</span><span style="text-align:left">%s</span>'%(i+1,c),a,fs=fs,lit=[(a,b)],st='justify-content:flex-start;padding:10px 30px;font-weight:500'))
    a=st[5][0]
    els.append(S.text(80,940,1760,'Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.',a,fs=34,al='center',c='#2060AF'))
    return 'Compiti',els
