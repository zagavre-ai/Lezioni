import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
import scn
from scn import *
import prof
from cards import SLIDES
# ---- argomenti già in scn.TOPICS
# ---- approfondimenti: (titolo, tessere, cues, chips)
AP={
'AP_T1':("Dalla comunità alla società",[dict(big='Ottocento',h='Nasce la sociologia',t="Scienza autonoma, in un periodo di forti trasformazioni economico-sociali."),dict(big='1887',h='Bordeaux',t="Nasce la prima cattedra universitaria, con Émile Durkheim."),dict(big='1892',h='Chicago',t="Nasce il primo dipartimento statunitense."),dict(h='Dalla comunità alla società',t="Relazioni intime e condivise, poi rapporti utilitaristici regolati da contratti.")],
  ["Dalla comunità alla società","Nel milleottocentoottantasette","Nel milleottocentonovantadue","Il passaggio storico cruciale"],None),
'AP_T2A':("Comte e Marx a confronto",[dict(h='Comte · tre stadi',t="Teologico, metafisico, positivo: la conoscenza cerca le leggi scientifiche."),dict(h='Comte · fisica sociale',t="La sociologia: statica sociale e dinamica sociale."),dict(h='Marx · struttura',t="Forze produttive e rapporti di produzione determinano idee, cultura e leggi."),dict(h='Marx · lotta di classe',t="Borghesia, proprietaria dei mezzi di produzione, contro proletariato salariato.")],
  ["Comte e Marx a confronto","Nello stadio positivo","Per Karl Marx","La storia è una lotta"],None),
'AP_T2B':("Durkheim e il fatto sociale",[dict(h='Fatto sociale',t="Modi di agire, pensare e sentire esterni all'individuo, con potere di coercizione."),dict(h='Tre tipi di suicidio',t="Egoistico, altruistico e anomico: mancanza di regole chiare."),dict(h='Solidarietà meccanica',t="Società tradizionali: individui simili, scarsa divisione del lavoro."),dict(h='Solidarietà organica',t="Società moderne: forte divisione del lavoro, come gli organi di un corpo.")],
  ["Durkheim e il fatto sociale","Nei suoi studi sul suicidio","La solidarietà meccanica","La solidarietà organica"],None),
'AP_T3':("I quattro tipi di agire sociale",[dict(h='Agire sociale',t="Comportamento umano intenzionale e dotato di senso."),dict(h='Razionale rispetto allo scopo',t="Diretto a un fine, calcolando i mezzi."),dict(h='Razionale rispetto al valore',t="Guidato da un principio etico o religioso."),dict(h='Affettivo',t="Dettato da sentimenti ed emozioni."),dict(h='Tradizionale',t="Basato su abitudini consolidate.")],
  ["I quattro tipi","Il primo tipo","Il secondo è","Il terzo è","Il quarto è"],None),
'AP_T4':("Simmel e Pareto",[dict(h='Simmel · sociologia formale',t="Studia le forme dell'interazione sociale."),dict(h='Simmel · modernità',t="Denaro e vita metropolitana e la psicologia dell'individuo."),dict(h='Pareto · azioni logiche',t="I mezzi sono uniti ai fini in modo corretto."),dict(h='Pareto · azioni non-logiche',t="Guidate da impulsi, sentimenti o residui psicosociali."),dict(h='Teoria delle élite',t="Minoranze che si alternano al potere.")],
  ["Simmel e Pareto","Analizza anche l'impatto","Vilfredo Pareto distingue","Le azioni non-logiche sono","Pareto propone anche"],None),
'AP_T5':("La Scuola di Chicago",[dict(h='Sociologia urbana',t="Robert Park: osservazione diretta sul campo nelle metropoli americane."),dict(h='Che cosa analizza',t="Segregazione spaziale, conflitti di classe ed etnici, isolamento sociale."),dict(h='Teorema di Thomas',t="Se gli uomini definiscono reali certe situazioni, esse saranno reali nelle loro conseguenze."),dict(h='Thomas e Znaniecki',t="«Il contadino polacco in Europa e in America»: documenti personali e lettere private.")],
  ["La Scuola di Chicago","Analizza la segregazione","Poi arriva il teorema","Thomas lo applica"],None),
}
scn.AP=AP
# ---- mappe del docente
def Bx_(*a,**k): return scn.Bx(*a,**k)
MAPS={}
MAPS['MAP_T1']=dict(title="Come nasce la sociologia?",order=['R','B1','B2','B3','B4'],
 cues=["Come nasce la sociologia","nasce nella seconda metà","Ha come presupposti","la Rivoluzione francese","la Rivoluzione industriale"],
 boxes=[Bx_('R',640,300,640,110,"LA SOCIOLOGIA",'root',46),
  Bx_('B1',60,580,540,240,"nella seconda metà dell'Ottocento",'cel',40,parent='R',label='nasce',lab=(540,495),route=[(780,410),(780,495),(330,495),(330,580)]),
  Bx_('B2',690,580,370,240,"la Rivoluzione scientifica",'kw',40,parent='R',route=[(1140,410),(1140,495),(875,495),(875,580)]),
  Bx_('B3',1090,580,370,240,"la Rivoluzione francese",'kw',40,parent='R',route=[(1140,410),(1140,495),(1275,495),(1275,580)]),
  Bx_('B4',1490,580,370,240,"la Rivoluzione industriale",'kw',40,parent='R',route=[(1140,410),(1140,495),(1675,495),(1675,580)])],
 extra=[("ha come presupposti",(1140,452),'B2')])
