# Contenuti della lezione 9 · Italia: dal Divisionismo al Futurismo (solo dal materiale del docente: slide, parlato, mappe, domande)
import json,re,unicodedata
TITOLO="Italia: dal Divisionismo al Futurismo"
ARG=["L'Italia del primo Novecento e il Divisionismo",
 "La nascita del Futurismo",
 "Umberto Boccioni e Giacomo Balla: il movimento nella pittura e nella scultura",
 "Il Secondo Futurismo e la Città Nuova di Antonio Sant'Elia"]
KICK=["Italia e Divisionismo","La nascita del Futurismo","Boccioni e Balla","Secondo Futurismo e Sant'Elia"]
IMG='/tmp/w/build/img/'
_T=json.load(open('/tmp/w/lav/trasc.json'));SEG=_T['segmenti'] if isinstance(_T,dict) else _T
def _n(w):
    w=unicodedata.normalize('NFD',w.lower());return ''.join(c for c in w if c.isalnum())
WORDS=[]
for g in SEG:
    cur=None
    for t,tok in g['parole']:
        if tok.startswith(' ') or cur is None:
            if cur:WORDS.append(cur)
            cur=[t,tok.strip()]
        else:cur[1]+=tok
    if cur:WORDS.append(cur)
def ft(phrase,near):
    """istante (s) della prima parola di `phrase`, cercata vicino a `near`"""
    ph=[_n(x) for x in phrase.split() if _n(x)];best=None
    for i,(t,w) in enumerate(WORDS):
        if abs(t-near)>25:continue
        if _n(w)==ph[0] and all(i+k<len(WORDS) and _n(WORDS[i+k][1])==ph[k] for k in range(len(ph))):
            if best is None or abs(t-near)<abs(best-near):best=t
    if best is None:raise SystemExit('ft non trovata: '+phrase+' @'+str(near))
    return best
