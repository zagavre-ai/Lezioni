# -*- coding: utf-8 -*-
import os,sys,json,random,re
from playwright.sync_api import sync_playwright
import openpyxl
from contenuti import VOCI,QUIZ
import vox,scena
from piano import base
from pagine import MAT
OUT='/work/out/p'; os.makedirs(OUT,exist_ok=True); os.makedirs('/work/out/dispensa',exist_ok=True)
SU='/home/user/Lezioni/kit/suoni/'
def vp(n): return f'{vox.VD}/{n}.wav'
def foot(pg): return f'{MAT} · Pagina {pg}'
TITOLI={1:'Il costume spagnolo',2:'Il costume olandese',3:'Il costume inglese',4:'Il costume francese',5:'La reinterpretazione contemporanea'}
IMGA={1:'IMG_SPAGNA_F',2:'IMG_OLANDA_M',3:'IMG_INGHILTERRA_CAV',4:'IMG_FRANCIA_M',5:'IMG_REINTERPRETAZIONE'}
FALLB={'IMG_COPERTINA':'s20_1','IMG_SPAGNA_F':'s06_1','IMG_OLANDA_M':'s09_1','IMG_INGHILTERRA_CAV':'s12_2','IMG_FRANCIA_M':'s17_2','IMG_REINTERPRETAZIONE':'s22_1'}
def img(n):
    p=f'/work/img/{n}.png'
    if os.path.exists(p): return p
    return f'/work/build/img_up/{FALLB[n]}.jpg'
