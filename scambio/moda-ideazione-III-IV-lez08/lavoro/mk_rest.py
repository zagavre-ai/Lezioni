import sys,json,os
sys.path.insert(0,'/home/user/work/build')
from sc import *
from mk_blue import blue
OUT=B+'/schede'
ARG=['Storia, arte e mosaici','Tessuti e abbigliamento civile',"Acconciature e costume nell'arte bizantina",'Costume religioso e liturgia']
PIL={1:["L'impero d'Occidente entra in crisi; l'impero d'Oriente consolida i confini fino al <b>1453</b>","<b>Editto di Milano</b> nel 313 · <b>Costantinopoli</b> fondata nel 330","L'arte bizantina rappresenta <b>l'invisibile</b>: figure piatte, frontali e rigide, su fondo d'oro","<b>Mosaici</b>: tessere su calce fresca, in tre varianti (opus sectile, tessellatum, vermiculatum)","A <b>San Vitale</b>, Giustiniano e Teodora hanno l'<b>aureola</b>"],
2:["Nel <b>VI secolo</b> due monaci portano di nascosto i bachi da seta dalla Cina: <b>monopolio imperiale</b>","<b>Sciamito</b>: seta pesante a quattro trame","<b>Porpora</b>: riservata alla famiglia imperiale","Uomini: tunica corta, brache, campagi rossi, clamide · Donne: tunica lunga, clamide o paenula","Distintivi di corte: <b>tablion</b>, <b>maniakion</b>, <b>loron</b>"],
3:["Uomini di corte: capelli lunghi fino alle orecchie · lunghe barbe con l'imperatore <b>Eraclio</b>","Donne: capelli raccolti in <b>rotoli</b>, trattenuti da nastri o cuffie","<b>Teodora</b>: tunica bianca, clamide purpurea, diadema","<b>Giustiniano</b>: clamide porpora con tablion, tunica bianca, campagi rossi, diadema","<b>Re Magi</b>: mandyas, scramangion, anaxyrides","<b>Santa Pelagia</b>: tunica bianca, sopravveste in broccato, diadema con rubino centrale"],
4:["I paramenti derivano dai <b>costumi civili romani</b>: seta, lana o lino","<b>Colori</b>: viola (avvento, quaresima) · verde (tempo ordinario) · bianco (pasqua, natale, santi) · rosso (pentecoste, martirio)","Dalmatica con clavi, <b>casula</b> (pianeta), piviale e stola","<b>Insegne del vescovo</b>: mitria, pastorale, guanti e pallio","I <b>mosaici di Ravenna</b> ispirano la moda di oggi: silhouette maestose, colori caldi"]}
def pillola(n):
    name=f'P{n}_PILLOLA'; vd=vdur(name); lead=1.6
    nums=['Uno:','Due:','Tre:','Quattro:','Cinque:','Sei:']
    lines=PIL[n]; ts=starts(name,nums[:len(lines)])
    L=[dict(html=x,t=lead+ts[i],d=2) for i,x in enumerate(lines)]
    D=lead+vd+1.6; step=min(120,(1000-340)//len(lines))
    P=dict(tag='RIPASSO',title=ARG[n-1],tsize=70,ttop=185,bartop=135,lines=L,ltop=330,lstep=step,lfont=40,t_tag=.2,t_tt=.4)
    blue(f'P{n}',P,D,[(name,lead)],[jingle('repaso.wav',0.2,3)],events=[0.2,0.4]+[l['t'] for l in L],); return D
def sapevi(k,frag_txt):
    name=f'{k}_SAPEVI'; vd=vdur(name); lead=1.0
    t=TXT[name].replace('Lo sapevi? ','')
    D=lead+vd+1.4
    P=dict(tag='LO SAPEVI?',title=t,tsize=64,ttop=330,bartop=205,t_tt=lead+0.2)
    blue(f'SAP_{k}',P,D,[(name,lead)],[jingle('titolo.wav',0.2,3)]); return D
def riepilogo():
    name='RIPASSO_FINALE'; vd=vdur(name); lead=1.2
    fr=['Primo argomento','Secondo argomento','Terzo argomento','Quarto argomento']; ts=starts(name,fr)
    txt=["Da Costantino a Giustiniano e Teodora: arte simbolica, figure frontali su fondo d'oro, mosaici in tre varianti","Seta di Costantinopoli, sciamito, porpora imperiale · tunica, clamide, paenula · tablion, maniakion, loron","Capelli e barbe · Teodora, Giustiniano, Eudossia, i Re Magi e Santa Pelagia","Colori liturgici, vesti principali e insegne del vescovo · la moda di oggi"]
    pos=[(100,290),(990,290),(100,640),(990,640)]
    blocks=[]
    for i in range(4):
        nx=ts[i+1] if i<3 else vd
        blocks.append(dict(h=f'{i+1} · {ARG[i]}',html=txt[i],x=pos[i][0],y=pos[i][1],w=830,hh=310,t=lead+ts[i],d=nx-ts[i]))
    D=lead+vd+1.4
    P=dict(tag='RIPASSO FINALE',title='Tutta la lezione',tsize=72,ttop=170,bartop=130,blocks=blocks)
    blue('RIEP',P,D,[(name,lead)],[jingle('repaso.wav',0.2,3)],events=[b['t'] for b in blocks]+[.2,.4]); return D
def verifica():
    D=7.0; name='VERIFICA'; vd=vdur(name)
    P=dict(tag='VERIFICA DI SBARRAMENTO',title='Mettiti alla prova',tsize=108,ttop=240,bartop=205,sub='7 domande · per continuare serve almeno l\'80%',subtop=520)
    D=max(D,0.8+vd+1.0)
    blue('VER',P,D,[(name,0.8)],[jingle('quiz.wav',0.5,3)]); return D
def compiti_intro():
    D=3.6
    P=dict(tag='ADESSO TOCCA A TE',title='Compiti',tsize=130,ttop=300,bartop=250)
    blue('CINTRO',P,D,[],[jingle('titolo.wav',0.3,3)]); return D
def slides_scene(nome,label,slides,voice,lead,vd,page0,tail=1.4,titles=None):
    """slide bianche a tutta larghezza (glossario, compiti): slides=[{title,cards:[{t(rel voce),text}]}]"""
    for i,s in enumerate(slides):
        for c in s['cards']: c['t']+=lead
        s['t0']=-1.0 if i==0 else s['cards'][0]['t']-0.5; s['pg']=page0+i; s['kw']=[]; s['w']=1790
    for i,s in enumerate(slides): s['t1']=slides[i+1]['t0']+0.4 if i+1<len(slides) else lead+vd+tail+2
    D=lead+vd+tail
    P=dict(label=label,band=dict(name='',subject=''),slides=slides,media=[],footer=f'{MATERIA} · Pagina {page0}',footerBase=MATERIA,noprof=True)
    ev=[]
    for s in slides: ev+=[s['t0'],s['t1']-0.4]+[c['t']-0.1 for c in s['cards']]+[c['t']+0.5 for c in s['cards']]
    plate=f'{OUT}/{nome}_plate.mp4'; rendi.rendi(B+'/slide.html',P,D,plate,events=ev)
    wav=f'{OUT}/{nome}.wav'; mix(voice_events([(voice,lead)]),D,wav); finale(plate,wav,D,f'{OUT}/{nome}.mp4',color='white'); os.remove(plate); os.remove(wav); return D
GL=[('Sciamito','seta pesante, formata da quattro trame'),('Orbicoli e tabule','cornici circolari o quadrangolari che racchiudono i motivi decorativi'),('Tablion','rettangolo di stoffa preziosa sul davanti del mantello'),
('Maniakion','collaretta ricamata con pietre preziose e perle, che copre le spalle'),('Loron','lunga striscia di tessuto damascato, con fili d\'oro e gemme'),('Campagi','scarpe di pelle rossa ricamate in oro'),
('Clamide','ampio mantello rettangolare, fissato sulla spalla destra da una fibula'),('Paenula','mantello circolare con cappuccio'),('Calantiche','cuffie o reticelle usate per raccogliere i capelli'),
('Dalmatica','veste bianca con maniche ampie e strisce purpuree verticali, i clavi'),('Casula, o pianeta','veste circolare con un\'apertura centrale per la testa'),('Pallio','lunga striscia di lana bianca con croci nere'),
('Piviale','ampio mantello semicircolare con cappuccio'),('Stola','lunga striscia di tessuto con frange, simbolo del sacerdozio')]
def glossario(page0):
    name='GLOSSARIO'; vd=vdur(name); lead=1.4
    frs=['Sciamito:','Orbicoli e tabule:','Tablion:','Maniakion:','Loron:','Campagi:','Clamide:','Paenula:','Calantiche:','Dalmatica:','Casula, o pianeta:','Pallio:','Piviale:','Stola:']
    ts=starts(name,frs); slides=[]
    for k in range(0,14,3):
        cs=[dict(t=ts[j],text=f'<b>{GL[j][0]}</b>: {GL[j][1]}.') for j in range(k,min(14,k+3))]
        slides.append(dict(title='Glossario',cards=cs))
    return slides_scene('GLOS','GLOSSARIO',slides,name,lead,vd,page0),len(slides)
def compiti(page0):
    name='COMPITI'; vd=vdur(name); lead=1.2
    qs=json.load(open('/home/user/work/voci/compiti_q.json')); qs[1]=qs[1].replace('nel VI secolo','nel VI secolo')
    ords=['Primo compito.','Secondo compito.','Terzo compito.','Quarto compito.','Quinto compito.']
    ts=starts(name,ords+['Svolgi i compiti'])
    cs=[dict(t=ts[i],text=f'<b>{i+1}</b> · {qs[i]}') for i in range(5)]
    fin=dict(t=ts[5],text='<b>Svolgi i compiti qui sotto e premi Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.')
    slides=[dict(title='Compiti',cards=cs[:3]),dict(title='Compiti',cards=cs[3:]+[fin])]
    return slides_scene('COMP','COMPITI',slides,name,lead,vd,page0,tail=3.0),2
def fine_mappa(page):
    sys.argv=['x']; import mk_maps
    n=0; name='MAPPA_FINALE'; vd=vdur(name); lead=0.4
    fr=['La mappa della lezione: il costume bizantino','Civiltà bizantina: storia, arte e mosaici.','Tessuti e abbigliamento civile.','Acconciature e costume nell\'arte bizantina.','Costume religioso e liturgia.']
    ts=starts(name,fr)
    cols=['celeste','pag','menta','lilla']
    nodes=[dict(id='c',kind='c',col='pesca',x=560,y=200,w=800,h=130,text='Il costume bizantino',f=0)]
    heads=['Civiltà bizantina: storia, arte e mosaici','Tessuti e abbigliamento civile','Acconciature e costume nell\'arte bizantina','Costume religioso e liturgia']
    xs=[60,515,970,1425]
    for i in range(4): nodes.append(dict(id=f'h{i}',kind='h',col=cols[i],x=xs[i],y=560,w=430,h=230,text=heads[i]))
    for i,nd in enumerate(nodes): 
        nd['t']=lead+ts[i]; nd['d']=(ts[i+1]-ts[i]) if i<4 else vd-ts[i]
    D=lead+vd+0.5+4.0+0.5
    P=dict(label='MAPPA · TUTTA LA LEZIONE',q='Quali sono i rami della lezione sul costume bizantino?',qw=1800,footer=f'{MATERIA} · Pagina {page}',nodes=nodes,edges=[['c',f'h{i}'] for i in range(4)])
    plate=f'{OUT}/MFIN_plate.mp4'; rendi.rendi(B+'/mappa.html',P,D,plate,events=[n['t'] for n in nodes]+[n['t']+n['d'] for n in nodes],win=(0.3,1.0))
    wav=f'{OUT}/MFIN.wav'; mix(voice_events([(name,lead)]),D,wav); finale(plate,wav,D,f'{OUT}/MFIN.mp4',color='white'); os.remove(plate); os.remove(wav); return D
if __name__=='__main__':
    what=sys.argv[1]
    if what=='pill': [print(pillola(n)) for n in (1,2,3,4)]
    if what=='sap': print(sapevi('L1',None),sapevi('L2',None))
    if what=='riep': print(riepilogo())
    if what=='ver': print(verifica(),compiti_intro())
    if what=='glos': print(glossario(60))
    if what=='comp': print(compiti(66))
    if what=='mfin': print(fine_mappa(65))