MAPS['MAP_T2']=dict(title="In che cosa consistono le prime riflessioni scientifiche sulla società?",order=['C0','C1','M0','M1','M2','D0','D1','D2'],
 cues=["Auguste Comte afferma","la sociologia deve analizzare","Karl Marx afferma","la società capitalistica è la contrapposizione","l'appartenenza a una classe","Émile Durkheim afferma","esistono tendenze collettive","esistono due principali forme"],
 boxes=[Bx_('C0',730,140,460,66,"AUGUSTE COMTE",'root',36),
  Bx_('C1',410,262,1100,110,"la sociologia deve analizzare i fenomeni sociali con gli stessi metodi delle scienze naturali",'kw',34,parent='C0',label='afferma che',lab=(960,234)),
  Bx_('M0',740,414,440,66,"KARL MARX",'root',36),
  Bx_('M1',60,536,840,150,"la società capitalistica è la contrapposizione tra borghesia e proletariato",'kw',34,parent='M0',route=[(960,480),(960,508),(480,508),(480,536)]),
  Bx_('M2',940,536,920,150,"l'appartenenza a una classe sociale influenza la rappresentazione che gli individui si creano dei loro rapporti reciproci e della società",'kw',34,parent='M0',route=[(960,480),(960,508),(1400,508),(1400,536)]),
  Bx_('D0',720,730,480,66,"ÉMILE DURKHEIM",'root',36),
  Bx_('D1',60,852,840,150,"esistono tendenze collettive capaci di guidare le azioni individuali",'kw',34,parent='D0',route=[(960,796),(960,824),(480,824),(480,852)]),
  Bx_('D2',940,852,920,150,"esistono due principali forme di coesione: la solidarietà meccanica e la solidarietà organica",'kw',34,parent='D0',route=[(960,796),(960,824),(1400,824),(1400,852)])],
 extra=[("afferma che",(960,508),'M1'),("afferma che",(960,824),'D1')])
MAPS['MAP_T3']=dict(title="Qual è l'oggetto della sociologia secondo Weber?",order=['R','A1','A2','B1','B2'],
 cues=["Qual è l'oggetto","Max Weber elabora","ossia modelli interpretativi","Sostiene che l'oggetto","cioè comportamenti"],
 boxes=[Bx_('R',700,170,520,100,"MAX WEBER",'root',46),
  Bx_('A1',60,430,860,190,"una classificazione delle azioni sociali attraverso tipi ideali",'kw',40,parent='R',label='elabora',lab=(490,350),route=[(820,270),(820,350),(490,350),(490,430)]),
  Bx_('A2',60,780,860,160,"modelli interpretativi astratti",'lil',40,parent='A1',label='ossia',lab=(490,700)),
  Bx_('B1',1000,430,860,190,"l'oggetto della sociologia è costituito dalle azioni sociali",'kw',40,parent='R',label='sostiene che',lab=(1430,350),route=[(1100,270),(1100,350),(1430,350),(1430,430)]),
  Bx_('B2',1000,780,860,160,"comportamenti individuali che hanno un significato sociale",'men',40,parent='B1',label='cioè',lab=(1430,700))])