def sg(i):return SEG[i]['inizio']
def se(i):return SEG[i]['fine']
# pezzi del docente: dai segmenti della trascrizione (prima e ultima parola)
PEZZI=[
 dict(id='T1',n=1,s0=15,s1=195,blocks=[
  ('cards',"Il contesto storico dell'Italia",['Primo Novecento','Modernità e arretratezza','Triangolo industriale'],[
    (sg(15),"Presentiamo il contesto storico sociale dell'Italia del primo Novecento, tra modernità e arretratezza."),
    (sg(16),"L'Italia si è unita cinquant'anni prima: è veramente molto recente."),
    (sg(19),"All'inizio del ventesimo secolo l'Italia viveva una profonda frattura interna, con una spinta verso la modernizzazione industriale e vistose sacche di arretratezza economica.")]),
  ('cards',"Il triangolo industriale",['Milano','Torino','Genova','Flussi migratori'],[
    (sg(22),"Nel Settentrione si consolidò il cosiddetto triangolo industriale, formato da Milano, Torino e Genova."),
    (sg(24),"Per ciascuna città un grande gruppo industriale: a Milano la Pirelli, a Torino la Fiat, a Genova l'Ansaldo."),
    (sg(27),"Questa crescita portò a massicci flussi migratori dal Sud e dalle campagne verso il Nord, che stravolsero il contesto etnico e sociale della penisola.")]),
  ('cards',"Tensioni sociali e città simbolo",['Proletariato industriale','Condizioni di lavoro','Roma'],[
    (sg(30),"I flussi migratori provocarono forti tensioni sociali e la nascita del moderno proletariato industriale."),
    (sg(32),"Tutto questo è accompagnato da condizioni di lavoro durissime."),
    (sg(43),"Ci sono città simbolo, fulcro del cambiamento."),
    (sg(44),"Abbiamo parlato di Milano e di Torino dal punto di vista industriale, ma non dimentichiamoci Roma."),
    (sg(45),"Roma avrà un ruolo fondamentale con l'edificazione della nuova Roma durante il ventennio fascista, ma non è una città industriale."),
    (sg(51),"Roma è ancora una piccola capitale rispetto a Napoli, che all'atto dell'unità d'Italia era la città più popolosa d'Italia.")]),
  ('cards',"Roma, la capitale che cresce",['Roma','Sindaco Nathan','Vittoriano','Altare della Patria'],[
    (sg(57),"Sotto il sindaco Nathan si assiste a una grande crescita frenetica, con una nuova politica urbanistica: quartieri popolari e interventi monumentali."),
    (sg(58),"Il Vittoriano, l'Altare della Patria, è il simbolo di tutto questo: si comincia a costruirlo dal 1878, dalla morte di Vittorio Emanuele II."),
    (sg(62),"Diventerà un luogo simbolico del primo Novecento, sia per la guerra sia per il fascismo."),
    (sg(64),"Una politica urbanistica di nuovo corso: è il tentativo che si sperimenta su Roma.")]),
  ('cards',"Il Divisionismo",['Divisionismo','Ultima stagione pittorica dell\'Ottocento','Neoimpressionismo'],[
    (sg(69),"Che cos'è il Divisionismo? È un movimento artistico che rappresentò l'ultima grande stagione pittorica dell'Ottocento."),
    (sg(72),"È l'avanguardia, cioè l'inizio di un nuovo discorso, e l'avamposto della modernità del nuovo secolo: nuovi linguaggi."),
    (sg(74),"In Italia non c'è un vero e proprio movimento impressionista, neanche postimpressionista: coloro che aderiscono a questa scuola vanno in Francia."),
    (sg(75),"Però c'è il movimento Liberty, soprattutto in architettura."),
    (sg(80),"Pur derivando dal neoimpressionismo francese, il Divisionismo si sviluppa in Italia con caratteristiche autonome e forti implicazioni simboliche e sociali."),
    (sg(82),"La tecnica divisionista si fondava sulla scomposizione dei colori: i pittori non mischiavano i pigmenti sulla tavolozza.")]),
  ('cards',"La tecnica divisionista",['Filamenti o punti','Contrasto simultaneo','Macchiaioli'],[
    (sg(89),"Li applicavano direttamente sulla tela, sotto forma di filamenti o piccoli punti accostati."),
    (sg(93),"Questo metodo sfruttava il principio del contrasto simultaneo."),
    (sg(94),"Era l'occhio dello spettatore, a distanza, a ricomporre visivamente i colori che erano divisi, con una luminosità notevolmente accresciuta.")]),
  ('cards',"I maestri del Divisionismo",['Angelo Morbelli','Pellizza da Volpedo','Quarto Stato'],[
    (sg(96),"Tra i massimi esponenti si distinsero Angelo Morbelli, legato al tema della vecchiaia e della solitudine, e Giuseppe Pellizza da Volpedo."),
    (sg(97),"Pellizza da Volpedo legò l'arte all'impegno sociale e all'epica dei lavoratori."),
    (sg(100),"Il Quarto Stato è il proletariato agricolo e urbano, industriale, che cerca di emergere come forza sociale.")]),
  ('img',"Pellizza da Volpedo: due tele",['Pellizza da Volpedo','Lo specchio della vita','Il Quarto Stato'],[
    (sg(103),'pellizza2',"Giuseppe Pellizza da Volpedo, Lo specchio della vita (1895-98) e Il Quarto Stato (1898-1901)"),
    (sg(116),'specchio',"Giuseppe Pellizza da Volpedo, Lo specchio della vita, 1895-98, Torino, Galleria civica d'arte moderna e contemporanea")]),
  ('cards',"Lo specchio della vita",['Pittura dal vero','Natura allegorica','Il Curone','Luce diffusa'],[
    (sg(121),"Quest'opera testimonia l'interesse dell'artista per la pittura dal vero, unito a profonde implicazioni simboliche."),
    (sg(125),"Pellizza da Volpedo abbandona la crudezza del realismo per approdare a una natura trasfigurata e allegorica."),
    (sg(127),"Il dipinto mostra una fiumana di pecore che avanza lungo l'argine di un fiume, il Curone, in un paesaggio collinare piemontese dominato da una luce diffusa e serena."),
    (sg(131),"La composizione è scandita da un andamento sinuoso a S, che infonde un ritmo calmo e ciclico alla scena."),
    (sg(134),"Con la stesura divisionista dei colori si ottiene una luminosità intensa, che esalta la purezza dell'ambiente naturale.")]),
  ('img',"Il Quarto Stato",['Il Quarto Stato','1901','Epica sociale'],[
    (sg(144),'quartostato',"Giuseppe Pellizza da Volpedo, Il Quarto Stato, 1898-1901, Milano, Museo del Novecento")]),
  ('cards',"Il Quarto Stato",['Rivendicazioni operaie','Folla di lavoratori','Tre figure chiave'],[
    (sg(145),"Il Quarto Stato rappresenta l'assoluto capolavoro dell'epica sociale divisionista: è l'icona stessa delle rivendicazioni operaie in Italia."),
    (sg(149),"Il dipinto monumentale raffigura una folla di lavoratori e braccianti in sciopero che avanza compatta e fiera verso lo spettatore, uscendo dall'oscurità dello sfondo per andare incontro alla luce del sole, simbolo di riscatto e di progresso."),
    (sg(157),"Al centro della composizione avanzano tre figure chiave: due uomini dall'espressione determinata e una donna con un bambino in braccio, che cammina a piedi scalzi."),
    (ft("la tecnica pittorica",sg(163)),"Un tessuto fittissimo di piccoli punti, linee e trattini sovrapposti, in tonalità calde, gialli, ocra, rossi e bruni, conferisce solidità monumentale ai corpi e una vibrazione luminosa straordinaria a tutta la scena.")]),
  ('img',"Giacomo Balla: La giornata dell'operaio",['Giacomo Balla','Trittico','Via Veneto','Roma'],[
    (sg(168),'giornata',"Giacomo Balla, La giornata dell'operaio (lavorano, mangiano, ritornano), 1904, collezione privata")]),
  ('cards',"La giornata dell'operaio",['Trittico','Cantiere','Divisionismo','Anticipa il Futurismo'],[
    (sg(170),"Fa parte del titolo, per volontà dell'artista: lavorano, mangiano, ritornano."),
    (sg(172),"È la giornata dell'operaio, la giornata del muratore, del carpentiere."),
    (sg(173),"A sinistra c'è il cantiere di costruzione, a destra il cantiere quasi finito: due momenti della costruzione."),
    (sg(175),"Questo dipinto anticipa per certi aspetti il Futurismo, ma come tecnica pittorica siamo ancora nel Divisionismo."),
    (sg(176),"Segna l'esordio divisionista di Giacomo Balla a Roma e mostra una spiccata modernità sia nel tema sia nella struttura compositiva."),
    (sg(178),"L'opera è concepita come un trittico, a disposizione tripartita, racchiuso in una cornice dipinta dal pittore stesso, a finti mattoni."),
    (sg(180),"Balla raffigura lo svolgersi della giornata di un gruppo di operai muratori, impegnati nella costruzione di una palazzina signorile in via Veneto, a ridosso di Villa Borghese.")]),
  ('img',"Giacomo Balla: La giornata dell'operaio",['Giacomo Balla','Trittico','Via Veneto'],[
    (sg(181),'giornata',"Giacomo Balla, La giornata dell'operaio, 1904")]),
  ('cards',"I tre pannelli del trittico",['Mattina','Pausa pranzo','Crepuscolo','Lampioni'],[
    (sg(187),"Nei due pannelli di sinistra sovrapposti vediamo gli operai al lavoro sulle impalcature la mattina, in alto, e la pausa pranzo nel tardo pomeriggio, in basso."),
    (sg(190),"Il pannello di destra, a tutta altezza, mostra la facciata del palazzo al crepuscolo, quando il lavoro è terminato."),
    (sg(192),"Gli operai fanno ritorno a casa nell'oscurità."),
    (ft("giocando sul forte contrasto",sg(193)),"Il quadro registra, privo di retorica, il ritmo ripetitivo e alienante della vita urbana moderna, giocando sul forte contrasto tra la luce naturale del giorno, che svanisce, e la luce artificiale dei lampioni.")]),
 ]),
 dict(id='T2',n=2,s0=197,s1=249,blocks=[
  ('cards',"Il Futurismo: la nascita dell'avanguardia",['Futurismo','Marinetti','Le Figaro','1909'],[
    (sg(197),"Dobbiamo parlare di Futurismo, la nascita dell'avanguardia italiana."),
    (sg(201),"È un movimento in realtà culturale, letterario prima che pittorico, scultorio o architettonico."),
    (sg(203),"Fu fondato nel 1909 con la pubblicazione del Manifesto del Futurismo di Filippo Tommaso Marinetti sulla rivista parigina Le Figaro."),
    (sg(205),"Il Futurismo è stato il primo vero movimento d'avanguardia italiano di risonanza internazionale."),
    (sg(212),"È un movimento culturale, ma diventa anche artistico."),
    (sg(213),"Si impose come un movimento provocatorio e antipassatista: vogliamo distruggere l'Italia dei mandolinieri, dei professori, dei bibliotecari.")]),
  ('cards',"Un'avanguardia di rottura",['Antipassatismo','Velocità','Macchine','Metropoli'],[
    (ft("noi magnificiamo la velocità",sg(213)),"Noi magnifichiamo la velocità dell'automobile, la velocità del futuro: non quelli lenti che studiano, ma quelli veloci che agiscono."),
    (sg(216),"Provocatorio, antipassatista e globale, intenzionato a distruggere il culto della tradizione museale."),
    (sg(219),"Una novità per celebrare la nuova civiltà delle macchine, della metropoli che cresce e della velocità, molto diverso dall'espressionismo, che ne rimane nauseato."),
    (sg(221),"Il Futurismo li esalta, anzi li utilizza.")]),
  ('cards',"Le innovazioni futuriste",['Parole in libertà','Intonarumori','Luigi Russolo','Dinamismo plastico'],[
    (sg(223),"I futuristi estesero la loro rivoluzione ad ogni campo culturale."),
    (sg(224),"Dalla letteratura, con le parole in libertà e la poesia visiva di Marinetti, alla musica, con gli intonarumori e la teoria del rumore di Luigi Russolo, fino alle arti figurative e all'architettura."),
    (sg(226),"Con manifesti firmati da Boccioni, Carrà, Russolo, Balla e Severini, la pittura e la scultura futuriste abolirono la prospettiva tradizionale per focalizzarsi sul dinamismo plastico, sulla simultaneità della percezione e sulla compenetrazione dei piani nello spazio."),
    (sg(230),"Le parole in libertà: Zang Tumb Tumb.")]),
  ('img',"Luigi Russolo: Automobile in corsa",['Luigi Russolo','Automobile in corsa','Linee forza'],[
    (sg(233),'russolo',"Luigi Russolo, Automobile in corsa, 1912, Parigi, Centre Georges Pompidou")]),
  ('cards',"Automobile in corsa",['Linee forza','Velocità meccanica','Colori accesi'],[
    (sg(245),"Le linee forza frammentano lo spazio visivo e simulano la resistenza aerodinamica dell'aria, restituendo allo spettatore la sensazione fisica dello sfrecciare del mezzo nello spazio."),
    (sg(248),"I colori accesi e contrastanti accentuano la violenza cinetica del movimento.")]),
 ]),
 dict(id='T3',n=3,s0=250,s1=381,blocks=[
  ('cards',"Umberto Boccioni",['Umberto Boccioni','La città che sale','1910-1911'],[
    (sg(250),"Umberto Boccioni è un altro grande artista futurista."),
    (sg(255),"La città che sale, del 1910-1911, è considerato il primo grande capolavoro della pittura futurista.")]),
  ('img',"Boccioni: La città che sale",['La città che sale','Cavallo rosso','Cantieri'],[
    (sg(256),'citta',"Umberto Boccioni, La città che sale, 1910-11, New York, Museum of Modern Art")]),
  ('cards',"La città che sale",['Cavallo rosso','Operai','Cantiere','Divisionismo'],[
    (sg(266),"La scena è ambientata in un cantiere edile: sullo sfondo si intravedono le impalcature dei palazzi in costruzione, ciminiere e anche un tram."),
    (sg(270),"L'assoluto protagonista è un gigantesco cavallo rosso che si impenna furiosamente."),
    (sg(272),"Il cavallo trascina con sé degli operai che tentano faticosamente di trattenerlo."),
    (sg(274),"Il mondo del passato e del futuro si incontrano e spesso si scontrano: il cavallo diventa un'allegoria della forza vitale e inarrestabile della modernità e del progresso tecnologico."),
    (sg(277),"Boccioni utilizza una tecnica ancora legata al Divisionismo, ma fortemente accelerata dal dinamismo: come tecnica siamo ancora nel Divisionismo, come contenuto siamo ormai al Futurismo."),
    (sg(280),"Le pennellate sono lunghi filamenti di colore puro e vibrante, applicati in diagonali che creano un vortice cinetico.")]),
  ('img',"Boccioni: Stati d'animo, prima versione",["Stati d'animo",'Gli addii','Quelli che vanno','Quelli che restano'],[
    (sg(283),'stati1',"Umberto Boccioni, Stati d'animo, prima versione, 1911: Gli addii, Quelli che vanno, Quelli che restano")]),
  ('cards',"Il ciclo Stati d'animo",['Viaggio e distacco','Stazione ferroviaria','Sei dipinti'],[
    (sg(290),"Questo celebre ciclo costituisce un punto di svolta fondamentale nella ricerca di Boccioni: sono sei quadri, noi ne analizziamo tre."),
    (sg(291),"Analizza le risonanze psicologiche ed emotive legate al tema del viaggio e del distacco presso una stazione ferroviaria."),
    (sg(294),"Il ciclo comprende tre soggetti, sviluppati ciascuno in due versioni successive, per un totale di sei dipinti.")]),
  ('img',"Gli addii · prima versione",["Stati d'animo",'Gli addii','Linee ondulate'],[
    (sg(296),'addii1',"Umberto Boccioni, Stati d'animo. Gli addii (I versione), 1911, Milano, Museo del Novecento")]),
  ('img',"Quelli che vanno · prima versione",["Stati d'animo",'Quelli che vanno','Velocità del treno'],[
    (sg(302),'vanno1',"Umberto Boccioni, Stati d'animo. Quelli che vanno (I versione), 1911, Milano, Museo del Novecento")]),
  ('img',"Quelli che restano · prima versione",["Stati d'animo",'Quelli che restano','Malinconia'],[
    (sg(310),'restano1',"Umberto Boccioni, Stati d'animo. Quelli che restano (I versione), 1911, Milano, Museo del Novecento")]),
  ('cards',"Le seconde versioni",["Stati d'animo",'Seconda versione','Cubismo'],[
    (sg(319),"Le seconde versioni sono un'altra versione dello stesso contenuto, dello stesso concetto: in questa lezione ci siamo concentrati sulle prime versioni.")]),
  ('img',"Gli addii · seconda versione",["Stati d'animo",'Gli addii','Locomotiva 6943','Cubismo'],[
    (sg(322),'addii2',"Umberto Boccioni, Stati d'animo. Gli addii (II versione), 1911, New York, Museum of Modern Art")]),
  ('img',"Quelli che vanno · seconda versione",["Stati d'animo",'Quelli che vanno','Scomposizione cubista'],[
    (sg(328),'vanno2',"Umberto Boccioni, Stati d'animo. Quelli che vanno (II versione), 1911, New York, Museum of Modern Art")]),
  ('img',"Quelli che restano · seconda versione",["Stati d'animo",'Quelli che restano','Gamma cromatica fredda'],[
    (sg(332),'restano2',"Umberto Boccioni, Stati d'animo. Quelli che restano (II versione), 1911, New York, Museum of Modern Art")]),
  ('cards',"La scultura di Boccioni",['Scultura futurista','Materia','Forme uniche','Bottiglia nello spazio'],[
    (sg(338),"La scultura di Boccioni: voi capite che è un artista futurista di una certa caratura, di un certo impatto."),
    (sg(340),"Analizziamo la slide e poi passiamo alle opere: Materia, Forme uniche della continuità nello spazio e Sviluppo di una bottiglia nello spazio.")]),
  ('img',"Boccioni: Materia",['Materia','1912','Una madre che abbraccia il mondo'],[
    (sg(347),'materia',"Umberto Boccioni, Materia, 1912, Venezia, Collezione Peggy Guggenheim")]),
  ('cards',"Materia (1912)",['Compenetrazione dei piani','Madre dell\'artista','Mani gigantesche'],[
    (sg(348),"Opera monumentale, esposta originariamente con il titolo Una madre che abbraccia il mondo, rappresenta il vertice della scomposizione pittorica boccioniana."),
    (sg(352),"Il soggetto centrale è la madre dell'artista, colta in una posa seduta sul balcone della sua casa a Milano."),
    (sg(353),"L'elemento più dirompente è costituito dalle mani gigantesche della donna, incrociate in grembo, che fungono da perno volumetrico dell'intera composizione."),
    (sg(355),"Il corpo della madre non è isolato dall'ambiente, ma viene letteralmente trafitto e attraversato dalle strutture architettoniche circostanti: le ringhiere del balcone, i tetti delle case, la luce che penetra dall'esterno."),
    (sg(358),"L'opera genera un movimento espansivo e a spirale, che trasforma la figura materna in una forza generatrice universale.")]),
  ('img',"Boccioni: Forme uniche della continuità nello spazio",['Forme uniche','1913','Scultura in bronzo','Dinamismo plastico'],[
    (sg(360),'forme',"Umberto Boccioni, Forme uniche della continuità nello spazio, 1913, bronzo, Milano, Museo del Novecento")]),
  ('cards',"Forme uniche della continuità nello spazio",['Apice della scultura futurista','Camminata vigorosa','Linee forza'],[
    (sg(369),"Rappresenta l'apice della scultura futurista e della ricerca sul dinamismo plastico tridimensionale."),
    (sg(373),"Rompendo con la tradizione della statuaria monumentale, chiusa e statica, Boccioni modella una figura antropomorfa colta nel momento di una camminata vigorosa in avanti."),
    (sg(378),"Il corpo non ha contorni netti: muscoli e arti si fondono con lo spazio esterno attraverso superfici concave e convesse, scanalature fluide e profili aerodinamici."),
    (ft("la scultura visualizza",sg(379)),"La scultura visualizza non il corpo in movimento, bensì il movimento stesso del corpo nello spazio."),
    (sg(381),"Crea una sequenza continua di linee forza, tese e scattanti, che proiettano la figura verso il futuro.")]),
 ]),
 dict(id='T3b',n=3,s0=382,s1=434,blocks=[
  ('cards',"Giacomo Balla",['Giacomo Balla','Cronofotografia','Futurismo'],[
    (sg(383),"Giacomo Balla si dedica alla pittura: è un futurista e viene dal Divisionismo."),
    (sg(386),"Come vedete anche in slide, è poi influenzato dalla cronofotografia: frammenta i corpi per dipingere il loro movimento, e quindi siamo nel Futurismo.")]),
  ('img',"Balla: Bambina che corre sul balcone",['Bambina che corre sul balcone','1912','Cronofotografia'],[
    (sg(389),'bambina',"Giacomo Balla, Bambina che corre sul balcone, 1912, Milano, Museo del Novecento")]),
  ('cards',"Bambina che corre sul balcone",['Scomposizione del movimento','Fotodinamismo','Figlia della luce','Divisionismo'],[
    (sg(398),"In quest'opera fondamentale, molto diversa da quelle di Boccioni, il concetto non è diverso: è la velocità futurista, la scomposizione analitica del movimento."),
    (sg(403),"Il dipinto documenta il passaggio dell'artista verso il Futurismo."),
    (sg(407),"Come se cercasse di rappresentare le diverse scene di un film, fotogramma per fotogramma, della stessa figura che si muove."),
    (sg(410),"È evidentemente una bambina vestita da donna: ha una veste lunga, stivaletti con il tacco e capelli tendenti a trasformarsi in una treccia."),
    (sg(416),"Questa bambina che corre lungo il balcone di casa viene frazionata in una sequenza di fotogrammi successivi sovrapposti, come in un film."),
    (sg(418),"Lo spazio e il tempo si fondono: i piedi, le gambe, la treccia e il vestito della bambina si moltiplicano lungo la tela in una fitta griglia geometrica formata da piccoli tasselli isolati di colore puro, accostati secondo la tecnica divisionista."),
    (sg(427),"Come vedete, non sono cinquanta bambine: è la stessa che cammina e dà il senso del movimento."),
    (sg(428),"È divisionista, ma come riferimento è futurista."),
    (sg(431),"Questa scomposizione, con più frammenti fusi insieme, annulla l'integrità della figura umana per restituire l'effetto puramente ottico e dinamico dello spostamento simultaneo nello spazio.")]),
 ]),
 dict(id='T4',n=4,s0=435,s1=511,blocks=[
  ('cards',"Gli altri protagonisti",['Carlo Carrà','Gino Severini','Gerardo Dottori','Antonio Sant\'Elia'],[
    (sg(435),"Gli altri protagonisti e il Secondo Futurismo: non sono minori, ma Boccioni e Balla sono fondamentali, soprattutto a livello scolastico."),
    (sg(439),"Abbiamo Carlo Carrà e Gino Severini; ce ne sono anche altri, come Gerardo Dottori e Antonio Sant'Elia, che si occupa più che altro di architettura.")]),
  ('cards',"Il Secondo Futurismo",['Secondo Futurismo','Ricostruzione futurista','Depero','Aeropittura'],[
    (sg(449),"Dopo la tragica parentesi della prima guerra mondiale, che è costata la vita a protagonisti come Boccioni e lo stesso Sant'Elia, il movimento futurista si riorganizzò entrando nella fase del cosiddetto Secondo Futurismo."),
    (sg(452),"Nel 1915 Giacomo Balla e Fortunato Depero firmarono il manifesto della Ricostruzione futurista dell'universo, proponendo l'estensione dell'estetica futurista ad ogni aspetto della vita quotidiana, dall'arredamento ai giocattoli, dalla moda alla pubblicità commerciale."),
    (sg(455),"Celeberrimo l'operato poliedrico di Depero con il marchio Campari."),
    (sg(457),"Si affermò anche l'Aeropittura, una declinazione pittorica che esaltava il volo aerodinamico e le vedute vertiginose dall'alto, di cui Gerardo Dottori fu uno dei massimi interpreti."),
    (sg(459),"Balla continua proponendo un altro Futurismo, il Secondo Futurismo: il primo nucleo è quello fondamentale che abbiamo analizzato, poi c'è un altro modo di fare Futurismo.")]),
  ('img',"Gerardo Dottori: La corsa",['Aeropittura','Gerardo Dottori','Trittico della velocità'],[
    (sg(462),'dottori',"Gerardo Dottori, La corsa, pannello centrale del Trittico della velocità, 1925-27, Perugia, Museo civico di Palazzo della Penna")]),
  ('cards',"La corsa (1925-1927)",['Aeropittura','Veduta dall\'alto','Umbria','Cerchi concentrici'],[
    (sg(469),"Questo dipinto costituisce il pannello centrale del celebre Trittico della velocità e incarna perfettamente i principi dell'Aeropittura futurista."),
    (sg(471),"Dottori rappresenta lo sfrecciare di auto da corsa all'interno di un circuito, in un paesaggio collinare ambientato in Umbria."),
    (sg(472),"La veduta non è convenzionale: l'angolo di osservazione è fortemente rialzato, simulando lo sguardo di un pilota d'aereo più che di uno spettatore della corsa."),
    (sg(474),"L'opera si basa sulla fusione geometrica tra elementi naturalistici, le colline e gli alberi, e vettori dinamici artificiali."),
    (sg(476),"Le curve delle colline si espandono e si rifrangono in cerchi concentrici e forme ogivali, riflettendo lo spostamento d'aria e il dinamismo cosmico generato dalla velocità dei mezzi da corsa."),
    (sg(478),"I colori accesi e le geometrie scomposte evocano il rombo dei motori e la simultaneità delle impressioni visive tipiche del Secondo Futurismo.")]),
  ('cards',"Antonio Sant'Elia e la Città Nuova",["Antonio Sant'Elia",'Città Nuova','Manifesto 1914','Cemento, ferro e vetro'],[
    (sg(482),"Entriamo in Antonio Sant'Elia e nel concetto di Città Nuova: voleva rendere futuristica l'architettura, ma morirà nel contesto della prima guerra mondiale."),
    (sg(483),"Sant'Elia getta le basi per una rivoluzione totale dello spazio urbano attraverso il Manifesto dell'architettura futurista, del 1914, immaginando città fondate sull'uso del cemento armato, del ferro e del vetro.")]),
  ('img',"Sant'Elia: Studio per la Città Nuova",["Antonio Sant'Elia",'Città Nuova','1914'],[
    (ft('partiamo proprio da questa',sg(487)),'santelia',"Antonio Sant'Elia, Studio per la Città Nuova, 1914")]),
  ('cards',"Studio per la Città Nuova (1914)",['Palazzi a gradinate','Ascensori esterni','Passerelle pedonali','Ferro e vetro'],[
    (sg(489),"Sant'Elia rifiuta categoricamente le decorazioni storiciste e lo stile Liberty: sa di Ottocento, sa di vecchio, dobbiamo andare oltre."),
    (sg(490),"Siamo futuristi: dobbiamo pensare al futuro, al vetro, ad architetture enormi che si innalzano come i grattacieli degli Stati Uniti, a metà tra muratura e vetro."),
    (sg(493),"Sant'Elia propone l'immagine di una metropoli immensa, ipertecnologica e funzionale."),
    (sg(495),"Lo studio raffigura imponenti palazzi d'abitazione a gradinate, concepiti come enormi macchine viventi."),
    (sg(496),"La mobilità e i flussi di trasporto sono integrati nelle strutture architettoniche: la facciata è attraversata da linee verticali tese, che accolgono ascensori esterni trasparenti in ferro e vetro."),
    (sg(498),"Ai piedi degli edifici si snodano strade e passerelle pedonali sovrapposte su più livelli."),
    (sg(499),"Queste passerelle sono pensate per gestire il traffico tumultuoso della vita moderna."),
    (sg(502),"In basso ci sono le strade, con veicoli che sfrecciano a tutta velocità in una città che vuole essere, ma non è ancora, una città nuova."),
    (sg(504),"È considerata a tutti gli effetti un'avanguardia italiana, perché nasce proprio in Italia, e avrà un'eco nel resto del mondo."),
    (sg(509),"È un'avanguardia: sa di futuro, di velocità, di dinamismo, di rottura, e soprattutto di superamento del Liberty."),
    (sg(511),"Per certi aspetti vincerà il Futurismo, perché le architetture, più che le sculture e le pitture, si sposteranno sempre più verso il mondo urbano, piuttosto che verso lo stile floreale.")]),
 ]),
]
# introduzione del docente sulla copertina (max 3 minuti)
INTRO=(0,14)
# Approfondimenti: (frase della voce, punto, immagine, didascalia)
APPROF={
 'A1':("Il Quarto Stato, di Pellizza da Volpedo",[
   (0,"Il Quarto Stato è l'icona delle rivendicazioni operaie in Italia",'quartostato',"Pellizza da Volpedo, Il Quarto Stato, 1901"),
   (1,"Una folla di lavoratori in sciopero avanza compatta verso la luce",'quartostato',"Pellizza da Volpedo, Il Quarto Stato, 1901"),
   (2,"Al centro, tre figure: due uomini e una donna con un bambino in braccio",'quartostato',"Pellizza da Volpedo, Il Quarto Stato, 1901"),
   (3,"La tecnica è divisionista: un tessuto fittissimo di filamenti di colore",'quartostato',"Pellizza da Volpedo, Il Quarto Stato, 1901"),
   (4,"Tonalità calde: gialli, ocra, rossi e bruni",'quartostato',"Pellizza da Volpedo, Il Quarto Stato, 1901")]),
 'A2':("Il Manifesto del Futurismo",[
   (0,"1909: Marinetti pubblica il Manifesto del Futurismo su Le Figaro",None,None),
   (1,"Il primo movimento d'avanguardia italiano di risonanza internazionale",None,None),
   (2,"Esalta la velocità, la macchina e la modernità urbana",'russolo',"Luigi Russolo, Automobile in corsa, 1912"),
   (3,"Le parole in libertà distruggono la sintassi tradizionale",'russolo',"Luigi Russolo, Automobile in corsa, 1912"),
   (4,"Con Luigi Russolo la musica accoglie i suoni della città",'russolo',"Luigi Russolo, Automobile in corsa, 1912")]),
 'A3':("Forme uniche della continuità nello spazio",[
   (0,"1913: l'apice della scultura futurista",'forme',"Umberto Boccioni, Forme uniche della continuità nello spazio, 1913"),
   (1,"Rompe con la statuaria monumentale, chiusa e statica",'forme',"Umberto Boccioni, Forme uniche della continuità nello spazio, 1913"),
   (2,"Il corpo non ha contorni netti: si fonde con lo spazio",'forme',"Umberto Boccioni, Forme uniche della continuità nello spazio, 1913"),
   (3,"Non il corpo in movimento, ma il movimento stesso nello spazio",'forme',"Umberto Boccioni, Forme uniche della continuità nello spazio, 1913")]),
 'A3B':("Balla: Bambina che corre sul balcone",[
   (0,"Influenzato dalla cronofotografia, Balla frammenta i corpi",'bambina',"Giacomo Balla, Bambina che corre sul balcone, 1912"),
   (1,"La bambina è una sequenza di fotogrammi sovrapposti, come in un film",'bambina',"Giacomo Balla, Bambina che corre sul balcone, 1912"),
   (2,"Una fitta griglia geometrica di tasselli di colore puro",'bambina',"Giacomo Balla, Bambina che corre sul balcone, 1912"),
   (3,"Non sono cinquanta bambine: è la stessa che cammina",'bambina',"Giacomo Balla, Bambina che corre sul balcone, 1912"),
   (4,"Divisionista per la tecnica, futurista per il contenuto",'bambina',"Giacomo Balla, Bambina che corre sul balcone, 1912")]),
 'A4':("La Città Nuova di Antonio Sant'Elia",[
   (0,"1914: il manifesto dell'architettura futurista rifiuta Liberty e decorazioni",'santelia',"Antonio Sant'Elia, Studio per la Città Nuova, 1914"),
   (1,"Una metropoli immensa, ipertecnologica e funzionale",'santelia',"Antonio Sant'Elia, Studio per la Città Nuova, 1914"),
   (2,"Ascensori esterni in ferro e vetro, passerelle su più livelli",'santelia',"Antonio Sant'Elia, Studio per la Città Nuova, 1914"),
   (3,"Cemento armato, ferro e vetro: i materiali della modernità",'santelia',"Antonio Sant'Elia, Studio per la Città Nuova, 1914")]),
}
APPR_VOCE={'A1':'APPROF_1','A2':'APPROF_2','A3':'APPROF_3','A3B':'APPROF_3B','A4':'APPROF_4'}
PILL={
 1:["Nel Nord industriale cresce il triangolo di Milano, Torino e Genova.","Resta un grave divario economico tra Nord e Sud, con forti flussi migratori.","Il Divisionismo accosta colori puri in filamenti o punti, senza mescolarli sulla tavolozza.","I colori si ricompongono nell'occhio di chi guarda e la luminosità aumenta.","Pellizza da Volpedo dipinge Il Quarto Stato; Balla dipinge La giornata dell'operaio."],
 2:["Il Futurismo nasce nel 1909, con il Manifesto di Marinetti su Le Figaro.","Esalta la velocità, la macchina e la modernità urbana.","Rifiuta la tradizione accademica, i musei e il sentimentalismo romantico.","Con le parole in libertà Marinetti distrugge la sintassi tradizionale.","Con L'arte dei rumori, Luigi Russolo porta nella musica i suoni della città."],
 3:["Boccioni è il principale teorico e artista delle arti visive del Futurismo.","La città che sale è il primo capolavoro futurista: un vortice di operai e cavalli.","Stati d'animo: Gli addii, Quelli che vanno, Quelli che restano.","In Forme uniche della continuità nello spazio il corpo si fonde con lo spazio.","Balla scompone il movimento della Bambina che corre sul balcone come una sequenza di fotogrammi."],
 4:["Dopo la prima guerra mondiale il Futurismo si riorganizza: è il Secondo Futurismo.","Balla e Depero firmano la Ricostruzione futurista dell'universo.","L'estetica futurista si estende a tutta la vita quotidiana, dall'arredamento alla moda.","L'Aeropittura esalta il volo e le vedute dall'alto: il massimo interprete è Gerardo Dottori.","Sant'Elia immagina la Città Nuova, in cemento armato, ferro e vetro."]}
