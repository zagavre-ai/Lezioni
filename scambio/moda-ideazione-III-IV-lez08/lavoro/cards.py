# -*- coding: utf-8 -*-
# Slide della prof: titolo, card (frase intera dal PDF della prof), parole chiave, immagini. Tempi = istanti sorgente (inizio frase).
import json,re,unicodedata
S=json.load(open('/home/user/work/out/trasc.json'))
SENT=[]
for sg in S:
    SENT.append(sg['inizio'])
    pr=sg['parole']
    for i in range(1,len(pr)):
        if pr[i-1][1].strip() in ('.','?','!') and pr[i][1].startswith(' ') : SENT.append(pr[i][0])
SENT=sorted(set(SENT))
def tw(near,kw=None):
    c=min(SENT,key=lambda x:abs(x-near))
    if abs(c-near)<=7: return round(c,2)
    print('!! nessun inizio frase vicino a',near); return near
M='/home/user/work/pptx/ppt/media/'
def card(t,text,kw=None): return dict(t=tw(t,kw),text=text)
def sl(title,cards,kw=(),w=1340,img=None): return dict(title=title,cards=cards,kw=list(kw),w=w,img=img)
def grp(files,x,y,h=None,w=None,gap=24): return dict(files=[M+f for f in files],x=x,y=y,h=h,w=w,gap=gap)
RUN={}
G1=grp(['image2.png','image3.png'],960,150,h=540)


