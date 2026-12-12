import sys,random; sys.path.insert(0,'/tmp/w/build')
from mappe import *
def at(s,e=None,d=0,u=None,m=None,hl=None,bob=None):
    a=f' data-s="{s}"'
    if e is not None:a+=f' data-e="{e}"'
    if d:a+=f' data-d="{d}"'
    if u:a+=f' data-u="{u}"'
    if m:a+=f' data-m="{m}"'
    if hl is not None:a+=f' data-hl="{hl}"'
    if bob is not None:a+=f' data-bob="{bob}"'
    return a
def box(x,y,w,h,txt,s,fill='#F4F6FA',stroke='#2060AF',fs=34,**k):
    return f'<div class="bx a"{at(s,**k)} style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{fill};border-color:{stroke};font-size:{fs}px"><div>{txt}</div></div>'
def chip(x,y,txt,s,fill='#FFF3B0',stroke='#E0B800',fs=30,**k):
    return f'<div class="chip a"{at(s,**k)} style="left:{x}px;top:{y}px;background:{fill};border-color:{stroke};font-size:{fs}px">{txt}</div>'
def tx(x,y,txt,s,fs=34,col='#0B1530',w=None,al='left',b=False,**k):
    ww=f'width:{w}px;white-space:normal;' if w else ''
    return f'<div class="t a"{at(s,**k)} style="left:{x}px;top:{y}px;font-size:{fs}px;color:{col};text-align:{al};{ww}{"font-family:FigB;" if b else ""}">{txt}</div>'
def svg(inner): return f'<svg class="s" width="1920" height="1080">{inner}</svg>'
def ln(x1,y1,x2,y2,s,col='#0B1530',w=4,dash=None,**k):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{" stroke-dasharray=%s"%chr(34)+dash+chr(34) if False else ""} {at(s,**k)}/>'
def pth(pd,s,col='#0B1530',w=4,fill='none',**k): return f'<path d="{pd}" stroke="{col}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"{at(s,**k)}/>'
def cir(cx,cy,r,s,fill='#2060AF',stroke='#0B1530',w=3,**k): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"{at(s,**k)}/>'
BL='#2060AF';YE='#FFE600';OR='#E8873A';GR='#2E9A5E';VI='#8A58C4';SK='#3E96C9'
import re as _re
def wrap(h):
    pat=_re.compile(r'<(?:line|circle|path)\b[^>]*/>'); sv=pat.findall(h); r=pat.sub('',h)
    return r+svg(''.join(sv))
def an(nome,k,title,caps,html,wav,out,hold=1.5):
    T=frasi_wav(wav,len(caps)) if wav and os.path.exists(wav) else None
    if T is None: T=stima(caps,0.6)
    dur=T[-1][1]+hold
    html=wrap(html); P=dict(k=k,title=title,cap=caps,html=html,T=T,foot=MATERIA)
    render(W+'/sc/an.html',P,dur,out,audio=[(wav,0,2.0)] if wav and os.path.exists(wav) else [])
    return dur
def chain(x,y,n,step,s,r=22,cols=None,d0=0.0,dd=0.12,bonds=True,w=5,e=None):
    o=''
    for i in range(n):
        c=(cols[i] if cols else BL)
        if bonds and i<n-1: o+=ln(x+i*step,y,x+(i+1)*step,y,s,'#0B1530',w,d=d0+i*dd,e=e)
    for i in range(n):
        c=(cols[i] if cols else BL); o+=cir(x+i*step,y,r,s,c,d=d0+i*dd,e=e)
    return o
def imgbox(n,s=0,e=1):
    bd=f'<div class="a"{at(s,e=e)} style="position:absolute;left:0;top:185px;width:1920px;height:640px;background:#fff;z-index:49"></div>'
    return bd+f'<img class="a"{at(s,e=e)} src="file:///tmp/w/voci/scambio/moda-chimica-III-IV-lez01/img/{n}.png" style="position:absolute;left:480px;top:215px;width:960px;height:536px;object-fit:contain;background:#fff;border-radius:24px;box-shadow:0 14px 40px rgba(11,21,48,.22);z-index:50">'
