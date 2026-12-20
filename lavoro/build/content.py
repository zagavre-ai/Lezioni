import json
S=json.load(open(W+'/trasc.json')) if False else json.load(open('/tmp/claude-0/w/trasc.json'))
def wt(i, q, nth=0):
    """tempo di inizio di 'q' (testo) dentro il segmento i"""
    s='';off=[]
    for t,p in S[i]['parole']:
        off.append((len(s),t)); s+=p
    ix=-1
    for _ in range(nth+1): ix=s.lower().find(q.lower(),ix+1)
    if ix<0: raise ValueError((i,q,s))
    t=None
    for o,tt in off:
        if o<=ix: t=tt
    return t
st=lambda i: S[i]['inizio']; en=lambda i: S[i]['fine']
# --- blocchi del prof (tempi sorgente continui, tagli nelle pause)
D={}
D['D0']=dict(a=st(0)-0.2, b=en(11)+0.2)
D['D1']=dict(a=st(13)-0.15, b=en(65)+0.25)
D['D2']=dict(a=st(66)-0.15, b=en(90)+0.25)
D['D3']=dict(a=st(91)-0.15, b=en(122)+0.25)
D['D4']=dict(a=st(123)-0.15, b=en(137)+0.25)
D['D5']=dict(a=wt(138,'In')-0.15, b=en(156)+0.3)   # "Infine, la pratica..."
def card(label,text): return '<b>%s</b> %s'%(label,text) if label else text
# slide: sec, title, cards, kw, acts[(t_src, idx)], t0, t1
SL={}
SL['D1']=[
 dict(title="Introduzione all'antropologia", t0=st(13)-0.15, t1=st(41)-0.4,
  cards=['<b>Definizione ed etimologia:</b> la parola deriva dai termini greci <i>anthropos</i> («uomo») e <i>logos</i> («discorso»).',
         '<b>Oggetto di studio:</b> studia gli esseri umani in quanto produttori di cultura.'],
  acts=[(st(19),0),(wt(25,'e studia')-0.1,1)], kw=['antropologia','anthropos','logos','cultura']),
 dict(title='Una scienza «recente»', t0=st(41)-0.4, t1=st(55)-0.4,
  cards=['<b>Origini moderne:</b> si sviluppa nel XIX secolo, a differenza di altre discipline come la pedagogia che hanno radici molto più antiche.'],
  acts=[(st(41),0)], kw=['XIX secolo','Ottocento','pedagogia']),
 dict(title='Le tappe fondamentali', t0=st(55)-0.4, t1=st(64)-0.2,
  cards=['<b>1848:</b> nasce a Londra il <i>Royal Anthropological Institute</i>, la prima istituzione pubblica di studi antropologici.',
         '<b>1855:</b> viene istituita in Francia la prima cattedra di antropologia, a Parigi.',
         '<b>Anni cinquanta dell\'Ottocento:</b> negli Stati Uniti Henry Lewis Morgan pubblica i primi studi sui nativi americani.'],
  acts=[(wt(55,'istituzione formale')-0.2,0),(st(56),1),(wt(60,'Stati Uniti')-0.3,2)], kw=['1848','1855','Londra','Parigi','Morgan']),
 dict(title='I paesi guida', t0=st(64)-0.2, t1=en(65)+0.25,
  cards=['<b>Paesi guida:</b> Gran Bretagna, Francia e Stati Uniti sono stati a lungo i territori di riferimento per la ricerca.'],
  acts=[(wt(64,'ponendo')-0.2,0)], kw=['Gran Bretagna','Francia','Stati Uniti']),
]
SL['D2']=[
 dict(title='Il concetto antropologico di «cultura»', t0=st(66)-0.15, t1=st(72)-0.3,
  cards=['<b>L\'essere umano:</b> è un essere contemporaneamente biologico e sociale, studiato anche da biologia, psicologia e sociologia.',
         '<b>La specificità dell\'antropologia:</b> analizza l\'uomo specificamente come elaboratore di cultura.'],
  acts=[(st(68),0),(wt(71,'L\'antropologia adotta')-0.2,1)], kw=['biologia','psicologia','sociologia','cultura']),
 dict(title='Elaborare una cultura', t0=st(72)-0.3, t1=st(87)-0.3,
  cards=['<b>Cosa significa «elaborare una cultura»:</b> modificare le condizioni naturali della vita introducendo regole matrimoniali, giuridiche, economiche, morali e religiose.',
         '<b>Temi principali:</b> linguaggio, parentela, economia, politica, mitologia, riti religiosi e tradizioni popolari.'],
  acts=[(st(72)+0.2,0),(st(84)-0.2,1)], kw=['regole','linguaggio','parentela','mitologia']),
 dict(title='Obiettivo e metodo', t0=st(87)-0.3, t1=en(90)+0.25,
  cards=['<b>Obiettivo:</b> comprendere le risposte socialmente organizzate ai problemi di sopravvivenza posti dall\'ambiente e cogliere il significato della vita sociale dei popoli.',
         '<b>Etnografia:</b> la descrizione dei comportamenti sociali e culturali di un gruppo umano, basata sulla convivenza prolungata del ricercatore sul posto.'],
  acts=[(st(87),0),(wt(88,'etnografia')-0.2,1)], kw=['sopravvivenza','etnografia','ricercatore']),
]
SL['D3']=[
 dict(title='Le due grandi aree', t0=st(91)-0.15, t1=st(98)-0.3,
  cards=['<b>Le due grandi aree:</b> storicamente l\'antropologia si divide in antropologia fisica e antropologia culturale.',
         '<b>Antropologia fisica:</b> studia l\'uomo come essere biologico nel tempo e nello spazio.',
         '<b>Antropologia culturale:</b> chiamata etnologia in Francia e antropologia sociale in Gran Bretagna, si concentra sulla produzione di cultura delle comunità umane.'],
  acts=[(st(92),0),(st(94),1),(wt(96,'Al contrario')-0.2,2)], kw=['antropologia fisica','antropologia culturale','etnologia']),
 dict(title='Le specializzazioni tradizionali', t0=st(98)-0.3, t1=wt(102,'linguistica')-0.5,
  cards=['<b>Antropologia della parentela:</b> le relazioni familiari nelle diverse società.',
         '<b>Antropologia della religione:</b> la religiosità e le ritualità dei diversi gruppi umani.',
         '<b>Antropologia economica e politica:</b> le attività economiche e le forme politiche delle diverse società.'],
  acts=[(st(99),0),(wt(102,'religione')-0.3,1),(wt(102,'politica')-0.3,2)], kw=['parentela','religione','politica','economia']),
 dict(title='Le specializzazioni tradizionali', t0=wt(102,'linguistica')-0.5, t1=st(106)-0.3,
  cards=['<b>Antropologia linguistica:</b> il linguaggio e le relazioni tra lingua e cultura.',
         '<b>Paleoantropologia:</b> la vita degli antichi ominidi nella preistoria.'],
  acts=[(wt(102,'linguistica')-0.2,0),(st(103)-0.2,1)], kw=['linguistica','paleoantropologia','ominidi']),
 dict(title='I nuovi indirizzi del XXI secolo', t0=st(106)-0.3, t1=st(112)-0.3,
  cards=['<b>Nuovi indirizzi:</b> l\'antropologia del XXI secolo si è aperta a nuovi indirizzi per interpretare i passaggi dal locale al globale.',
         '<b>Antropologia urbana:</b> i processi culturali delle città.',
         '<b>Antropologia ambientale:</b> la relazione tra uomo e ambiente e lo sviluppo sostenibile.'],
  acts=[(st(106),0),(wt(109,'antropologia urbana')-0.2,1),(wt(111,'ambientale')-0.4,2)], kw=['globale','decolonizzazione','globalizzazione']),
 dict(title='I nuovi indirizzi del XXI secolo', t0=st(112)-0.3, t1=st(118)-0.3,
  cards=['<b>Antropologia medica:</b> la salute e la malattia, comprese le pandemie globali come il COVID-19 (la malattia da coronavirus).',
         '<b>Antropologia visiva:</b> lo studio dei media, del cinema e della fotografia.',
         '<b>Culture connesse:</b> le culture non sono entità fisse e isolate, ma scambiano e si ibridano.'],
  acts=[(st(112),0),(wt(112,'visiva')-0.3,1),(wt(114,'Rifiutando')-0.3,2)], kw=['antropologia medica','antropologia visiva','ibridazione']),
 dict(title='Diritti dei popoli indigeni', t0=st(118)-0.3, t1=en(122)+0.25,
  cards=['<b>Popoli indigeni:</b> la tutela dei loro diritti riguarda le conseguenze storiche della colonizzazione e dello sfruttamento.',
         '<b>Dichiarazione ONU del 2007:</b> ONU, cioè Organizzazione delle Nazioni Unite; sancisce il diritto all\'autodeterminazione di tutti i popoli.',
         '<b>Antropologia applicata:</b> analizza anche lo spopolamento dei borghi, la crisi demografica e l\'invecchiamento della popolazione.'],
  acts=[(st(118),0),(st(120),1),(st(121),2)], kw=['popoli indigeni','colonizzazione','ONU']),
]
SL['D4']=[
 dict(title='La definizione di cultura', t0=st(123)-0.15, t1=st(128)-0.4,
  cards=['<b>Un tempo</b> il termine «cultura» indicava l\'istruzione, il bagaglio di conoscenze di un singolo individuo.',
         '<b>Nel 1871</b> l\'antropologo britannico Edward Burnett Tylor formula la prima definizione scientifica ed estesa di cultura.',
         '<b>La cultura</b> comprende conoscenze, credenze, arte, morale, diritto, costume e qualsiasi altra capacità o abitudine acquisita dall\'uomo in quanto membro di una società.'],
  acts=[(st(123),0),(st(125),1),(wt(126,'La cultura')-0.2,2)], kw=['Tylor','1871','società']),
 dict(title='Non esistono popoli privi di cultura', t0=st(128)-0.4, t1=wt(131,'La cultura non è innata')-0.5,
  cards=['<b>Non esistono popoli privi di cultura:</b> tutto è cultura, anche la mitologia e le pitture rupestri.',
         '<b>Nel Novecento</b> Alfred Kroeber, Robert Lowie e Clyde Kluckhohn arricchiscono il dibattito.',
         '<b>Franz Boas e Bronisław Malinowski:</b> la cultura è un fenomeno specificamente umano e integrato, che permette l\'adattamento biologico e sociale all\'ambiente.'],
  acts=[(st(128),0),(wt(129,'Successivamente')-0.2,1),(st(130),2)], kw=['Kroeber','Boas','Malinowski']),
 dict(title='Come si trasmette la cultura', t0=wt(131,'La cultura non è innata')-0.5, t1=wt(135,'Infine')-0.4,
  cards=['<b>La cultura non è innata:</b> viene trasmessa e appresa attraverso precisi processi, che si dividono in tre direzioni.',
         '<b>Trasmissione verticale o discendente:</b> dai genitori ai figli, garantisce la continuità culturale tra le generazioni.',
         '<b>Trasmissione orizzontale:</b> tra coetanei, anche di culture diverse; si parla di acculturazione.'],
  acts=[(wt(131,'La cultura non è innata')-0.2,0),(wt(132,'La trasmissione verticale')-0.2,1),(wt(133,'La trasmissione orizzontale')-0.3,2)], kw=['trasmissione','acculturazione','generazioni']),
 dict(title='Il bisogno di cultura', t0=wt(135,'Infine')-0.4, t1=en(137)+0.25,
  cards=['<b>Trasmissione ascendente:</b> i giovani trasmettono nuove competenze, saperi o tecnologie agli adulti e agli anziani.',
         '<b>Il caso di Victor:</b> il fanciullo ritrovato alla fine del Settecento nei boschi francesi; la mancanza di interazione umana impedisce il corretto sviluppo di linguaggio, affettività e capacità cognitive.',
         '<b>Conclusione:</b> l\'essere umano ha assoluto bisogno della cultura e della socializzazione per svilupparsi appieno.'],
  acts=[(wt(135,'Infine')-0.2,0),(wt(136,'L\'esempio celebre')-0.3,1),(wt(137,'e quindi dimostra')-0.2,2)], kw=['Victor','socializzazione','linguaggio']),
]
SL['D5']=[
 dict(title='L\'antropologia sul campo', t0=wt(138,'In')-0.15, t1=st(145)-0.3,
  cards=['<b>Una disciplina di confine:</b> studia le relazioni umane basandosi sull\'esperienza diretta, concreta e soggettiva del ricercatore.',
         '<b>Relazioni senza manuale:</b> non esistono regole fisse per stringere legami, ma servono sensibilità, capacità di adattamento e fiducia reciproca.'],
  acts=[(wt(139,'Come evidenzia')-0.2,0),(st(142),1)], kw=['Marco Aime','osservazione','fiducia']),
 dict(title='Il posizionamento del ricercatore', t0=st(145)-0.3, t1=en(156)+0.3,
  cards=['<b>Il posizionamento:</b> l\'antropologo non è mai neutro, poiché elementi come il genere, l\'età e la nazionalità influenzano e possono favorire o ostacolare l\'accesso a una comunità.',
         '<b>L\'incontro con l\'altro:</b> può influenzare l\'accesso alle informazioni e il dialogo interculturale.',
         '<b>Ricerca possibile:</b> non può essere completamente neutrale, ma non è impossibile fare ricerca.'],
  acts=[(st(146),0),(st(153),1),(wt(154,'Però è il bello')-0.2,2)], kw=['posizionamento','genere','età','nazionalità']),
]