def lav(nome): return not os.path.exists(f'{OUT}/{nome}.mp4') or os.environ.get('RIFAI')
# ---------------- contenuti schermo
PILL={1:["La Spagna è in declino politico, ma domina la cultura con uno stile <b>sfarzoso e solenne</b>.","La <b>struttura rigida</b> ereditata dal 1500 enfatizza spalle e fianchi.","Uomo: <b>farsetto</b>, <b>calzoni a palloncino</b>, <b>gorgiera</b>; poi <b>golilla</b> e colletto alla <b>moschettiera</b>.","Donna: gorgiera sull’<b>el rabado</b> e <b>verdugale</b>, conico o piatto (<b>tambour</b>).","<b>Balenciaga</b> ripropone questi volumi: nel 1952 e nel 1939."],
2:["Grande espansione commerciale: nel <b>1602</b> nasce la <b>Compagnia delle Indie Orientali</b>.","La <b>borghesia mercantile</b> guida la società, senza corte reale.","Costume <b>comodo e morbido</b>: ricchezza nei tessuti e nei pizzi.","Uomini: <b>rhingrave</b>, <b>canons</b> di pizzo, colletti piatti di lino.","Donne: <b>silhouette a botte</b> e <b>vlieger</b>, la sopraveste scura aperta davanti."],
3:["Nel <b>1649</b> Carlo I Stuart è decapitato: inizia il <b>Commonwealth</b> di Oliver Cromwell.","Nel <b>1660</b>, con Carlo II Stuart, torna lo sfarzo ispirato alla moda francese.","I <b>cavalieri</b>: farsetti attillati, colletti flosci, stivali con risvolti, cappelli con piume.","I <b>puritani</b>: vesti senza decorazioni, colletti di lino bianco, cappelli a calotta alta.","Con l’influenza francese: cravatta, <b>tricorno</b>, <b>manteau</b>, stile <b>deshabillé</b>."],
4:["<b>Enrico IV</b>: costume semplice, con le <b>leggi suntuarie</b> contro gli eccessi.","<b>Luigi XIII</b>: si afferma la moda dei <b>moschettieri</b>.","<b>Luigi XIV</b>: nel <b>1661</b> la corte si stabilisce a <b>Versailles</b>, con rigida etichetta.","Completo maschile moderno: <b>giustacuore</b>, <b>gilet</b> senza maniche, <b>culottes</b>; parrucca monumentale.","Donne: <b>robe-manteau</b>, <b>criade</b>, <b>engageantes</b>, pettinatura <b>à la Fontanges</b>.","Confronto: spagnolo conico o piatto, olandese a botte, inglese fluido, francese con acconciature verticali."],
5:["Il costume del Seicento è una grande <b>fonte di ispirazione</b> per la moda contemporanea.","Si <b>scompongono</b> e si <b>rimontano</b> gli elementi storici chiave.","1° bozzetto: abito corto con linea a palloncino, scollo a barca e balze sovrapposte.","2° bozzetto: fianchi svasati e arricciature della rhingrave, con pelliccia sintetica.","3° bozzetto: corpetto stringato e gonna fluida, con tessuti trasparenti e coprispalle geometrici."]}
PILLM={1:['Primo','Secondo','Terzo','Quarto','Quinto'],2:['Primo','Secondo','Terzo','Quarto','Quinto'],3:['Primo','Secondo','Terzo','Quarto','Quinto'],4:['Primo','Secondo','Terzo','Quarto','Quinto','Sesto'],5:['Primo','Secondo','Terzo','Quarto','Quinto']}
APP={1:[("Il verdugale era una gabbia","<b>Verdugale</b>: la gabbia interna sotto la gonna, conica o piatta (<b>tambour</b>, cioè tamburo)",330),("In Spagna resiste","In Spagna resiste fino al <b>1630</b>, anche se in Europa era già fuori moda",490),("In alto, la gorgiera","<b>El rabado</b>: il telaio metallico che racchiude e solleva il collo",650),("Lo sapevi","I capelli si gonfiano ai lati, in una forma squadrata e voluminosa, con piume, nastri e fiocchi preziosi.",800)],
2:[("la ricca borghesia","Senza corte reale, guida la società la <b>ricca borghesia mercantile</b>",330),("Gli uomini indossano i rhingrave","<b>Rhingrave</b>: calzoni larghissimi, simili a gonne arricciate; sotto il ginocchio i <b>canons</b> di pizzo inamidato",470),("Le donne scelgono","<b>Silhouette a botte</b>, senza verdugale, con la <b>vlieger</b>: sopraveste scura aperta davanti, a campana",660),("Lo sapevi","I colletti piatti di lino hanno bordi ricamati che ricadono sulle spalle con estrema eleganza.",830)],
3:[("Nel milleseicentoquarantanove","<b>1649</b>: Carlo I Stuart è decapitato, inizia il <b>Commonwealth</b> di Oliver Cromwell",330),("I cavalieri, sostenitori","<b>Cavalieri</b>: farsetto attillato, maniche vaporose con tagli, grandi colletti flosci, stivali con risvolti a imbuto",480),("I puritani scelgono","<b>Puritani</b>: vesti senza decorazioni, colletti lineari di lino bianco, cappelli a calotta alta",670),("Lo sapevi","Il tricorno, il cappello nero a tre punte, veniva spesso tenuto sotto il braccio.",810)],
4:[("Dal milleseicentoquarantatré","<b>Luigi XIV</b> guida la cultura europea; nel <b>1661</b> la corte si stabilisce a <b>Versailles</b>",330),("Nasce il completo","Il completo maschile moderno: <b>giustacuore</b> (<i>justaucorps</i>), <b>gilet</b> senza maniche, <b>culottes</b>",480),("La vera novità","<b>Parrucca monumentale</b>: nasconde la calvizie precoce del re ed è simbolo di prestigio sociale",650),("Le donne indossano","<b>Robe-manteau</b> con strascico sostenuto dalla <b>criade</b>; pettinatura <b>à la Fontanges</b>",810),("Lo sapevi","Le scarpe hanno tacchi alti di colore rosso e vistose fibbie metalliche.",950)],
5:[("Scomponendo e rimontando","Si <b>scompongono</b> e si <b>rimontano</b> gli elementi storici chiave",330),("Il primo bozzetto","<b>1° bozzetto</b>: abito corto, linea a palloncino, scollo a barca, balze sovrapposte",460),("Il secondo riprende","<b>2° bozzetto</b>: svasatura dei fianchi e arricciature della rhingrave, con pelliccia sintetica",610),("Il terzo rielabora","<b>3° bozzetto</b>: corpetto stringato e gonna fluida, con tessuti trasparenti e coprispalle geometrici",760),("Lo sapevi","La creazione di Balenciaga per Madame Bemberg risale al 1939.",920)]}
MAPS={
1:dict(q="Quali caratteristiche definivano la moda della corte spagnola nel Seicento?",root="Il costume spagnolo nel ’600",
 top=[dict(head="Abbigliamento femminile",c='lilac',items=["Corsetto rigido","Colletto su telaio metallico (el rabado)","Verdugale","Silhouette geometrica e rigida"])],
 kids=[dict(head="Contesto",c='sky',items=["Guerra dei Trent’anni","Trasferimento della corte francese a Versailles","Declino politico della Spagna","Forte influenza culturale europea","Estetica severa e solenne"]),
  dict(head="Abbigliamento maschile (prima metà)",c='mint',items=["Farsetto aderente","Cintura in vita","Cappa corta sulle spalle","Calzoni a palloncino ricamati","Grande gorgiera plissettata"]),
  dict(head="Abbigliamento maschile (seconda metà)",c='straw',items=["Casacca con falde lunghe","Calzoni morbidi","Calze sottili","Scarpe basse con rosette","Golilla","Colletto alla moschettiera","Capelli lunghi"])],
 mk=[('root',"Il costume spagnolo nel Seicento"),('k0h',"Contesto"),('k0l',"Guerra dei Trent'anni"),('k1h',"Abbigliamento maschile, prima metà"),('k1l',"farsetto aderente"),('k2h',"Abbigliamento maschile, seconda metà"),('k2l',"casacca con falde"),('t0h',"Abbigliamento femminile"),('t0l',"corsetto rigido")]),
2:dict(q="In che modo la borghesia olandese contrappose il proprio stile alla rigidità spagnola?",root="Il costume olandese nel ’600",top=[],
 kids=[dict(head="Contesto",c='sky',items=["Grande sviluppo commerciale","Borghesia mercantile dominante","Rifiuto della rigidità spagnola","Ricerca di eleganza pratica e sobria"]),
  dict(head="Abbigliamento maschile",c='mint',items=["Farsetto corto aperto","Maniche tagliate","Rhingrave","Canons di pizzo","Colletti piatti ricamati","Stivali da cavaliere"]),
  dict(head="Abbigliamento femminile",c='straw',items=["Silhouette a botte","Assenza del verdugale","Corpetto scollato","Maniche a palloncino","Gonna ampliata da imbottiture","Vlieger aperta davanti"])],
 mk=[('root',"Il costume olandese nel Seicento"),('k0h',"Contesto"),('k0l',"Grande sviluppo commerciale"),('k1h',"Abbigliamento maschile"),('k1l',"farsetto corto aperto"),('k2h',"Abbigliamento femminile"),('k2l',"silhouette a botte")]),
3:dict(q="Quali differenze dividevano i cavalieri e i puritani sotto Carlo I Stuart?",root="Il costume inglese nel ’600",
 top=[dict(head="Seconda metà del secolo",c='lilac',items=[dict(sub="Uomo",items=["Lunga veste abbottonata","Cravatta di mussola","Tricorno","Parrucche"]),dict(sub="Donna",items=["Gonne fluide","Corpetti con scollatura ovale","Manteau","Stile deshabillé"])])],
 kids=[dict(head="Contesto",c='sky',items=["Regime puritano di Oliver Cromwell","Restaurazione di Carlo II Stuart","Passaggio dalla sobrietà al lusso francese"]),
  dict(head="Stile cavalier (prima metà)",c='mint',items=["Farsetto aderente","Maniche vaporose","Colletti flosci","Brache al ginocchio","Stivali con risvolti"]),
  dict(head="Stile puritano",c='straw',items=["Abiti scuri e semplici","Assenza di decorazioni","Colletti bianchi lineari","Cappelli alti","Cuffie e scialli per le donne"])],
 mk=[('root',"Il costume inglese nel Seicento"),('k0h',"Contesto"),('k0l',"regime puritano"),('k1h',"Stile cavalier"),('k1l',"farsetto aderente"),('k2h',"Stile puritano"),('k2l',"abiti scuri"),('t0h',"Seconda metà del secolo"),('t0l',"Uomo")]),
4:dict(q="Quali novità caratterizzarono la moda francese sotto Luigi XIV?",root="Il costume francese nel ’600",
 top=[dict(head="Accessori maschili",c='mint',items=["Cravatta di pizzo","Calze di seta","Scarpe con tacchi rossi","Tricorno","Parrucca en crinière"]),dict(head="Abbigliamento femminile",c='lilac',items=["Robe-manteau","Criade","Engageantes","Acconciatura à la Fontanges"])],
 kids=[dict(head="Contesto",c='sky',items=["Dalla sobrietà di Enrico IV","Allo splendore di Luigi XIV","Versailles come centro della moda europea","Rigida etichetta di corte"]),
  dict(head="Stile moschettiere (prima metà)",c='mint',items=["Farsetto a falde lunghe","Brache ampie","Cappa sulle spalle","Colletto di pizzo","Stivali con speroni"]),
  dict(head="Completo moderno di Luigi XIV",c='straw',items=["Justaucorps (giustacuore)","Gilet senza maniche","Culottes aderenti","Brandebourgs decorativi"])],
 mk=[('root',"Il costume francese nel Seicento"),('k0h',"Contesto"),('k0l',"dalla sobrietà"),('k1h',"Stile moschettiere"),('k1l',"farsetto a falde"),('k2h',"Completo moderno"),('k2l',"justaucorps"),('t0h',"Accessori maschili"),('t0l',"cravatta di pizzo"),('t1h',"Abbigliamento femminile"),('t1l',"robe-manteau")]),
5:dict(q="Come si reinterpreta oggi il costume del Seicento?",root="Reinterpretazione contemporanea",top=[],
 kids=[dict(head="Filosofia progettuale",c='sky',items=["Scomposizione degli elementi del Seicento","Riutilizzo delle strutture storiche","Adattamento alla moda contemporanea"]),
  dict(head="Ispirazioni storiche",c='mint',items=[dict(sub="Balenciaga",items=["Reinterpretazione del costume spagnolo","Collezioni 1939 e 1952","Volumi in organza"])]),
  dict(head="Possibili progetti contemporanei",c='straw',items=["Abiti a palloncino","Balze sovrapposte","Effetto rhingrave","Corpetti stringati","Gonne fluide","Coprispalle geometrici","Tessuti trasparenti"])],
 mk=[('root',"Reinterpretazione contemporanea"),('k0h',"Filosofia progettuale"),('k0l',"scomposizione"),('k1h',"Ispirazioni storiche"),('k1l',"Balenciaga"),('k2h',"Possibili progetti"),('k2l',"abiti a palloncino")])}