CAPS={}
# --- testi delle voci (per le didascalie)
V=json.load(open('/tmp/w/voci/scambio/moda-chimica-III-IV-lez01/testi_voci.json'))
def scene_AN1():
    h=''
    h+=''.join([ln(960,295,480,430,2,w=4),ln(960,295,1440,430,2,w=4),ln(480,500,260,590,3),ln(480,500,700,590,3),ln(260,660,160,730,4),ln(260,660,470,730,4),ln(1440,500,1215,590,6),ln(1440,500,1680,590,6)])
    h+=box(720,205,480,90,'<b>Fibre tessili</b>',0,'#FBD3B0','#E8873A',fs=40)
    h+=box(1230,200,640,110,'morfologia, resistenza, elasticità, flessibilità: adatte a filatura e tessitura',1,'#FFF3B0','#E0B800',fs=28)
    h+=box(240,430,480,70,'<b>Fibre naturali</b>',2,'#CFEFD9',GR,fs=36,hl=7)
    h+=box(1200,430,480,70,'<b>Tecnofibre</b>',2,'#CDE8F7',SK,fs=36,hl=7)
    h+=box(60,590,400,70,'origine biologica',3,fs=32)+box(520,590,380,70,'origine minerale',3,fs=32)
    h+=box(30,730,380,66,'<b>Animali</b>: vello e secrezioni',4,fs=28,fill='#F8FAFC')
    h+=box(430,730,400,66,'<b>Vegetali</b>: cellulosa',4,fs=30,fill='#F8FAFC')
    for i,wd in enumerate(['seme','libro o stelo','foglia','frutto']): pass
    h+=chip(430,805,'seme',5,fs=26)+chip(530,805,'libro o stelo',5,fs=26)+chip(700,805,'foglia',5,fs=26)+chip(810,805,'frutto',5,fs=26)
    h+=box(1000,590,430,170,'<b>Artificiali</b>: da polimeri già presenti in natura',6,'#F8FAFC',SK,fs=30)
    h+=box(1470,590,420,170,'<b>Sintetiche</b>: polimerizzazione di composti semplici',6,'#F8FAFC',SK,fs=30)
    h+=imgbox('IMG_NATURALI')
    return h
def scene_AN2():
    h='';c2='#E8873A'
    # p0 monomeri
    h+=chain(380,420,9,130,0,r=34,e=1,dd=0.18,bonds=False)
    h+=tx(380,520,'Monomeri: unità elementari ripetitive',0,fs=40,b=True,e=1)+pth('M345 340Q960 260 1575 340',0,'#2060AF',5,e=1)+tx(700,290,'Macromolecola',0,fs=40,col=BL,b=True,e=1)
    # p1 legami covalenti
    h+=chain(380,450,9,130,1,r=34,e=2,dd=0.08,w=10)+tx(520,560,'forti legami covalenti',1,fs=44,col='#C2410C',b=True,e=2)+pth('M640 545Q640 500 640 475',1,'#C2410C',5,e=2)
    # p2 funzionalità
    for i,(n,lab) in enumerate([(2,'bifunzionale'),(3,'trifunzionale'),(4,'funzionalità superiore')]):
        cx=380+i*580;cy=480;import math
        for k in range(n):
            a=(k*2*math.pi/n)+0.4;h+=ln(cx,cy,cx+110*math.cos(a),cy+110*math.sin(a),2,'#0B1530',8,e=3,d=0.3+k*0.2)
        h+=cir(cx,cy,40,2,YE,e=3)+tx(cx-170,640,lab,2,fs=38,w=340,al='center',b=True,e=3)
    # p3 omo / copolimero
    h+=chain(300,380,10,120,3,r=30,e=4,dd=0.1)+tx(300,440,'Omopolimero: un solo tipo di monomero',3,fs=38,b=True,e=4)
    h+=chain(300,620,10,120,3,r=30,cols=[BL,OR]*5,e=4,dd=0.1,d0=1.5)+tx(300,680,'Copolimero: due o più tipi di monomero',3,fs=38,b=True,e=4,d=1.5)
    # p4 distribuzioni
    random.seed(3)
    h+=chain(300,330,10,120,4,r=26,cols=[random.choice([BL,OR]) for _ in range(10)],e=5,dd=0.06)+tx(1560,310,'casuale',4,fs=36,b=True,e=5)
    h+=chain(300,500,10,120,4,r=26,cols=[BL]*5+[OR]*5,e=5,dd=0.06,d0=1.0)+tx(1560,480,'a blocchi',4,fs=36,b=True,e=5,d=1.0)
    h+=chain(300,680,10,120,4,r=26,cols=[BL]*10,e=5,dd=0.06,d0=2.0)
    for i in (2,5,8): h+=ln(300+i*120,680,300+i*120,770,4,'#0B1530',5,e=5,d=2.6)+cir(300+i*120,790,22,4,OR,e=5,d=2.6)+cir(300+i*120+0,790+0,22,4,OR,e=5,d=2.6)
    h+=tx(1560,660,'innestato su una catena principale',4,fs=30,w=330,b=True,e=5,d=2.0)
    # p5 grado di polimerizzazione
    for i,n in enumerate([4,8,14]):
        h+=chain(300,380+i*130,n,70,5,r=22,e=6,d0=i*0.8,dd=0.05,w=4)
    h+=tx(1100,330,'Grado di polimerizzazione = numero di unità',5,fs=36,w=720,b=True,e=6)+tx(1100,470,'più unità → massa molecolare maggiore → cambiano le proprietà fisiche e meccaniche',5,fs=32,w=720,e=6,d=1.5)
    # p6 forme
    h+=tx(160,260,'Lineare',6,fs=42,b=True,e=7)+chain(160,420,6,80,6,r=22,e=7,dd=0.1)
    h+=tx(760,260,'Ramificato',6,fs=42,b=True,e=7,d=1.0)+chain(740,420,6,80,6,r=22,e=7,d0=1.0,dd=0.1)
    for i in (1,3): h+=ln(740+i*80,420,740+i*80,520,6,'#0B1530',5,e=7,d=1.8)+cir(740+i*80,540,20,6,OR,e=7,d=1.8)
    h+=tx(1300,260,'Reticolato',6,fs=42,b=True,e=7,d=2.0)
    for r_ in range(3):
        h+=chain(1290,380+r_*90,5,80,6,r=18,e=7,d0=2.0,dd=0.05,w=4)
    for c_ in range(5): h+=ln(1290+c_*80,380,1290+c_*80,560,6,'#0B1530',4,e=7,d=2.6)
    h+=tx(1100,720,'Le fibre tessili sono lineari o poco ramificate',6,fs=34,w=700,e=7,d=3.0,b=True)
    # p7 riepilogo
    h+=box(300,330,1320,110,'monomeri uniti in catene',7,'#FFF3B0','#E0B800',fs=48)+box(300,500,1320,110,'tre forme: lineare, ramificata, reticolata',7,'#CDE8F7',SK,fs=48,d=1.0)
    return h