# ---------------- ARGOMENTO 1 ----------------
RUN['R01']=dict(slides=[
 sl('Il costume bizantino',[card(1.3,"La lezione analizza la storia, il simbolismo e l'evoluzione dell'abbigliamento e dell'arte musiva bizantina, esaminandone le caratteristiche tipologiche nei costumi della corte imperiale e nei paramenti liturgici della Chiesa, fino a proporre idee di attualizzazione per la moda contemporanea.")],['corte imperiale','liturgia','arte musiva']),
 sl("Dall'epoca classica all'epoca bizantina",[card(15.9,"La transizione dall'epoca classica a quella bizantina è segnata da profonde trasformazioni politiche e spirituali.",'Ovviamente'),
   card(49.9,"L'impero d'occidente entrò in crisi a causa delle invasioni dei popoli barbarici discesi dal nord, mentre l'impero d'oriente consolidò i propri confini fino al 1453.",'Infatti')],['impero d\'occidente','impero d\'oriente','1453']),
 sl('Due eventi fondamentali',[card(67.0,"Due eventi storici fondamentali accelerarono questo processo: l'editto di Milano del 313, con cui l'imperatore Costantino concesse l'adozione del cristianesimo come religione di stato, e la fondazione di Costantinopoli nel 330, che divenne la nuova capitale e il centro propulsore dell'impero.",'Vi')],['editto di Milano','Costantino','Costantinopoli']),
 sl('Dal 476 al 568',[card(109.5,"Nel 476 la deposizione dell'ultimo imperatore romano d'occidente, Romolo Augustolo, segnò la fine formale di quella parte dell'impero, portando all'insediamento di Teodorico a Ravenna nel 489."),
   card(129.8,"Successivamente, la salita al trono di Giustiniano nel 527 insieme all'imperatrice Teodora inaugurò una stagione di splendore artistico, amministrativo e religioso, prima che l'arrivo dei Longobardi nel 568 frammentasse la penisola italiana.",'Successivamente')],['Teodorico','Giustiniano','Teodora','Longobardi']),
 sl("L'arte bizantina",[card(154.3,"L'arte bizantina possiede un profondo valore simbolico, finalizzato a rappresentare l'invisibile e il soprannaturale più che la realtà materiale.",'Andiamo'),
   card(179.1,"La figura umana viene completamente reinventata: perde la sua tridimensionalità classica in favore di una rappresentazione piatta, frontale e rigida.",'figura')],['simbolico','invisibile','piatta, frontale, rigida']),
 sl('I volti e il fondo d\'oro',[card(202.2,"I volti sono caratterizzati da grandi occhi spalancati, sopracciglia scure e arcuate, e pupille nere e fisse che esprimono un senso di estasi mistica.",'volti'),
   card(237.2,"Ogni traccia di fisicità scompare sotto vesti rigide che nascondono il corpo, mentre i personaggi appaiono privi di volume corporeo e proiettati su un luminoso fondo d'oro che simboleggia la luce divina e assoluta.",'ogni')],['grandi occhi','estasi mistica','fondo d\'oro']),
 sl("L'architettura sacra",[card(263.0,"Questa estetica si esprime pienamente nell'architettura sacra, dove lo spazio interno delle chiese simboleggia lo splendore dell'anima in contrapposizione all'esterno, che rappresenta il corpo materiale, riflettendo la filosofia neoplatonica.",'Questa')],['architettura sacra','neoplatonica']),
 sl('I mosaici',[card(292.1,"La decorazione interna degli edifici sacri bizantini si affida ai mosaici, che sostituiscono gli affreschi tradizionali.",'La'),
   card(308.6,"Le tessere, realizzate in pietra o in vetro colorato di varie dimensioni, vengono inserite su uno strato di calce ancora fresca con inclinazioni variabili, in modo da creare vibrazioni luminose e accentuare lo scintillio dell'oro.",'Questi')],['mosaici','tessere','calce fresca']),
 sl('Le tre varianti del mosaico',[card(354.9,"Opus sectile, caratterizzato dall'uso di lastre di pietre colorate tagliate in forme geometriche o figurative per decorare le pareti.",'opus'),
   card(374.6,"Opus tessellatum, eseguito con tessere di pietra o marmo, tipicamente bianche e nere, disposte in schemi regolari per creare decorazioni pavimentali geometriche o simmetriche.",'Opus')],['opus sectile','opus tessellatum']),
 sl('Opus vermiculatum e pianificazione',[card(393.9,"Opus vermiculatum, composto da tessere minutissime di vari colori e misure per realizzare raffigurazioni dettagliate con caratteristiche simili alla pittura.",'Infine'),
   card(418.8,"La stesura del mosaico richiedeva una pianificazione complessa che prevedeva il disegno preliminare del cartone sul muro prima dell'applicazione dell'intonaco e delle tessere.",'Ovviamente')],['opus vermiculatum','cartone'],w=860,img=G1),
])
RUN['R02']=dict(slides=[
 sl('Ravenna',[card(441.5,"A Ravenna questa tecnica raggiunse livelli altissimi di splendore, grazie all'uso di lapislazzuli, madreperle e oro che riflettevano la luce proveniente dalle finestre.",'Ravenna')],['Ravenna','lapislazzuli','madreperle','oro']),
 sl('San Vitale: Giustiniano e Teodora',[card(473.2,"I celebri mosaici della chiesa di San Vitale offrono una straordinaria testimonianza della ritrattistica imperiale, dove la coppia sovrana è raffigurata con la propria corte.",'San'),
   card(496.6,"Giustiniano e Teodora appaiono circondati da un'aureola, simbolo di elevata spiritualità che sottolinea il loro ruolo di difensori della fede e mediatori tra il mondo terreno e quello divino.",'Questa'),
   card(518.5,"L'imperatore assume un aspetto sacerdotale mentre presiede le cerimonie sacre e offre una preziosa patena d'oro.",'imperatore')],['San Vitale','aureola','patena d\'oro']),
 sl('Il volto di Giustiniano e di Teodora',[card(528.9,"I dettagli del suo volto mostrano lineamenti regolari, con una fisionomia che esprime solennità.",'Presiedere'),
   card(547.0,"Al suo fianco, l'imperatrice Teodora, celebrata per il suo coraggio e la sua determinazione, mostra un volto grazioso con grandi occhi espressivi, incorniciato da uno splendido diadema ricco di perle e pietre preziose.",'imperatrice')],['solennità','diadema','perle']),
])
RUN['R03']=dict(slides=[
 sl('La seta a Costantinopoli',[card(568.4,"Lo studio dell'abbigliamento bizantino si basa sull'analisi delle fonti iconografiche e dei rari frammenti tessili giunti fino a noi.",'Per'),
   card(576.9,"La produzione tessile visse una svolta epocale nel VI secolo, quando due monaci inviati in Cina riuscirono ad importare, di nascosto, alcuni bachi da seta.",'Possiede'),
   card(596.6,"Così ebbe inizio la produzione della seta a Costantinopoli, protetta dal monopolio imperiale.",'In')],['fonti iconografiche','VI secolo','bachi da seta','monopolio imperiale']),
 sl('Lo sciamito e i motivi decorativi',[card(609.5,"Tra i tessuti più pregiati si distingue lo sciamito, una seta pesante formata da quattro trame, resistente e adatta a sostenere ricchi ricami in filo d'oro, perle e pietre preziose.",'Tre'),
   card(628.8,"I motivi decorativi bizantini comprendevano inizialmente soggetti naturalistici, per poi evolvere verso disegni geometrici e stilizzati inseriti in cornici circolari o quadrangolari chiamate orbicoli e tabule.",'motivi')],['sciamito','quattro trame','orbicoli','tabule']),
 sl('La porpora',[card(639.2,"Nella gamma cromatica, la porpora manteneva un ruolo di assoluto prestigio: l'uso di questo pigmento, estratto con un processo costoso dalle ghiandole di alcuni molluschi marini, era strettamente riservato alla famiglia imperiale come simbolo di potere supremo.",'Nella')],['porpora','molluschi marini','famiglia imperiale']),
])
RUN['R04']=dict(slides=[
 sl('Abbigliamento maschile',[card(662.6,"L'abbigliamento maschile e femminile di rango elevato derivava dal costume tardo-romano, caratterizzato da forme ampie e panneggi che nascondevano le linee del corpo.",'Per'),
   card(685.6,"Gli uomini indossavano una tunica corta stretta in vita da una cintura, sopra calzoni aderenti e colorati chiamati brache che terminavano all'interno di scarpe di pelle rossa ricamate in oro, denominate campagi.",'Gli'),
   card(711.2,"Sopra la tunica si portava la clamide, un ampio mantello rettangolare fissato sulla spalla destra da una fibula preziosa.",'Sopra')],['tunica corta','brache','campagi','clamide']),
 sl('Abbigliamento femminile',[card(722.0,"Le donne della corte imperiale indossavano una tunica lunga riccamente decorata, sopra la quale portavano una clamide femminile o una paenula, un mantello di forma circolare munito di cappuccio.",'donne')],['tunica lunga','clamide','paenula']),
 sl('I distintivi di corte',[card(759.4,"Tablion, un rettangolo di stoffa preziosa applicato o ricamato sul davanti del mantello.",'tabion'),
   card(769.4,"Maniakion, una collaretta ricamata con pietre preziose e perle che copriva interamente le spalle.",'maniation'),
   card(783.0,"Loron, una lunga striscia di tessuto damascato ricca di fili d'oro e gemme, larga dai 15 ai 30 cm (centimetri), avvolta intorno al corpo e derivata dalla graduale evoluzione della toga romana.",'oron')],['tablion','maniakion','loron']),
 sl('Le calzature',[card(801.1,"Le calzature maschili e femminili erano completate dai campagi, scarpe basse ricamate in oro e pietre preziose.",'Le')],['campagi']),
 sl("L'abbigliamento liturgico",[card(813.7,"Anche l'abbigliamento liturgico si sviluppò a partire dai costumi civili romani, subendo una progressiva differenziazione per distinguersi dall'abito laico.",'Quanto'),
   card(825.1,"Le vesti ecclesiastiche, confezionate in seta, lana o lino, utilizzavano colori con precisi significati simbolici legati ai diversi periodi dell'anno liturgico, come il viola per la quaresima o il bianco per la pasqua.",'vengono'),
   card(845.0,"La figura del vescovo, incarnata storicamente da Massimiano che resse la diocesi di Ravenna tra il 546 e il 554, si distingueva per l'uso di paramenti specifici.",'figura')],['costumi civili romani','seta, lana, lino','Massimiano']),
 sl('Paramenti dei monaci e dei vescovi',[card(855.4,"Colobio, una tunica dalmatica molto semplice, priva di maniche o con maniche corte, indossata prevalentemente dai monaci.",'colobio'),
   card(872.0,"Dalmatica, una sopravveste bianca con maniche molto ampie ornata da strisce purpuree verticali denominate clavi.",'dalmatica')],['colobio','dalmatica','clavi']),
 sl('Casula e pallio',[card(883.5,"Casula o pianeta, una veste di forma circolare con un'apertura centrale per la testa, indossata sopra gli altri indumenti per la celebrazione.",'casula'),
   card(899.5,"Pallio, una lunga striscia di lana bianca decorata con croci nere, appoggiata sulle spalle con i capi ricadenti sul petto come insegna della giurisdizione episcopale.",'paglio')],['casula (pianeta)','pallio']),
])
RUN['R05']=dict(slides=[
 sl('Le acconciature',[card(914.8,"Le acconciature maschili della corte prevedevano capelli lunghi fino alle orecchie, mentre gli ecclesiastici adottavano capigliature più corte del periodo paleocristiano.",'Le'),
   card(929.4,"L'uso della barba era frequente sia per i civili che per i militari, e a lanciare la moda delle lunghe barbe fu l'imperatore Eraclio.",'utilizzo'),
   card(943.2,"Le acconciature femminili erano generalmente ampie, raccolte intorno al capo in rotoli trattenuti da nastri e da cuffie o reticelle impagliate chiamate calantiche, ad eccezione di piccole calotte che coprivano la sommità del capo.",'Per')],['capelli alle orecchie','barba','Eraclio','calantiche']),
])
G4=grp(['image4.png'],900,170,w=520)
RUN['R06']=dict(slides=[
 sl('Teodora e la corte ravennate',[card(975.4,"La solenne raffigurazione della corte ravennate mostra l'imperatrice Teodora in posizione rigidamente frontale, dominando lo spazio visivo con un'aureola e un maestoso diadema che ne esaltano la regalità.",'Alla'),
   card(1004.5,"Essa indossa una tunica bianca e una clamide purpurea decorata in oro con il motivo dei Tre Re Magi, mentre reca tra le mani un prezioso calice d'oro.",'tunica')],['Teodora','aureola','diadema'],w=820,img=G4),
 sl('La scena',[card(1030.8,"La scena si svolge in un ambiente chiuso dove, sulla sinistra, si trova una porta sormontata da una tenda annodata, davanti alla quale è posta una piccola fontana su un capitello.",'scena'),
   card(1047.3,"Dietro la sovrana, una nicchia con catino absidale suggerisce la sala del trono, mentre sulla destra un gruppo di cinque donne è parzialmente coperto da una tenda a righe colorate.",'Dietro')],['catino absidale','fontana'],w=820,img=G4),
 sl('I dignitari e le dame',[card(1061.6,"Alla sinistra di Teodora si trovano due alti dignitari che vestono la clamide con il tablion, mentre alla sua destra si notano due dame di corte con tunica e paenula.",'sinistra'),
   card(1080.0,"La totale mancanza di spessore delle figure e la loro materialità, espressa unicamente dalle pieghe delle vesti e dalla posizione inclinata dei piedi, creano un'atmosfera caratterizzata da un esasperato decorativismo di gemme e oro.",'Maggiormente')],['dignitari','dame di corte','decorativismo'],w=820,img=G4),
 sl('I mantelli maschili',[card(1121.4,"Tra i mantelli maschili tradizionali spicca il pallio, un ampio rettangolo di tessuto avvolgente drappeggiato sulla spalla e sul braccio sinistro, utilizzato nell'arte per rappresentare i personaggi biblici, il Cristo e gli apostoli.",'Innanzitutto'),
   card(1154.9,"La clamide era invece un mantello militare di forma rettangolare fermato sulla spalla destra da una fibula preziosa, che nella versione imperiale assumeva il colore porpora ed era arricchito dal tablion.",'veniva')],['pallio','clamide','fibula','tablion']),
 sl('I Re Magi: mandyas e scramangion',[card(1179.2,"Un altro indumento tipico era il mandyas, un corto mantello indossato dai Re Magi che presentava uno spacco laterale per consentire un più agevole movimento delle braccia.",'Un'),
   card(1213.8,"Sotto questo mantello si portava una tunica corta a falde chiamata scramangion insieme a calzoni aderenti di pelle maculata detti anaxyrides, espressione di un gusto orientale.",'Sotto')],['mandyas','scramangion','anaxyrides']),
 sl("L'imperatrice Eudossia",[card(1234.3,"L'abbigliamento cerimoniale presentava forti influssi orientali, visibili anche nelle raffigurazioni dell'imperatrice Eudossia, mostrata con una corona a pendenti, uno scettro, un globo crocigero e una clamide decorata con il tablion, segno distintivo imperiale comune ai costumi maschili e femminili.",'abbigliamento')],['influssi orientali','corona a pendenti','scettro'],w=1000,img=grp(['image5.png'],1160,150,h=700)),
 sl('La paenula delle donne',[card(1243.9,"Per le donne, la paenula rappresentava un mantello ampio e chiuso con un cappuccio, impreziosito da bordi dorati e piccoli ricami a stella.",'Nel'),
   card(1275.4,"In altri contesti di devozione, la figura della Madonna indossa una lunga paenula con cappuccio e bordi dorati sopra una tunica con maniche aderenti e polsi ricamati, mentre i dignitari prostrati ai suoi piedi portano una tunica con maniche strette sotto un ricco mantello di seta e oro.",'altri')],['paenula','bordi dorati','ricami a stella'],w=880,img=grp(['image6.png'],1040,150,h=640)),
 sl('Il loron',[card(1318.1,"Il loron era una lunga striscia di tessuto arricchita con gemme e fili d'oro, derivata dalla graduale trasformazione della toga romana che andava via via riducendo le proprie dimensioni.",'Lauron'),
   card(1333.8,"Questa sciarpa, con una larghezza compresa tra 15 e 30 cm (centimetri), veniva avvolta intorno al corpo sopra la tunica ed era indossata da uomini e donne come segno di altissimo valore simbolico.",'Questa')],['loron','toga romana','15-30 cm (centimetri)']),
 sl('Ruggero II e Sant\'Agnese',[card(1360.4,"Essa compare addosso a dignitari civili e a sovrani come Ruggero II nel momento della sua incoronazione, mentre altre figure, come Sant'Agnese, sfoggiano una clamide gemmata con un tablion centrale.",'Quanto')],['Ruggero II','Sant\'Agnese','clamide gemmata'],w=640,img=grp(['image7.png','image8.png','image9.png'],740,150,h=440,gap=20)),
])
G10=grp(['image10.png'],1130,150,h=800)
RUN['R07']=dict(slides=[
 sl("L'imperatore Giustiniano",[card(1399.7,"La scomposizione degli elementi dell'abbigliamento dell'imperatore Giustiniano nel mosaico di San Vitale evidenzia una precisa classificazione dei simboli del potere imperiale, dove il sovrano appare con l'aureola mentre regge una patena d'oro per l'ostia consacrata, mostrando uno sguardo fisso ed espressivo.",'Per')],['aureola','patena d\'oro'],w=980,img=G10),
 sl('Clamide e tunica',[card(1414.4,"Clamide, un mantello di seta pesante porpora violetta di circa 120 x 180 cm (centimetri), girato sulle spalle e fermato a destra da una fibula d'oro con gemme e perle pendenti, arricchito da un tablion romboidale intrecciato in oro con cerchi ricamati con rubini e turchesi.",'clamide'),
   card(1421.5,"Tunica, una veste bianca corta in seta o lino con maniche aderenti, stretta da una cintura e impreziosita da ricami sulla spalla destra, sul fianco destro e sull'orlo inferiore.",'tunica')],['clamide','tablion','tunica'],w=980,img=G10),
 sl('Campagi e diadema',[card(1449.9,"Campagi, calzature di pelle rossa finemente ricamate in oro.",'campaggi'),
   card(1463.9,"Diadema, una pesante corona decorata con perle e pietre preziose che cinge il capo del sovrano.",'diadema')],['campagi','diadema'],w=980,img=G10),
])
G11=grp(['image11.png'],1130,150,h=800)
G12=grp(['image12.png'],1130,150,h=800)
G13=grp(['image13.png'],860,170,w=560)
G14=grp(['image14.png'],860,170,w=560)
RUN['R08']=dict(slides=[
 sl('Santa Pelagia e le sante vergini',[card(1476.9,"Tunica, una veste bianca di seta morbida o lino finissimo, lunga fino ai piedi e stretta da una cintura, decorata con due strisce verticali e un elemento ornamentale centrale.",'tunica'),
   card(1531.3,"Tunica dalmatica, una sopravveste bianca di broccato di seta con fondo asimmetrico e maniche corte, rifinita con ricami sulla vita e sullo scollo.",'abbiamo')],['Santa Pelagia','tunica','dalmatica'],w=980,img=G11),
 sl('Manto e acconciatura',[card(1543.0,"Manto, un ampio velo rettangolare di seta finissima bianca, caratterizzato da frange sui lati corti e piccoli motivi dorati a quadrato.",'manto'),
   card(1555.6,"Acconciatura, contraddistinta da capelli gonfi raccolti sulla sommità del capo e trattenuti da un diadema di perle con un grande rubino centrale.",'conciatura')],['manto','frange','diadema','rubino'],w=980,img=G11),
 sl('Il vescovo Massimiano',[card(1591.7,"I paramenti del clero trovano una perfetta sintesi nella figura del vescovo Massimiano, che guidò la diocesi ravennate tra il 546 e il 554, rappresentato con una croce gemmata, la testa calva e la barba.",'Per'),
   card(1595.1,"Dalmatica, un'ampia veste bianca di seta o lino, lunga fino ai piedi, con maniche lunghe e larghe sul fondo, ornata da due clavi purpurei verticali e due segmenti sulle maniche.",'dalmatica')],['Massimiano','dalmatica','clavi'],w=980,img=G12),
 sl('Casula, pallio e campagi',[card(1618.9,"Casula, una sopravveste di seta interamente intessuta d'oro di forma circolare con un foro centrale per far passare la testa.",'casula'),
   card(1642.0,"Pallio, una lunga striscia di lana bianca che gira intorno al collo con un capo pendente sul davanti, decorata con croci ricamate.",'paglio'),
   card(1669.8,"Campagi, calzature di pelle nera morbida che coprono unicamente la punta del piede e il tallone.",'campagi')],['casula','pallio','campagi neri'],w=980,img=G12),
 sl('Il vestire bizantino',[card(1682.3,"Il modo di vestire bizantino rispecchia la ricercatezza e l'eleganza dell'arte orientale, arricchendo i modelli classici greco-romani con ornamenti e tessuti raffinatissimi.",'ricercatezza'),
   card(1719.0,"Le figure delle vergini che decorano le pareti sacre di Ravenna indossano capi di straordinaria bellezza.",'Abbiamo'),
   card(1730.0,"La loro veste bianca, definita tunica, presenta decorazioni ricche come i clavi e un patagium centrale.",'tunica')],['arte orientale','vergini','clavi','patagium'],w=780,img=G13),
 sl('Sopravveste e velo',[card(1763.9,"Sopra questa tunica, le figure portano una sopravveste in broccato, stretta in vita da una cintura decorata con gemme.",'Sopra'),
   card(1772.0,"Il tutto è completato da uno scollo ornamentale, un fondo asimmetrico e un velo bianco arricchito da preziosi ricami dorati.",'Il')],['broccato','scollo','velo bianco'],w=780,img=G14),
])
G15=grp(['image15.png'],900,200,w=520)
G16=grp(['image16.jpeg'],820,190,h=780)
RUN['R09']=dict(slides=[
 sl("L'abbigliamento liturgico",[card(1806.4,"Proprio in questo contesto l'abbigliamento liturgico assunse forme peculiari che, pur trasformandosi nei secoli, sono giunte fino all'epoca contemporanea.",'Quindi'),
   card(1832.2,"Gli abiti utilizzati nelle funzioni sacre derivavano dal vestiario comune, ma venivano realizzati con tessuti nobili come la seta, la lana, il lino o filati misti arricchiti da preziosi ricami.",'Ovviamente')],['tessuti nobili','ricami']),
 sl('I colori liturgici',[card(1851.1,"I colori dei paramenti variano rigorosamente in base al calendario rituale: il viola per l'avvento e la quaresima, il verde per il tempo ordinario, il bianco per la pasqua, il natale e le feste dei santi, e il rosso per la pentecoste e il martirio.",'colori')],['viola','verde','bianco','rosso']),
 sl('Dalmatica e casula',[card(1884.8,"Dalmatica, una tunica aperta sui fianchi con maniche ampie e decorata con strisce verticali dette clavi, usata dal diacono e indossata anche dal vescovo sotto la casula.",'Abbiamo'),
   card(1902.3,"Casula o pianeta, una sopravveste ordinaria di forma circolare con un foro centrale per la testa, usata per la celebrazione dell'eucarestia.",'causula')],['dalmatica','casula','pianeta'],w=820,img=G15),
 sl('Piviale e stola',[card(1916.0,"Piviale, un ampio mantello di forma semicircolare lungo fino ai piedi e provvisto di cappuccio, derivato dalla paenula latina e utilizzato per le cerimonie solenni.",'piviale'),
   card(1932.1,"Stola, una lunga striscia di tessuto decorato con frange alle estremità che simboleggia il sacerdozio, portata appesa al collo dai sacerdoti e dai vescovi.",'stola')],['piviale','stola','sacerdozio'],w=820,img=G15),
 sl('Il costume del vescovo',[card(1951.9,"Nel costume del vescovo si manifestano pienamente la solennità e il decorativismo bizantino, che uniscono elementi della tradizione civile romana a paramenti altamente simbolici.",'Per'),
   card(1962.8,"Mitria, un copricapo alto e schiacciato diviso in due punte sulla sommità con nastri decorati che scendono sulla nuca.",'mitria')],['mitria','solennità'],w=760,img=G16),
 sl('Pastorale e guanti',[card(1988.5,"Pastorale, un bastone alto quanto una persona con la parte superiore ricurva che rappresenta la guida dei fedeli.",'pastorale'),
   card(2007.4,"Guanti, accessori in seta che recano una croce ricamata sul dorso della mano.",'guanti')],['pastorale','guanti'],w=760,img=G16),
 sl('Il pallio',[card(2036.0,"Pallio, una striscia di lana bianca larga 6 cm (centimetri) con croci nere in seta, riservata agli arcivescovi e appesantita da piombo per farla ricadere diritta sul petto.",'paglio')],['pallio','arcivescovi'],w=760,img=G16),
])
G17=grp(['image17.png'],1040,190,h=760)
G18=grp(['image18.jpeg'],975,190,h=780)
RUN['R10']=dict(slides=[
 sl('Dall\'arte bizantina alla moda di oggi',[card(2062.3,"Le testimonianze dell'arte bizantina offrono un ricchissimo repertorio di forme, motivi decorativi e accostamenti cromatici per la ricerca creativa.",'Per'),
   card(2070.0,"I dettagli dei mosaici, i motivi floreali e geometrici delle vesti imperiali e i gioielli di corte vengono studiati per lo sviluppo di proposte di attualizzazione nella moda contemporanea.",'mosaici')],['mosaici','attualizzazione'],w=900,img=G17),
 sl('Reinterpretazione contemporanea',[card(2094.7,"Attraverso lo sviluppo di schizzi, progetti dettagliati e disegni in piano, le silhouette maestose del passato vengono reinterpretate in chiave moderna.",'ma'),
   card(2113.4,"Questa traduzione stilistica utilizza una cartella colori ispirata alle tonalità calde e preziose dei mosaici ravennati, combinando tessuti attuali con decorazioni geometriche e panneggi asimmetrici per creare capi d'abbigliamento eleganti che conservano l'originaria solennità spirituale.",'In')],['schizzi','disegni in piano','cartella colori'],w=900,img=G18),
])
if __name__=='__main__':
    for r,d in RUN.items():
        print(r,len(d['slides']),'slide',sum(len(s['cards']) for s in d['slides']),'card')
        for s in d['slides']:
            print('  ',s['title'][:38].ljust(38),[c['t'] for c in s['cards']])