MAPS['MAP_T4']=dict(title="Di che cosa si deve occupare la sociologia secondo Simmel?",order=['S0','S1','S2','T2','P0','P1','P2','P3'],
 cues=["Di che cosa si deve occupare","Georg Simmel sostiene","la sociologia è una disciplina formale","le strutture sociali sono","In che modo Pareto classifica","Vilfredo Pareto analizza","le dinamiche di potere","distingue tra azioni logiche"],
 boxes=[Bx_('S0',700,150,520,80,"GEORG SIMMEL",'root',40),
  Bx_('S1',60,330,840,130,"la sociologia è una disciplina formale",'kw',38,parent='S0',label='sostiene che',lab=(960,282),route=[(960,230),(960,300),(480,300),(480,330)]),
  Bx_('S2',1020,330,840,130,"le strutture sociali sono il risultato di interazioni umane",'kw',38,parent='S0',route=[(960,230),(960,300),(1440,300),(1440,330)]),
  Bx_('T2',60,530,1800,70,"In che modo Pareto classifica le azioni sociali?",'txt',46),
  Bx_('P0',700,640,520,80,"VILFREDO PARETO",'root',40),
  Bx_('P1',60,830,560,130,"le dinamiche di potere",'kw',38,parent='P0',label='analizza',lab=(340,780),route=[(800,720),(800,780),(340,780),(340,830)]),
  Bx_('P2',1000,830,400,130,"azioni logiche",'kw',38,parent='P0',route=[(1120,720),(1120,780),(1200,780),(1200,830)]),
  Bx_('P3',1440,830,420,130,"azioni non-logiche",'kw',38,parent='P0',route=[(1120,720),(1120,780),(1650,780),(1650,830)])],
 extra=[("distingue tra",(1120,752),'P2')])
MAPS['MAP_T5']=dict(title="Che cosa studia la Scuola di Chicago?",order=['R','B1','B2'],
 cues=["Che cosa studia","studia la realtà urbana","e il modo in cui"],
 boxes=[Bx_('R',620,260,680,110,"LA SCUOLA DI CHICAGO",'root',46),
  Bx_('B1',60,560,820,250,"la realtà urbana",'kw',42,parent='R',label='studia',lab=(470,470),route=[(780,370),(780,470),(470,470),(470,560)]),
  Bx_('B2',1000,560,860,250,"il modo in cui la percezione della realtà influenza le scelte individuali",'kw',42,parent='R',route=[(1140,370),(1140,470),(1430,470),(1430,560)])])
MAPS['MAP_FIN']=dict(title="Quali sono gli autori classici della sociologia?",order=['R','B1','B2','B3','B4','B5'],
 cues=["Mappa finale","La sociologia nasce","Le prime riflessioni","Weber sostiene","Simmel sostiene","La Scuola di Chicago studia"],
 boxes=[Bx_('R',520,200,880,110,"GLI AUTORI CLASSICI DELLA SOCIOLOGIA",'root',44),
  Bx_('B1',60,540,330,330,"nasce nella seconda metà dell'Ottocento",'cel',36,parent='R',route=[(760,310),(760,430),(225,430),(225,540)]),
  Bx_('B2',420,540,340,330,"prime riflessioni scientifiche: Comte, Marx, Durkheim",'kw',36,parent='R',route=[(860,310),(860,430),(590,430),(590,540)]),
  Bx_('B3',790,540,340,330,"Weber: l'oggetto della sociologia sono le azioni sociali",'kw',36,parent='R',route=[(960,310),(960,540)]),
  Bx_('B4',1160,540,340,330,"Simmel: disciplina formale · Pareto: azioni logiche e non-logiche",'kw',36,parent='R',route=[(1060,310),(1060,430),(1330,430),(1330,540)]),
  Bx_('B5',1530,540,330,330,"Scuola di Chicago: la realtà urbana",'kw',36,parent='R',route=[(1160,310),(1160,430),(1695,430),(1695,540)])])