def scene_AN3():
    h=''
    # p0-2 catene parallele con legami trasversali
    for r_ in range(4): h+=chain(300,300+r_*110,10,120,0,r=0.1,e=3,bonds=True,w=7,d0=r_*0.3,dd=0.04)
    for r_ in range(3):
        for c_ in (1,3,5,7): h+=ln(300+c_*120,300+r_*110,300+c_*120,300+(r_+1)*110,0,SK,4,e=3,d=1.5)
    h+=tx(1100,820,'legami trasversali',0,fs=36,b=True,col=SK,e=3,d=1.5)
    h+=chip(300,740,'forze di Van der Waals',1,fs=28,e=3)+chip(640,740,'legami dipolo-dipolo',1,fs=28,e=3,d=0.4)+chip(960,740,'ponti a idrogeno',1,fs=28,e=3,d=0.8)
    h+=chip(300,800,'ponti salini',2,fill='#FBD3B0',stroke=OR,fs=28,e=3)+chip(520,800,'legami cistinici',2,fill='#FBD3B0',stroke=OR,fs=28,e=3,d=0.4)+tx(1000,800,'più forti, nelle fibre proteiche',2,fs=28,e=3)
    # p3 ordinate/disordinate
    for r_ in range(4): h+=pth(f'M200 {330+r_*70}H820',3,BL,8,e=6)
    random.seed(5)
    for r_ in range(4):
        d='M1100 %d'%(330+r_*70)
        for i in range(1,7): d+=f' Q{1100+i*55-20} {330+r_*70+random.randint(-60,60)} {1100+i*55} {330+r_*70+random.randint(-40,40)}'
        h+=pth(d,3,OR,8,e=6,d=0.3)
    h+=tx(230,640,'Zone cristalline: catene ordinate',3,fs=34,b=True,col=BL,w=640,e=6,d=0.6)+tx(1050,640,'Zone amorfe: catene disordinate',3,fs=34,b=True,col='#C2410C',w=640,e=6,d=0.9)
    h+=box(200,300-170,10,10,'',3)
    # p4 proprietà cristalline
    h+=box(300,300,1320,100,'<b>Zone cristalline</b>',4,'#CDE8F7',SK,fs=44,e=5)+chip(360,460,'tenacità',4,fs=42,e=5,d=0.4)+chip(660,460,'stabilità chimica',4,fs=42,e=5,d=0.8)+chip(1120,460,'rigidezza',4,fs=42,e=5,d=1.2)
    # p5 amorfe + coloranti
    h+=box(300,300,1320,100,'<b>Zone amorfe</b>',5,'#FBD3B0',OR,fs=44,e=6)+chip(360,460,'flessibilità',5,fs=42,e=6,d=0.4)+chip(660,460,'elasticità',5,fs=42,e=6,d=0.8)+chip(950,460,'tingibilità',5,fs=42,e=6,d=1.2)
    for i in range(6): h+=cir(420+i*210,640,16,5,['#E11D48','#2563EB','#F59E0B'][i%3],e=6,d=1.5+i*0.2)
    h+=tx(300,700,'qui entrano coloranti e reagenti',5,fs=40,b=True,e=6,d=1.6)
    # p6 estrusione stiramento
    h+=box(300,300,520,110,'estrusione',6,'#F4F6FA',BL,fs=44,e=7)+box(1100,300,520,110,'stiramento',6,'#F4F6FA',BL,fs=44,e=7,d=1.0)
    h+=ln(820,355,1100,355,6,'#0B1530',6,e=7,d=1.0)
    for r_ in range(3): h+=pth(f'M300 {520+r_*70}H1620',6,BL,8,e=7,d=1.8+r_*0.2)
    h+=tx(300,780,'le molecole si orientano; ma troppa cristallinità rende la fibra rigida e fragile',6,fs=34,w=1320,b=True,e=7,d=2.5)
    # p7 recap
    h+=box(300,330,1320,120,'ordine = resistenza',7,'#CDE8F7',SK,fs=56)+box(300,520,1320,120,'disordine = flessibilità',7,'#FBD3B0',OR,fs=56,d=1.2)
    return h