GLOSS=[("Divisionismo","Tecnica che accosta colori puri in filamenti o punti, senza mescolarli sulla tavolozza."),
 ("Contrasto simultaneo","È l'occhio dello spettatore, a distanza, a ricomporre i colori."),
 ("Avanguardia","Movimento di rottura, che apre un nuovo discorso e nuovi linguaggi."),
 ("Manifesto","Il testo con cui un movimento presenta le sue idee."),
 ("Parole in libertà","La sintassi tradizionale è distrutta, con tipografia libera e onomatopee."),
 ("Intonarumori","Gli strumenti di Luigi Russolo, per portare nella musica i suoni della città."),
 ("Linee forza","Linee che rappresentano l'energia e la direzione del movimento nello spazio."),
 ("Dinamismo plastico","Il movimento reso nelle forme dipinte e scolpite."),
 ("Cronofotografia","Studio scientifico del movimento in fotogrammi successivi."),
 ("Aeropittura","Pittura futurista che esalta il volo e le vedute dall'alto."),
 ("Città Nuova","Il progetto di Sant'Elia di una metropoli moderna, come un immenso cantiere mobile e dinamico.")]
COMPITI=["Che cos'è il Divisionismo italiano, su quale principio ottico si basa la sua tecnica pittorica e in che modo gli artisti di questa corrente uniscono la ricerca sulla luce all'impegno sociale?",
 "Quali sono i valori chiave e gli obiettivi di rottura espressi da Filippo Tommaso Marinetti nel Manifesto del Futurismo del 1909 e attraverso quali innovazioni questo movimento trasforma la letteratura, la musica e le arti visive?",
 "In che modo Umberto Boccioni e Giacomo Balla interpretano in modo diverso la resa artistica del movimento, della velocità e dello spazio nelle loro opere pittoriche e scultoree?",
 "Quali caratteristiche contraddistinguono le sperimentazioni del Secondo Futurismo (con particolare riferimento a Fortunato Depero e all'Aeropittura) e la visione architettonica della Città Nuova elaborata da Antonio Sant'Elia?"]