GL=[("Verdugale","la gabbia interna che sostiene e allarga la gonna, conica oppure piatta"),("Tambour","il verdugale piatto davanti e sporgente sui fianchi"),("El rabado","il telaio metallico su cui si monta la gorgiera"),("Golilla","il colletto montante dalle dimensioni ridotte"),("Moschettiera","l’ampio colletto piatto in pizzo"),("Rhingrave","i calzoni ampi, simili a gonne arricciate, sopra calzoncini aderenti"),("Canons","gli ornamenti di pizzo inamidato sotto il ginocchio"),("Vlieger","la sopraveste scura, aperta davanti, a forma di campana"),("Tricorno","il cappello nero a tre punte, tenuto sotto il braccio"),("Giustacuore (justaucorps)","l’indumento aderente al busto, lungo fino al ginocchio"),("Brandebourgs","le passamanerie decorative dell’abbottonatura"),("Robe-manteau","la veste sfarzosa, con corpetto aderente e sopraveste aperta davanti"),("Criade","l’imbottitura rigida che sostiene lo strascico"),("Engageantes","le balze di pizzo sovrapposte sulle maniche"),("À la Fontanges","la pettinatura in altezza, con filo metallico, nastri e pizzi"),("Deshabillé","lo stile disinvolto, apparentemente trascurato")]
GLM=["Verdugale:","Tambour:","El rabado:","Golilla:","Moschettiera:","Rhingrave:","Canons:","Vlieger:","Tricorno:","Giustacuore, in francese","Brandebourgs:","Robe-manteau:","Criade:","Engageantes:","À la Fontanges:","Deshabillé:"]
COMP=["Quali caratteristiche strutturali ed estetiche definivano la moda della corte spagnola nella prima e nella seconda metà del Seicento, e in che modo elementi come il verdugale a tambour e la golilla alteravano le proporzioni del corpo?","In che modo la ricca borghesia mercantile olandese contrappose il proprio stile sobrio ma lussuoso alla rigidità del costume spagnolo, introducendo capi come i rhingrave e colletti piatti di pizzo?","Quali differenze sociali e stilistiche dividevano l'abbigliamento dei sostenitori del re (i “cavalieri”) e quello dei “puritani” durante la prima fase dell'Inghilterra seicentesca sotto Carlo I Stuart?","Quali novità formali e strutturali caratterizzarono l'affermazione della moda francese e della corte di Versailles sotto Luigi XIV, con particolare riferimento all'introduzione del giustacuore (justaucorps), delle culottes e della monumentale parrucca maschile?","In cosa consisteva l'acconciatura femminile detta à la Fontanges diffusasi nella seconda metà del Seicento in Francia, e quali elementi caratterizzavano la robe-manteau con l'imbottitura criade?"]
def verifica_items():
    ws=openpyxl.load_workbook('/work/lez17/Lezione 17/Lezione 17 - Il _600 europeo.xlsx').active
    its=[]
    for i,r in enumerate(list(ws.iter_rows(min_row=2,values_only=True))):
        if not r[0]: continue
        corr=r[1]; w=[x for x in r[2:8] if x]; opts=w[:]; pos=(i*2+1)%(len(w)+1); opts.insert(pos,corr)
        its.append(dict(p=r[0],opts=opts,c=pos,ref=corr,top=None))
    return its