scn.MAPS=MAPS
# map_png con riquadri di solo testo ('txt') e etichette extra
def map_png(key,visible,active,page,path,partial_label=True):
    M=MAPS[key]; bx=scn.map_geom(M)
    h='<div style="position:absolute;left:60px;top:14px;font-family:Bricolage;font-weight:800;font-size:46px;color:#0B1530"><span style="color:#E8571A">◗</span> %s</div>'%esc(M['title'])
    h+='<div style="position:absolute;right:60px;top:70px;display:flex;gap:20px;font-size:26px;font-weight:600">%s</div>'%''.join('<div style="display:flex;align-items:center;gap:8px"><span style="width:26px;height:22px;border-radius:5px;background:%s;border:3px solid %s;display:inline-block"></span>%s</div>'%(COL[c][0],COL[c][1],esc(t)) for c,t in scn.LEG)
    h+='<div style="position:absolute;left:60px;right:60px;top:108px;height:2px;background:#E3E8F0"></div>'
    svg='<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><defs><marker id="ar" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="userSpaceOnUse" viewBox="0 0 10 10"><path d="M0,0 L10,5 L0,10 z" fill="#0B1530"/></marker></defs>'
    lab=''
    for b in M['boxes']:
        if b['id'] not in visible or not b['pts']: continue
        pts=b['pts']; d='M'+' L'.join('%d,%d'%p for p in pts)
        svg+='<path d="%s" fill="none" stroke="#0B1530" stroke-width="5" stroke-linejoin="round" marker-end="url(#ar)"/>'%d
        if b['label']: lab+='<div style="position:absolute;left:%dpx;top:%dpx;transform:translate(-50%%,-50%%);background:#fff;padding:0 10px;font-size:34px;font-weight:600;color:#0B1530;white-space:nowrap">%s</div>'%(b['lab'][0],b['lab'][1],esc(b['label']))
    for t,(x,y),need_id in M.get('extra',[]):
        if need_id in visible: lab+='<div style="position:absolute;left:%dpx;top:%dpx;transform:translate(-50%%,-50%%);background:#fff;padding:0 10px;font-size:34px;font-weight:600;white-space:nowrap">%s</div>'%(x,y,esc(t))
    svg+='</svg>'
    h+=svg+lab
    for b in M['boxes']:
        if b['id'] not in visible: continue
        if b['col']=='txt':
            h+='<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;display:flex;align-items:center;font-family:Bricolage;font-weight:800;font-size:%dpx;color:#0B1530"><span style="color:#E8571A;margin-right:10px">◗</span> %s</div>'%(b['x'],b['y'],b['w'],b['h'],b['fs'],esc(b['text'])); continue
        f,bd=COL[b['col']]
        if active==b['id']: f='#FFE600'
        h+='<div style="position:absolute;left:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;border:5px solid %s;border-radius:18px;display:flex;align-items:center;justify-content:center;text-align:center;padding:6px 18px;font-size:%dpx;line-height:1.22;font-weight:%d;color:#0B1530">%s</div>'%(b['x'],b['y'],b['w'],b['h'],f,bd,b['fs'],700 if b['col']=='root' else 600,esc(b['text']))
    h+='<div class="foot" style="left:60px;top:1038px">%s</div><div class="foot" style="right:60px;top:1038px">Pagina %d</div>'%(MATERIA,page)
    shot(h,path)