QUIZ={
'Q1':[("Quale forma geometrica è al centro della crescita industriale del Nord Italia?",["Il triangolo industriale","Il quadrato commerciale","Il cerchio agricolo","La linea costiera"]),
("Che cos'è il contrasto simultaneo?",["Due colori complementari affiancati che si esaltano a vicenda","Un colore mescolato che si spegne","Un disegno senza colore","Una pennellata unica e uniforme"]),
("Come i divisionisti applicano i colori sulla tela?",["Direttamente, in piccoli tocchi o filamenti","Mescolandoli sulla tavolozza","Solo in bianco e nero","Con una vernice trasparente"]),
("Chi dipinge «Il Quarto Stato»?",["Giuseppe Pellizza da Volpedo","Giovanni Segantini","Georges Seurat","Umberto Boccioni"]),
("Chi dipinge «La giornata dell'operaio»?",["Giacomo Balla","Carlo Carrà","Gino Severini","Luigi Russolo"])],
'Q2':[("Dove viene pubblicato il Manifesto del Futurismo nel 1909?",["Su «Le Figaro», a Parigi","Su «La Voce», a Firenze","Su «Lacerba», a Firenze","Su «Poesia», a Milano"]),
("Chi scrive il Manifesto del Futurismo?",["Filippo Tommaso Marinetti","Umberto Boccioni","Giacomo Balla","Carlo Carrà"]),
("Che cosa esaltano i futuristi?",["La velocità, le macchine e la metropoli","La natura e il passato","Le forme artistiche tradizionali","La vita di campagna"]),
("Che cosa sono le «parole in libertà»?",["Parole senza regole grammaticali e di punteggiatura","Frasi in rima","Un tipo di canzone","Un dizionario"]),
("Che cosa inventa Luigi Russolo?",["Gli intonarumori","Il pianoforte","Il fonografo","Il violino elettrico"])],
'Q3':[("Quale opera di Boccioni rappresenta la crescita della città?",["La città che sale","Gli addii","Materia","Forme uniche della continuità nello spazio"]),
("Che cosa mostra il ciclo «Stati d'animo»?",["Stazione, viaggio e distacco","Il mare e le barche","Una festa di paese","Un paesaggio di montagna"]),
("Quanti dipinti compongono il ciclo di Boccioni sugli stati d'animo, nelle due versioni?",["Sei","Due","Quattro","Dieci"]),
("Qual è la scultura di Boccioni del 1913?",["Forme uniche della continuità nello spazio","Il pensatore","La danza","Materia"]),
("Che cosa studia la cronofotografia di Muybridge?",["Il movimento scomposto in più fasi","Il colore delle ombre","La prospettiva","I ritratti"])],
'Q4':[("Che cosa propone la «Ricostruzione futurista dell'universo»?",["Di portare l'arte nella vita quotidiana","Di tornare al passato","Di dipingere solo paesaggi","Di abolire il colore"]),
("Chi è Fortunato Depero?",["Un artista futurista","Un poeta francese","Un architetto romano","Un fotografo americano"]),
("Che cos'è l'aeropittura?",["La pittura ispirata al volo","La pittura murale","La pittura a olio su tavola","La pittura da ritratto"]),
("Chi è tra i principali aeropittori futuristi?",["Gerardo Dottori","Giovanni Segantini","Giuseppe Pellizza da Volpedo","Georges Seurat"]),
("Quali materiali sono tipici dell'architettura futurista di Sant'Elia?",["Cemento armato, ferro e vetro","Legno e paglia","Pietra e marmo","Mattoni e argilla"])],
}
E1={
'Q1':["Il triangolo industriale è formato da Torino, Milano e Genova.","Due colori complementari affiancati si esaltano a vicenda.","I divisionisti applicano i colori direttamente sulla tela, in filamenti.","Il Quarto Stato è opera di Giuseppe Pellizza da Volpedo.","La giornata dell'operaio è di Giacomo Balla."],
'Q2':["Il Manifesto viene pubblicato su Le Figaro, a Parigi, nel 1909.","L'autore del Manifesto è Filippo Tommaso Marinetti.","I futuristi esaltano la velocità, le macchine e la metropoli.","Le parole in libertà non seguono le regole grammaticali.","Luigi Russolo inventa gli intonarumori."],
'Q3':["La città che sale è di Boccioni.","Il ciclo mostra la stazione, il viaggio e il distacco.","Il ciclo è composto da sei dipinti.","La scultura è Forme uniche della continuità nello spazio.","La cronofotografia scompone il movimento."],
'Q4':["La Ricostruzione futurista porta l'arte nella vita quotidiana.","Fortunato Depero è un artista futurista.","L'aeropittura è ispirata al volo.","Gerardo Dottori è un aeropittore.","Sant'Elia usa cemento armato, ferro e vetro."]}