def run(only=None):
    vox.prepara_segnaposto()
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
        def want(n): return (only is None or n in only) and lav(n)
        # copertina
        if want('cover'):
            D=vox.dur('BENV'); st=1.0
            mk=["il costume spagnolo","il costume olandese","il costume inglese","il costume francese","la reinterpretazione"]
            at=[st+t for t in vox.tempi('BENV',mk)]
            spec=dict(kind='cover',bg='white',mat=MAT,title='Il ’600 europeo',args=['Il costume spagnolo','Il costume olandese','Il costume inglese','Il costume francese','La reinterpretazione contemporanea'],at=at,img=img('IMG_COPERTINA'))
            ev=[0.1,0.3,0.4,0.8]+at; dur=st+D+2.5
            scena.fai(pg,'blu.html',spec,ev,dur,f'{OUT}/cover.mp4',blue=False,voci=[(vp('BENV'),st)],bed=False,lastpng='/work/out/dispensa/cover.png')
        for i in range(1,6):
            k=str(i)
            if want('T'+k):
                spec=dict(kind='titolo',label='Argomento',title=TITOLI[i],sub='Il ’600 europeo',foot=foot(base('T'+k)))
                scena.fai(pg,'blu.html',spec,[0.2,0.5,1.0,1.4],4.6,f'{OUT}/T{k}.mp4',jingle=(SU+'titolo.wav',0.3),fadecol='0B1530',lastpng=f'/work/out/dispensa/T{k}.png')
            if want('AP'+k):
                n=f'A{k}_APPROF'; D=vox.dur(n); st=1.0
                mk=[m for m,h,y in APP[i]]; tt=vox.tempi(n,mk)
                items=[dict(html=h,y=y,t=st+t,lo=(m=='Lo sapevi')) for (m,h,y),t in zip(APP[i],tt)]
                spec=dict(k=TITOLI[i].upper(),foot=foot(base('AP'+k)),img=img(IMGA[i]),h='Approfondimento',items=items,dur=st+D+2.5)
                scena.fai(pg,'approf.html',spec,[0.2,0.5]+[x['t'] for x in items],st+D+2.5,f'{OUT}/AP{k}.mp4',blue=False,voci=[(vp(n),st)],bed=False,lastpng=f'/work/out/dispensa/AP{k}.png')
            if want('M'+k):
                M=MAPS[i]; n=f'M{k}_MAPPA'; D=vox.dur(n); st=1.0
                tt=vox.tempi(n,[m for _,m in M['mk']]); steps=[dict(id=a,t=st+t) for (a,_),t in zip(M['mk'],tt)]
                spec=dict(q=M['q'],root=M['root'],top=M['top'],kids=M['kids'],steps=steps,endAct=st+D,foot=foot(base('M'+k)),bus=34)
                scena.fai(pg,'mappa.html',spec,[s['t'] for s in steps]+[st+D],st+D+4.4,f'{OUT}/M{k}.mp4',blue=False,voci=[(vp(n),st)],bed=False,lastpng=f'/work/out/dispensa/M{k}.png')
            if want('P'+k):
                n=f'P{k}_RIPASSO'; D=vox.dur(n); st=2.6; tt=vox.tempi(n,[m+':' for m in PILLM[i]])
                lines=[dict(html=h,t=st+t) for h,t in zip(PILL[i],tt)]
                spec=dict(kind='pill',title=TITOLI[i],lines=lines,foot=foot(base('P'+k)))
                scena.fai(pg,'blu.html',spec,[0.1,0.3]+[l['t'] for l in lines],st+D+3,f'{OUT}/P{k}.mp4',jingle=(SU+'repaso.wav',0.2),fadecol='0B1530',voci=[(vp(n),st)],lastpng=f'/work/out/dispensa/P{k}.png')
            if want('Q'+k):
                t,its=QUIZ['Q'+k]; items=[]
                for j,(q,a,w,ref) in enumerate(its):
                    pos=(j*2+k.__hash__()%1+j)%4; pos=(j+i)%4; opts=w[:]; opts.insert(pos,a)
                    items.append(dict(p=q,opts=opts,c=pos,ref=ref,t0=j*15.0,tr=9.0))
                spec=dict(kind='quiz',label='Quiz',items=items,foot=foot(base('Q'+k)))
                ev=[]; 
                for it in items: ev+=[it['t0'],it['t0']+0.8,it['t0']+0.95,it['t0']+1.1,it['t0']+1.25,it['t0']+it['tr']]
                scena.fai(pg,'blu.html',spec,ev,75.0,f'{OUT}/Q{k}.mp4',jingle=(SU+'quiz.wav',0.5),fadecol='0B1530',lastpng=f'/work/out/dispensa/Q{k}.png',pages=[it['t0']+it['tr']+1.5 for it in items])
        if want('GLOSS'):
            D=vox.dur('GLOSS'); st=1.0; tt=vox.tempi('GLOSS',GLM)
            slides=[]
            for g in range(4):
                terms=[dict(term=GL[g*4+j][0],def_=None,t=st+tt[g*4+j]) for j in range(4)]
                for j in range(4): terms[j]['def']=GL[g*4+j][1]
                slides.append(dict(t0=terms[0]['t']-0.3 if g else 0,terms=terms))
            spec=dict(kind='gloss',slides=slides,foot=foot(base('GLOSS')))
            ev=[0.2]+[s['t0'] for s in slides]+[x['t'] for s in slides for x in s['terms']]
            scena.fai(pg,'blu.html',spec,ev,st+D+2.5,f'{OUT}/GLOSS.mp4',voci=[(vp('GLOSS'),st)],fadecol='0B1530',jingle=(SU+'repaso.wav',0.2),lastpng='/work/out/dispensa/GLOSS.png',pages=[(slides[g+1]['t0']-0.1 if g<3 else st+D+2.0) for g in range(4)])
        if want('RIPFIN'):
            D=vox.dur('RIPASSO_FIN'); st=1.4; tt=vox.tempi('RIPASSO_FIN',["La Spagna:","L'Olanda:","L'Inghilterra:","La Francia:","Infine"])
            spec=dict(kind='ripfin',maps=[dict(img=f'/work/out/dispensa/M{i}.png',t=st+tt[i-1],title=TITOLI[i]) for i in range(1,6)],foot=foot(base('RIPFIN')))
            scena.fai(pg,'blu.html',spec,[0.1,0.3]+[m['t'] for m in spec['maps']],st+D+3,f'{OUT}/RIPFIN.mp4',voci=[(vp('RIPASSO_FIN'),st)],fadecol='0B1530',jingle=(SU+'repaso.wav',0.2),lastpng='/work/out/dispensa/RIPFIN.png')
        if want('VERIFICA'):
            its=verifica_items(); D=vox.dur('VERIFICA'); st=1.0; q0=st+D+1.5
            items=[]
            for j,it in enumerate(its): items.append(dict(p=it['p'],opts=it['opts'],c=it['c'],ref=it['ref'],t0=q0+j*26.0,tr=19.0,top=330))
            spec=dict(kind='quiz',label='Verifica finale',items=items,foot=foot(base('VERIFICA')),fs=30)
            ev=[0.1]
            for it in items: ev+=[it['t0'],it['t0']+0.8,it['t0']+0.95,it['t0']+1.1,it['t0']+1.25,it['t0']+1.4,it['t0']+1.55,it['t0']+it['tr']]
            scena.fai(pg,'blu.html',spec,ev,q0+7*26.0,f'{OUT}/VERIFICA.mp4',voci=[(vp('VERIFICA'),st)],jingle=(SU+'quiz.wav',0.5),fadecol='0B1530',lastpng='/work/out/dispensa/VERIFICA.png',pages=[it['t0']+it['tr']+1.5 for it in items])
        if want('COMPITI'):
            D=vox.dur('COMPITI'); st=3.7; mk=["Prima domanda","Seconda domanda","Terza domanda","Quarta domanda","Quinta domanda","Svolgi i compiti"]; tt=vox.tempi('COMPITI',mk)
            tasks=[dict(html='<b>'+str(j+1)+'.</b> '+COMP[j],t=st+tt[j]) for j in range(5)]+[dict(html='<b>Svolgi i compiti qui sotto e premi Consegna:</b> arrivano al docente nel tuo quaderno dei compiti.',t=st+tt[5])]
            spec=dict(kind='compiti',tasks=tasks,tdur=3.5,foot=foot(base('COMPITI')))
            scena.fai(pg,'blu.html',spec,[0.1,3.1,3.5]+[x['t'] for x in tasks],st+D+3,f'{OUT}/COMPITI.mp4',voci=[(vp('COMPITI'),st)],jingle=(SU+'titolo.wav',0.2),fadecol='0B1530',lastpng='/work/out/dispensa/COMPITI.png')
        br.close()
if __name__=='__main__': run(sys.argv[1:] or None)