scn.map_png=map_png
# ---- pillole
PIL={
'PIL_T1':(["La sociologia nasce nella seconda metà dell'Ottocento.","Alla base: rivoluzione scientifica, francese e industriale.","Prima cattedra: Bordeaux, 1887, con Émile Durkheim.","Primo dipartimento statunitense: Chicago, 1892.","Dalla comunità, con relazioni intime, alla società, con rapporti utilitaristici."],
  ["La sociologia nasce","Alla base ci sono","La prima cattedra","Il primo dipartimento","Si passa dalla comunità"]),
'PIL_T2':(["Comte: tre stadi, teologico, metafisico e positivo.","Comte chiama la sociologia fisica sociale: statica e dinamica.","Marx: la struttura economica determina la sovrastruttura.","Marx: la storia è lotta tra borghesia e proletariato.","Durkheim: fatti sociali, tre tipi di suicidio, solidarietà meccanica e organica."],
  ["Comte distingue tre stadi","Chiama la sociologia","Per Marx la struttura","Per Marx la storia","Durkheim studia"]),
'PIL_T3':(["Per Weber l'oggetto della sociologia è l'agire sociale.","È un comportamento umano intenzionale e dotato di senso.","Quattro tipi: razionale rispetto allo scopo, razionale rispetto al valore, affettivo, tradizionale.","Il disincantamento del mondo: razionalizzazione, burocrazia ed efficienza.","I tipi ideali sono modelli interpretativi astratti."],
  ["L'oggetto della sociologia","È un comportamento","I tipi sono quattro","Il disincantamento","I tipi ideali"]),
'PIL_T4':(["Simmel: la sociologia formale studia le forme dell'interazione sociale.","Modernità, denaro e vita metropolitana influenzano la psicologia dell'individuo.","Pareto distingue azioni logiche e azioni non-logiche.","Le azioni non-logiche sono guidate da impulsi, sentimenti o residui.","Teoria delle élite: minoranze che si alternano al potere."],
  ["Simmel studia","Modernità, denaro","Pareto distingue","Le azioni non-logiche sono","La teoria delle élite"]),
'PIL_T5':(["La Scuola di Chicago: sociologia urbana ed etnografica.","Robert Park: osservazione diretta nelle metropoli americane.","Segregazione, conflitti di classe ed etnici, isolamento sociale.","Thomas e Znaniecki: «Il contadino polacco in Europa e in America».","Teorema di Thomas: se gli uomini definiscono reali certe situazioni, esse saranno reali nelle loro conseguenze."],
  ["La Scuola di Chicago si concentra","Robert Park usa","Studia segregazione","Thomas e Znaniecki scrivono","Il teorema di Thomas dice"]),
}
scn.PIL=PIL
scn.GLOS=[("Comunità","forma tradizionale di vita associata, tipica della famiglia o del villaggio, con relazioni frequenti, confidenziali e intime.","Comunità forma tradizionale"),
("Società","forma di vita associata che si sviluppa con l'urbanizzazione e l'industrializzazione, con rapporti utilitaristici regolati da contratti.","Società forma di vita"),
("Fisica sociale","il termine con cui Comte definisce la sociologia, divisa in statica sociale e dinamica sociale.","Fisica sociale il termine"),
("Sovrastruttura","per Marx, le idee, la cultura e le leggi di una società, determinate dalla struttura economica.","Sovrastruttura per Marx"),
("Falsa coscienza","la visione che la classe dominante crea nei dominati, per legittimare il proprio potere e nascondere lo sfruttamento.","Falsa coscienza la visione"),
("Fatto sociale","modo di agire, di pensare e di sentire esterno all'individuo, ma dotato di un potere di coercizione.","Fatto sociale modo"),
("Suicidio anomico","il suicidio legato alla mancanza di regole chiare nella società.","Suicidio anomico il suicidio"),
("Solidarietà meccanica","tipica delle società tradizionali, con individui simili e scarsa divisione del lavoro.","Solidarietà meccanica tipica"),
("Solidarietà organica","tipica delle società moderne, con forte divisione del lavoro e alta interdipendenza.","Solidarietà organica tipica"),
("Agire sociale","comportamento umano intenzionale e dotato di senso, orientato verso l'atteggiamento di altri individui.","Agire sociale comportamento"),
("Disincantamento del mondo","progressiva razionalizzazione, che elimina le spiegazioni magiche e religiose.","Disincantamento del mondo progressiva"),
("Sociologia formale","lo studio delle forme dell'interazione sociale.","Sociologia formale lo studio"),
("Azioni non-logiche","azioni guidate da impulsi, sentimenti o residui psicosociali.","Azioni non-logiche azioni"),
("Teorema di Thomas","se gli uomini definiscono reali certe situazioni, esse saranno reali nelle loro conseguenze.","Teorema di Thomas se gli uomini")]
def scene_ripasso(name):
    lines=['<b>%s</b>'%esc(TOPICS[0])+' — tre rivoluzioni, dalla comunità alla società','<b>Le prime riflessioni</b> — Comte, Marx e Durkheim','<b>Weber</b> — l\'agire sociale e il disincantamento del mondo','<b>Simmel e Pareto</b> — sociologia formale, azioni logiche e non-logiche','<b>La Scuola di Chicago</b> — sociologia urbana e teorema di Thomas','<b>Ora tocca a te:</b> la verifica finale']
    cues=['Primo argomento','Secondo argomento','Terzo argomento','Quarto argomento','Quinto argomento','Ora tocca a te']
    r=scene_dark_lines(name,'RIPASSO FINALE','Che cosa abbiamo visto',lines,'RIPASSO_FINALE',cues,jingle='repaso.wav',tail=1.4,lead=2.6,tsize=40,top=400,title_size=70)
    r['tl']='R'; return r