def scene_AN4():
    h=''
    h+=chip(260,215,'lavorabile',0,fs=40,e=7)+chip(560,215,'resistente ai processi',0,fs=40,d=0.6,e=7)+chip(1060,215,'funzionale per chi la indossa',0,fs=40,d=1.2,e=7)
    xs=[60,990];ys=[310,600]
    cards=[('Morfologico-organolettici',['lunghezza','finezza','lucentezza'],1,'#CDE8F7',SK),('Fisico-meccanici',['igroscopicità','stabilità termica','tenacità','allungamento','resilienza','elasticità'],3,'#CFEFD9',GR),('Chimici',['acidi','basi','solventi organici','agenti atmosferici'],4,'#E6D4F5',VI),('Fisiologici',['anallergicità','caldo o fresco','vestibilità'],5,'#FBD3B0',OR)]
    pos=[(60,300),(990,300),(60,560),(990,560)]
    for (nm,it,s,f,sc),(x,y) in zip(cards,pos):
        h+=box(x,y,870,70,f'<b>{nm}</b>',s,f,sc,fs=36,e=7)
        for j,w_ in enumerate(it): h+=chip(x+(j%3)*285+10,y+85+(j//3)*55,w_,s,fs=26,d=0.4+j*0.25,e=7)
    h+=chip(60+10+0,300+85+55,'la mano',2,fill='#FFE600',fs=26,e=7)
    for j,w_ in enumerate(['sofficità','morbidezza','voluminosità']): h+=chip(60+10+(j)*220+120,300+85+55,w_,2,fs=26,d=0.4+j*0.3,e=7)
    # bilancia
    h+=pth('M960 780V880M860 880H1060',6,'#0B1530',7,e=7)+pth('M700 800H1220',6,'#0B1530',7,e=7)+tx(300,790,'temperatura · umidità · invecchiamento',6,fs=34,b=True,e=7)
    h+=box(300,330,1320,110,'quattro categorie',7,'#FFF3B0','#E0B800',fs=52)+box(300,500,1320,110,'nessuna da sola decide il valore',7,'#CDE8F7',SK,fs=52,d=1.0)
    return h
def scene_AN5():
    h=''
    cols=['Lana','Seta','Fibre vegetali','Sintetiche']
    x0=420;cw=340;y0=215;rh=105
    for j,c in enumerate(cols): h+=box(x0+j*cw,y0,cw-16,70,f'<b>{c}</b>',1,'#F4F6FA',BL,fs=32)
    h+=box(60,y0,340,70,'<b>Reattivo</b>',0,'#F4F6FA',BL,fs=32)
    rows=[('Soda caustica',2,['si scioglie','si scioglie','inalterate','inalterate'],['#FBD3B0','#FBD3B0','#CFEFD9','#CFEFD9']),
          ('Acido solforico',3,['resiste (1–2 ore)','si scioglie','si scioglie','—'],['#CFEFD9','#FBD3B0','#FBD3B0','#F4F6FA']),
          ('Acido nitrico',4,['gialla, non si scioglie','si scioglie lentamente','nessuna variazione','—'],['#FFF3B0','#FBD3B0','#CFEFD9','#F4F6FA']),
          ('Schweitzer',5,['integra','si scioglie','si scioglie (non la juta)','—'],['#CFEFD9','#FBD3B0','#FBD3B0','#F4F6FA'])]
    for i,(nm,s,res,fl) in enumerate(rows):
        y=y0+90+i*rh
        h+=box(60,y,340,rh-16,f'<b>{nm}</b>',s,'#CDE8F7',SK,fs=32)
        for j,(r_,f_) in enumerate(zip(res,fl)): h+=box(x0+j*cw,y,cw-16,rh-16,r_,s,f_,'#0B1530',fs=28,d=0.5+j*0.3)
    # lignina
    h+=tx(60,745,'Lignina: iodosolforico →',6,fs=34,b=True)+cir(560,763,22,6,'#38BDF8',d=0.3)+tx(595,745,'azzurro (cellulosa pura)',6,fs=30)+cir(980,763,22,6,YE,d=1)+tx(1015,745,'giallo (lignificate)',6,fs=30)+tx(60,795,'Fluoroglucina →',6,fs=34,b=True)+cir(420,813,22,6,'#DC2626',d=1.6)+tx(455,795,'rosso',6,fs=30,d=1.6)
    h+=imgbox('IMG_SAGGI')
    return h
def scene_AN6():
    h=''
    h+=box(160,240,560,300,'<b>Anni sessanta</b><br>nuove fibre artificiali e sintetiche',0,'#CDE8F7',SK,fs=36,e=1)
    h+=box(1200,240,560,300,'<b>Consumatore</b><br>informazioni corrette e tutela dalle frodi commerciali',1,'#CFEFD9',GR,fs=36,e=2)
    h+=box(500,260,920,200,'<b>Legge 883</b><br>del 26 novembre 1973',2,'#FFF3B0','#E0B800',fs=52,e=3)
    # etichetta
    h+=box(560,220,800,560,'',3,'#fff','#0B1530',fs=30)
    h+=tx(600,240,'ETICHETTA DI COMPOSIZIONE',3,fs=34,b=True,col=BL)
    h+=box(600,320,720,70,'dati del responsabile della commercializzazione',3,'#CDE8F7',SK,fs=26,d=1.0)
    for i,(nm,wd) in enumerate([('prima fibra',560),('seconda fibra',380),('terza fibra',200)]):
        h+=tx(600,420+i*75,nm,4,fs=30,w=200)+box(800,418+i*75,wd,46,'%',4,'#FFE600','#0B1530',fs=26,d=0.4+i*0.4)
    h+=tx(600,660,'ordine decrescente di peso, con la percentuale',4,fs=28,b=True,w=700,d=1.5)
    h+=tx(620,720,'diciture ufficiali',4,fs=28,w=500,d=1.8)
    # vietati
    h+=chip(1400,240,'Lycra ✕',5,fill='#FECACA',stroke='#DC2626',fs=40)+chip(1400,330,'Terital ✕',5,fill='#FECACA',stroke='#DC2626',fs=40,d=0.5)+chip(1400,420,'rayon ✕',5,fill='#FECACA',stroke='#DC2626',fs=40,d=1.0)
    h+=tx(1380,520,'marchi registrati e sinonimi devianti sono vietati',5,fs=30,w=500,b=True,d=1.4)
    # parti
    h+=box(1400,620,480,110,'parti oltre il 30% del peso: etichetta separata',6,'#E6D4F5',VI,fs=28)+box(1400,750,480,90,'fodere: sempre',6,'#E6D4F5',VI,fs=32,d=0.8)
    h+=box(100,620,420,110,'ordine decrescente',7,'#FFF3B0','#E0B800',fs=34)+box(100,750,420,90,'percentuali',7,'#CDE8F7',SK,fs=34,d=0.5)+box(100,860,420,0,'',7)
    h+=imgbox('IMG_ETICHETTA')
    return h
def scene_AN7():
    h=''
    h+=box(560,230,800,110,'<b>Marchi di garanzia</b> facoltativi',0,'#FFF3B0','#E0B800',fs=48,e=1)
    h+=box(460,240,1000,110,'Segretariato Internazionale della Lana',1,'#CDE8F7',SK,fs=48,e=2)
    h+=cir(960,560,140,2,'none',BL,10,e=3)+tx(800,520,'Pura Lana',2,fs=50,b=True,w=320,al='center',e=3)+tx(800,580,'Vergine',2,fs=50,b=True,w=320,al='center',e=3)+tx(560,740,'lana di tosa mai lavorata prima',2,fs=40,w=800,al='center',e=3)
    h+=cir(960,540,140,3,'none',BL,10,e=4)+tx(800,500,'Misto Lana',3,fs=48,b=True,w=320,al='center',e=4)+tx(800,560,'Vergine',3,fs=48,b=True,w=320,al='center',e=4)+tx(460,730,'almeno il 25% di lana vergine, mischiata a un solo altro tipo di fibra',3,fs=36,w=1000,al='center',e=4)
    for i,nm in enumerate(['seta','cotone','lino']): h+=cir(500+i*460,520,120,4,'none',BL,8,e=5)+tx(380+i*460,500,nm,4,fs=48,b=True,w=240,al='center',e=5)
    h+=tx(300,760,'esistono marchi simili anche per seta, cotone e lino',4,fs=40,w=1320,al='center',e=5)
    h+=box(300,300,1320,110,'tolleranze sulle percentuali: dal 2% al 5%',5,'#CFEFD9',GR,fs=52,e=6)+tx(300,470,'più rigide per le fibre naturali di alto pregio',5,fs=40,w=1320,al='center',e=6,d=0.8)
    h+=tx(300,240,'Etichetta di manutenzione (UNITEX): non obbligatoria',6,fs=40,w=1320,al='center',b=True,e=7)
    for i,nm in enumerate(['lavaggio','candeggio','asciugatura','stiratura']):
        h+=box(240+i*340,380,300,300,f'<b>{nm}</b>',6,'#F4F6FA',BL,fs=34,d=0.5+i*0.5,e=7)
    h+=box(300,330,1320,110,'marchi facoltativi: qualità garantita',7,'#FFF3B0','#E0B800',fs=48)+box(300,500,1320,110,'manutenzione: conserva il capo',7,'#CDE8F7',SK,fs=48,d=1.0)
    return h
SC={'AN1':('CLASSIFICAZIONE DELLE FIBRE','Dalle fibre naturali alle tecnofibre',scene_AN1),'AN2':('STRUTTURA CHIMICA DELLE FIBRE','Monomeri, catene e forme',scene_AN2),'AN3':('STRUTTURA CHIMICA DELLE FIBRE','Ordine e disordine nelle catene',scene_AN3),'AN4':('PROPRIETÀ DELLE FIBRE','Le quattro categorie',scene_AN4),'AN5':('SAGGI CHIMICI','Come reagiscono le fibre',scene_AN5),'AN6':('ETICHETTATURA DEI PRODOTTI TESSILI','Che cosa c’è in un’etichetta',scene_AN6),'AN7':('ETICHETTATURA DEI PRODOTTI TESSILI','Marchi, tolleranze e manutenzione',scene_AN7)}
def fai_an(nid,still=None):
    k,ti,f=SC[nid]; caps=V[nid]; wav=f'/tmp/w/voci/scambio/moda-chimica-III-IV-lez01/vox/{nid}.wav'
    if still is not None:
        T=frasi_wav(wav,len(caps)) or stima(caps,.6)
        P=dict(k='APPROFONDIMENTO · '+k,title=ti,cap=caps,html=wrap(f()),T=T,foot=MATERIA); render(W+'/sc/an.html',P,0,f'{W}/v/{nid}_{int(still)}.png',still=T[int(still)][1]-0.3); return
    return an(nid,'APPROFONDIMENTO · '+k,ti,caps,f(),wav,f'{W}/v/{nid}.mp4')
if __name__=='__main__':
    nid=sys.argv[1]
    for s in sys.argv[2:]: fai_an(nid,int(s))