scn.scene_ripasso=scene_ripasso
# ---- compiti del docente (testo esatto dal PDF)
COMPITI=["Ricostruisci il contesto storico in cui nasce la sociologia nel XIX secolo, spiegando il ruolo svolto dalle tre grandi rivoluzioni (scientifica, francese e industriale) e illustrando le differenze fondamentali tra il modello tradizionale di comunità e quello moderno di società.",
"Confronta la prospettiva positivista di Auguste Comte (legge dei tre stadi e distinzione tra statica e dinamica sociale) con il materialismo storico di Karl Marx (rapporto tra struttura economica e sovrastruttura, lotta di classe e critica dell'ideologia).",
"Analizza il pensiero sociologico di Émile Durkheim, definendo il concetto di fatto sociale, illustrando i tre tipi di suicidio individuati nei suoi studi (egoistico, altruistico e anomico) e spiegando la differenza tra solidarietà meccanica e solidarietà organica.",
"Descrivi la sociologia comprendente di Max Weber, soffermandoti sulla definizione di agire sociale, sulle sue quattro tipologie e sul processo di disincantamento del mondo, e presenta infine i contributi di Georg Simmel, Vilfredo Pareto e della Scuola di Chicago (incluso il teorema di Thomas)."]
def comp_png(i,path):
    b=LG+'<div class="dtag" style="top:170px">COMPITI · %s</div>'%('COMPITO %d DI %d'%(i+1,len(COMPITI)) if i<len(COMPITI) else 'ORA TOCCA A TE')
    if i<len(COMPITI):
        b+='<div style="position:absolute;left:120px;top:260px;width:1680px;border:8px solid #FFE600;border-radius:28px;padding:40px 52px;font-size:46px;line-height:1.38;font-weight:600;background:rgba(255,255,255,.06)">%s</div>'%esc(COMPITI[i])
    else:
        b+='<div class="dtit" style="top:300px;font-size:84px;color:#FFE600">Svolgi i compiti qui sotto</div><div style="position:absolute;left:120px;top:520px;width:1600px;font-size:56px;line-height:1.4;font-weight:600">Premi <b style="color:#FFE600">Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.</div>'
    scn.dk_shot(b,path)
def scene_compiti_intro(name):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','CI')
    p=f'{OUT}/{name}.png'
    scn.dk_shot(LG+'<div class="dtag" style="top:360px">PER TE</div><div class="dtit" style="top:420px;font-size:150px">Compiti</div><div style="position:absolute;left:120px;top:660px;width:140px;height:10px;background:#FFE600;border-radius:5px"></div>',p)
    lay=states_video([(p,0)],3.5,f'{OUT}/{name}_l.mov',alpha=True)
    mk=compose(name,3.5,('loop',dark_loop()),layer=lay,prevpng=prev['png'],events=[(TRANS,0,0.5,0,0),(SND+'/titolo.wav',0.4,0.6,0,0)])
    return finish(name,3.5,mk,'CI')
def scene_compiti(name):
    if not need(name): return finish(name,dur(f'{OUT}/{name}.mkv'),f'{OUT}/{name}.mkv','C')
    f,d,real=vnorm('COMPITI',VC.V['COMPITI']); lead=1.2
    ct=cue_times(VC.V['COMPITI'],['Primo compito','Secondo compito','Terzo compito','Quarto compito','Svolgi i compiti'],d,f if real else None); total=lead+d+2.0
    sts=[]
    for i in range(5):
        p=f'{OUT}/{name}_{i}.png'; comp_png(i,p); sts.append((p,0 if i==0 else lead+ct[i]-0.2))
    lay=states_video(sts,total,f'{OUT}/{name}_l.mov',alpha=True,fade=0.3)
    mk=compose(name,total,('loop',dark_loop()),layer=lay,prevpng=prev['png'],events=[(f,lead,VG,0,0),(trans_short(),0,0.5,0,0)])
    return finish(name,total,mk,'C')
def scene_sigla_fin(name):
    return scn.scene_finale(name)
