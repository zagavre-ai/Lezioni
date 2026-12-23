# Contenuti dei pezzi della prof: (seg, parola chiave, testo) con ancoraggio al secondo della trascrizione
def K(seg, kw, html, frac=0.0): return dict(seg=seg, kw=kw, html=html, frac=frac)
def I(f, seg, w=240, h=330, frac=0.0, cap=None): return dict(f=f, seg=seg, w=w, h=h, frac=frac, cap=cap)
A = '/tmp/w/prod/assets/'
KICK = {1: 'ARGOMENTO 1 · IL CONTESTO STORICO E LA NASCITA DELLA MODA', 2: "ARGOMENTO 2 · L'ABBIGLIAMENTO MASCHILE", 3: "ARGOMENTO 3 · L'ABBIGLIAMENTO FEMMINILE",
        4: "ARGOMENTO 4 · L'ABBIGLIAMENTO MASCHILE NEI DIPINTI", 5: 'ARGOMENTO 5 · I DETTAGLI FEMMINILI NELL’ARTE', 6: 'ARGOMENTO 6 · DALLA STORIA ALLA MODA DI OGGI'}
# ogni pezzo: id, argomento, (seg_inizio, seg_fine), slide
PEZZI = [
 dict(id='D0', arg=0, segs=(0, 22), slides=[
  dict(k='IL ’500 ITALIANO', title='Il ’500 italiano', imgs=[I('FIG:IMG_COPERTINA', 0, 360, 520)], cw=800, cards=[
    K(0, 'Il ’500 italiano', 'In questa lezione vedremo come il costume rinascimentale si evolve verso il <b>Cinquecento italiano</b>.'),
    K(3, 'Rinascimento e Manierismo', 'Nel Cinquecento l’Italia vive una profonda transizione culturale, divisa in due momenti artistici: il <b>Rinascimento classico</b> nella prima metà del secolo e il <b>Manierismo</b> nella seconda metà.')]),
  dict(k='IL CONTESTO STORICO', title='Gli eventi storici', cards=[
    K(5, 'scoperta dell’America', 'Il periodo è influenzato da eventi storici molto importanti, a partire dalla <b>scoperta dell’America nel 1492</b>, che sposta le rotte commerciali dal Mediterraneo all’Atlantico.'),
    K(10, 'Sacco di Roma, 1527', 'Il territorio italiano diventa teatro di scontro tra <b>Francia e Spagna</b>, fino al <b>Sacco di Roma del 1527</b>, a opera dei Lanzichenecchi sotto Carlo V.')]),
  dict(k='IL CONTESTO STORICO', title='La fine della supremazia culturale italiana', cards=[
    K(14, 'Controriforma', 'Roma e Venezia mantengono la loro autonomia artistica, ma la <b>Controriforma</b> e la riforma protestante di Martin Luther segnano la fine della supremazia culturale italiana.'),
    K(17, 'asse intellettuale', 'L’asse intellettuale si sposta verso altri territori: <b>Inghilterra, Francia e Paesi Bassi</b>.')]),
  dict(k='IL RINASCIMENTO CLASSICO', title='I principi umanistici', cards=[
    K(19, 'ordine e armonia', 'I principi umanistici del periodo si esprimono attraverso <b>l’ordine, l’armonia e la solennità</b> dello spazio.'),
    K(20, 'modello ideale di bellezza', 'C’è una ricerca costante di un <b>modello ideale di bellezza</b>.'),
    K(22, 'razionalità e spiritualità', 'Si cerca l’equilibrio tra <b>razionalità e spiritualità</b>.')]),
 ]),
 dict(id='D1', arg=1, segs=(23, 79), slides=[
  dict(k=KICK[1], title='Dal Rinascimento al Manierismo', cards=[
    K(23, 'Rinascimento', 'Il Rinascimento, dal Quattrocento al Cinquecento, è un periodo ricco di episodi storici e di trasformazioni artistiche.'),
    K(25, 'Manierismo', 'Il <b>Manierismo</b> deriva dall’imitazione della maniera dei grandi artisti e riflette l’inquietudine dell’uomo dell’epoca.'),
    K(31, 'realtà → fantasia', 'L’interesse per la realtà naturale viene sostituito da una rappresentazione <b>fantastica, mitologica e intellettuale</b>.')]),
  dict(k=KICK[1], title='Le novità del Manierismo', cards=[
    K(35, 'perdita del bello', '<b>Perdita del concetto di bello</b> inteso come proporzione e armonia.'),
    K(36, 'deformazione', '<b>Deformazione espressiva</b> delle forme e alterazione deliberata delle proporzioni.'),
    K(39, 'prospettiva', 'Uso della <b>prospettiva</b> per rappresentare spazi improbabili e paesaggi innaturali.')]),
  dict(k=KICK[1], title='Architettura e pittura', cards=[
    K(42, 'centralità', 'In architettura domina la ricerca della <b>centralità</b>, con progetti a croce greca come San Pietro in Montorio di Bramante del 1508 e la Basilica di San Pietro di Michelangelo.'),
    K(45, 'ritratto, religione, paesaggio', 'La pittura si concentra su generi specifici: il <b>ritratto</b>, i <b>temi religiosi</b> e il <b>paesaggio</b>.'),
    K(46, 'interiorità', 'Il ritratto cerca di catturare l’<b>interiorità</b> del soggetto e i suoi aspetti psicologici.')]),
  dict(k=KICK[1], title='Religione e paesaggio', cards=[
    K(47, 'temi religiosi', 'I <b>temi religiosi</b> rispondono alle nuove esigenze devozionali della Chiesa, con la Controriforma.', 0.2),
    K(49, 'paesaggio protagonista', 'Il <b>paesaggio</b> diventa protagonista, indipendente dalla figura dell’uomo.')]),
  dict(k=KICK[1], title='Nasce la moda', cards=[
    K(53, 'moda da modus', 'Questa transizione si riflette nella storia del costume: nasce il termine <b>moda</b>, dal latino <b>modus</b>, cioè misura e regola.'),
    K(56, 'essere alla moda', 'Le prime attestazioni di uno stile collettivo risalgono al <b>1482</b>, ma l’espressione «essere alla moda» si usa a metà del ’500.')]),
  dict(k=KICK[1], title='Le corti italiane', cards=[
    K(58, 'corti italiane', 'Il gusto dell’epoca è plasmato dalle corti italiane, come <b>Isabella d’Este</b> a Mantova e <b>Lucrezia Borgia</b> a Ferrara.'),
    K(60, 'Lucrezia Borgia', 'Il matrimonio di Lucrezia Borgia con Alfonso d’Este divenne leggendario per il lusso dei tessuti degli abiti.', 0.1),
    K(60, 'Caterina de’ Medici', '<b>Caterina de’ Medici</b> sposa Enrico II di Francia e porta l’eleganza italiana alla corte francese.', 0.75)]),
  dict(k=KICK[1], title='Le novità diffuse da Caterina de’ Medici', cards=[
    K(62, 'cuffie catherine', 'Le <b>cuffie ad arco</b> chiamate catherine valorizzano la forma della fronte.'),
    K(64, 'guardinfante', 'Il <b>guardinfante</b> è una struttura rigida che allarga la gonna sui fianchi.'),
    K(66, 'merletto e maglia', 'La lavorazione del <b>merletto</b> e della <b>maglia leggera</b> serve per realizzare i guanti.')]),
  dict(k=KICK[1], title='Il sarto e i tessuti', cards=[
    K(71, 'sarto specializzato', 'La professione del <b>sarto</b> si evolve in senso specialistico maschile, come documenta il volume del <b>1540</b> con i disegni di abiti milanesi, usato come catalogo per i clienti.'),
    K(74, 'tessuti pesanti', 'Con la severità spagnola e il rigore del <b>Concilio di Trento</b>, i tessuti diventano più pesanti, rigidi e corposi, decorati con la <b>melagrana</b> e ricami in oro e argento.')]),
  dict(k=KICK[1], title='Le scelte estetiche', cards=[
    K(76, 'nero e tinte scure', 'Si diffondono il <b>colore nero</b> e le tinte scure.'),
    K(77, 'stecche e imbottiture', 'Il profilo si irrigidisce con <b>stecche e imbottiture</b>.', 0.12),
    K(77, 'tagli e gorgiera', 'Arrivano dalla Germania i <b>tagli verticali</b> e la <b>gorgiera</b>.', 0.7)]),
 ]),
 dict(id='D2', arg=2, segs=(80, 96), slides=[
  dict(k=KICK[2], title='Giuppone e camicia', cards=[
    K(80, 'giuppone o farsetto', 'Il capo principale del guardaroba maschile è il <b>giuppone o farsetto</b>, una giacca corta in vita con imbottiture sulle spalle e sul petto, a <b>petto d’anitra</b>.'),
    K(83, 'camicia di lino', 'Sotto il farsetto si indossa la <b>camicia di lino bianco finissimo</b>.'),
    K(84, 'lattughe', 'Le arricciature sporgono al collo e ai polsi e formano le <b>lattughe</b>.', 0.1)]),
  dict(k=KICK[2], title='Braghesse e sopravvesti', cards=[
    K(86, 'braghe o braghesse', 'Le gambe sono coperte dalle <b>braghe o braghesse</b>, con profondi tagli verticali che rivelano la fodera interna.'),
    K(90, 'sopravvesti', 'Per ripararsi dal freddo e uscire si usano <b>sopravvesti</b>, a seconda dello status sociale e della professione.'),
    K(91, 'robone', 'Il <b>robone</b> è un ampio e lungo soprabito con ampie maniche foderate di pelliccia, come zibellino o lince.')]),
  dict(k=KICK[2], title='Lucco, tabarro, cappa e aspetto', imgs=[I(A + 's06_2.jpg', 95, 230, 330), I(A + 's06_3.jpg', 96, 230, 330)], cw=800, cards=[
    K(93, 'lucco', 'Il <b>lucco</b> è una veste sobria, lunga fino ai piedi, tipica del cittadino fiorentino.'),
    K(94, 'tabarro', 'Il <b>tabarro</b> è un mantello corto, a mezza coscia, con cappuccio.'),
    K(95, 'barba e baffi', 'Il volto è curato con <b>barba corta e baffetti</b> alla spagnola.')]),
  dict(k=KICK[2], title='La berretta', cards=[
    K(94, 'cappa', 'La <b>cappa</b> è un corto mantello di derivazione spagnola, usato per andare a cavallo.', 0.55),
    K(96, 'berretta piatta', 'In testa c’è la <b>berretta piatta di velluto scuro</b>, decorata con gioielli, medaglie o piume.')]),
 ]),
 dict(id='D3', arg=3, segs=(97, 123), slides=[
  dict(k=KICK[3], title='La struttura dell’abito femminile', cards=[
    K(97, 'rigore e geometria', 'L’abbigliamento femminile risponde alla stessa esigenza di <b>rigore e geometria</b> sulle linee del corpo.'),
    K(102, 'vestiti per di sotto', 'Vestiti <b>per di sotto</b>: la camicia di lino e la sottana o gonnella.'),
    K(103, 'vestiti per di sopra', 'Vestiti <b>per di sopra</b>: la soprana, la zimarra o il vestito aperto sul davanti.')]),
  dict(k=KICK[3], title='Le strutture di sostegno', cards=[
    K(104, 'moda spagnola', 'Per modellare la silhouette, ispirandosi alla <b>moda spagnola</b>, si usano strutture di sostegno.'),
    K(105, 'busto', 'Il <b>busto</b>, in ferro o in stecche di balena, appiattisce il petto e allunga la vita.'),
    K(106, 'faldiglia o verducato', 'La <b>faldiglia o verducato</b>, con cerchi di legno o di metallo, allarga la gonna a campana.')]),
  dict(k=KICK[3], title='Calzoni e mantelli', cards=[
    K(107, 'calzoni', 'Sotto le gonne si indossano i <b>calzoni</b>, un capo controverso, usato dalle cortigiane e osteggiato dai contemporanei.'),
    K(111, 'sbernia', 'All’esterno si usano mantelli asimmetrici, come la <b>sbernia</b>, o sopravvesti foderate di pelliccia.')]),
  dict(k=KICK[3], title='Le acconciature', cards=[
    K(112, 'trinzali', 'I capelli sono intrecciati con perle e nastri, i <b>trinzali</b>, oppure raccolti nella <b>capigliara</b>.'),
    K(113, 'capigliara', 'La capigliara è un copricapo a forma di turbante, molto voluminoso.'),
    K(114, 'capelli biondi', 'Per ottenere la chioma bionda si usano lozioni speciali e si espongono i capelli al sole.')]),
  dict(k=KICK[3], title='Gli accessori', cards=[
    K(116, 'pianelle o calcagnini', 'Le <b>pianelle o calcagnini</b> hanno zeppe molto alte, fino a 60 cm.'),
    K(116, 'scarsella', 'La <b>scarsella</b>, o borsa, è appesa alla cintura.', 0.45),
    K(116, 'guanti profumati', 'I <b>guanti profumati</b> hanno tagli per mostrare gli anelli indossati.', 0.7)]),
  dict(k=KICK[3], title='Ventagli e gioielli', cards=[
    K(117, 'ventaglio e fazzoletto', '<b>Ventagli e fazzoletti</b> completano l’abbigliamento e mostrano lo status sociale.', 0.2),
    K(118, 'zibellino da mano', 'L’eleganza richiede gioielli importanti: collane di perle, orecchini pendenti, catene d’oro e lo <b>zibellino da mano</b>, una pelliccia pregiata con la testa in oro e pietre preziose.')]),
  dict(k=KICK[3], title='Il busto nelle immagini', imgs=[I(A + 's07_2.jpg', 120, 330, 740)], cw=900, cards=[
    K(120, 'busto in ferro', 'Nelle immagini si riconosce il <b>busto in ferro o in stecche di balena</b>, utile a stringere il petto e ad allungare la vita.', 0.2),
    K(123, 'abiti più sfarzosi', 'Gli abiti sono <b>meno scollati e più sfarzosi</b>, caratteristici del ’500.')]),
 ]),
]
PEZZI += [
 dict(id='D4a', arg=4, segs=(124, 139), slides=[
  dict(k=KICK[4], title='Il nobiluomo bergamasco di 24 anni', imgs=[I(A + 's08_2.jpg', 124, 250, 470), I(A + 's09_2.jpg', 127, 220, 300)], cw=780, cards=[
    K(124, 'ritratto 1559-1562', 'Nel ritratto del celebre nobiluomo bergamasco di <b>24 anni</b>, realizzato tra il <b>1559 e il 1562</b>, emerge l’influenza spagnola: un completo interamente <b>rosa con ricami argentei</b>.'),
    K(127, 'farsetto alla spagnola', 'Il <b>farsetto alla spagnola</b> ha la linea a petto d’anitra, il colletto rialzato e le maniche aderenti.'),
    K(128, 'camicia e lattughe', 'Sotto il farsetto, la <b>camicia in lino</b> con colletto montante e <b>lattughe</b> ai polsi.', 0.55)]),
  dict(k=KICK[4], title='Braghesse, calze e scarpe', imgs=[I(A + 's09_3.jpg', 132, 230, 310), I(A + 's09_4.jpg', 134, 230, 310)], cw=780, cards=[
    K(132, 'braghesse alla sivigliana', 'Le <b>braghesse accortellate alla sivigliana</b> arrivano a metà coscia e hanno vistosi tagli verticali che mostrano la fodera interna.'),
    K(134, 'calze di maglia rosa', 'Le <b>calze di maglia rosa</b>, aderenti fino al ginocchio, sono sorrette da legacci dello stesso colore del vestito.'),
    K(136, 'scarpe basse', 'Le <b>scarpe</b> sono basse, ornate da tagli verticali e orizzontali.')]),
  dict(k=KICK[4], title='Barba, capelli e baffi', cards=[
    K(138, 'barba e baffi', 'L’acconciatura e il volto mostrano <b>barba curata</b>, capelli corti e <b>baffi</b> richiesti dallo stile dell’epoca.')]),
 ]),
 dict(id='D4b', arg=4, segs=(140, 158), slides=[
  dict(k=KICK[4], title='L’evoluzione del farsetto imbottito', imgs=[I(A + 's10_2.jpg', 144, 240, 330), I(A + 's10_3.jpg', 146, 240, 330)], cw=780, cards=[
    K(140, 'farsetto imbottito', 'Il <b>farsetto imbottito</b> si accorcia in vita e si chiude sul davanti con una fila di bottoni.'),
    K(144, 'ritratto del sarto', 'Nel ritratto del <b>sarto</b>, il farsetto corto è fermato in vita da una <b>cintura in cuoio</b>, con piccoli tagli verticali.'),
    K(146, 'braghetta a forma di corno', 'Le braghesse sono gonfie a sbuffo, con una <b>braghetta a forma di corno</b>.', 0.1)]),
  dict(k=KICK[4], title='L’autoritratto del 1560', imgs=[I(A + 's11_2.jpg', 147, 230, 440), I(A + 's11_3.jpg', 149, 260, 330)], cw=780, cards=[
    K(147, 'autoritratto 1560', 'Nell’<b>autoritratto del 1560</b> il farsetto è imbottito a petto d’anitra, con maniche più ampie.'),
    K(149, 'braghe a prosciutto', 'Le <b>braghe a prosciutto</b> sono lunghe fino al ginocchio.')]),
  dict(k=KICK[4], title='Le sopravvesti dipinte', imgs=[I(A + 's12_2.jpg', 152, 220, 300), I(A + 's12_3.jpg', 154, 190, 300), I(A + 's12_4.jpg', 156, 200, 300), I(A + 's12_5.jpg', 158, 200, 300)], cw=780, cards=[
    K(152, 'robone, 1520', 'Il <b>robone del 1520</b> è sontuoso, ampio e lungo, aperto davanti e chiuso dai lacci.'),
    K(154, 'zimarra, 1579', 'La <b>zimarra del 1579</b> ha origine orientale e arriva a terra, con ampie maniche foderate di pelliccia.'),
    K(156, 'tabarro e mantello a ruota', 'Il <b>tabarro</b> arriva a mezza coscia, in velluto nero con pelliccia di lince; il <b>mantello a ruota</b> arriva al ginocchio ed è drappeggiato.')]),
 ]),
 dict(id='D5a', arg=5, segs=(159, 186), slides=[
  dict(k=KICK[5], title='Eleonora di Toledo', imgs=[I(A + 's13_2.jpg', 160, 250, 360), I(A + 's13_3.jpg', 162, 250, 220)], cw=780, cards=[
    K(159, 'abito cerimoniale', 'L’abbigliamento femminile cerimoniale raggiunge il vertice del lusso nelle corti fiorentine, tra il <b>1545 e il 1546</b>.'),
    K(160, 'Eleonora di Toledo', 'La granduchessa <b>Eleonora di Toledo</b> sfoggia un abito di seta con motivo a <b>melagrana</b>, in velluto nero su fondo bianco.', 0.45)]),
  dict(k=KICK[5], title='Corpetto, maniche e cuffia', imgs=[I(A + 's14_2.jpg', 169, 320, 300), I(A + 's14_3.jpg', 170, 200, 260)], cw=780, cards=[
    K(164, 'scollatura quadrata', 'Il corpetto è aderente, con linea allungata in vita e <b>profonda scollatura quadrata</b>, velata da una rete dorata.', 0.45),
    K(167, 'maniche staccate', 'Le <b>maniche sono staccate</b> e fissate alle spalle con puntali d’oro e fiocchi; i polsini finiscono con <b>lattughe</b> bianche ricamate in nero.'),
    K(168, 'cuffia', 'I capelli sono raccolti sotto una <b>cuffia</b> che riprende i motivi della scollatura.')]),
  dict(k=KICK[5], title='La camicia', imgs=[I(A + 's15_2.jpg', 172, 190, 240, 0.5), I(A + 's15_3.jpg', 176, 190, 240)], cw=780, cards=[
    K(172, 'camicia', 'La <b>camicia</b> ha un ruolo estetico molto importante nell’abbigliamento femminile del primo ’500.'),
    K(172, 'camicia del 1518', 'Nel <b>1518</b>, la larga camicia bianca ha una generosa scollatura chiusa da un nastro nero e ampie maniche alla napoletana o alla castigliana.', 0.55),
    K(176, 'lattughe o ninfe', 'Più tardi la camicia diventa più sottile e arricciata al collo: le <b>lattughe</b>, dette <b>ninfe</b>.')]),
  dict(k=KICK[5], title='Lo zibellino e le maniche', imgs=[I(A + 's15_4.jpg', 177, 260, 360)], cw=780, cards=[
    K(177, 'zibellino da mano', 'Tra gli ornamenti più esclusivi c’è lo <b>zibellino da mano</b>, una preziosa pelliccia portata sulla spalla.'),
    K(180, 'maniche', 'Le <b>maniche</b> sono l’elemento più mutevole dell’abito: le leggi del decoro vietano di mostrare le braccia nude.')]),
  dict(k=KICK[5], title='Maniche a sbuffo e maniche larghe', imgs=[I(A + 's16_2.jpg', 181, 190, 240), I(A + 's16_3.jpg', 182, 200, 180), I(A + 's17_2.jpg', 184, 190, 240), I(A + 's17_4.jpg', 186, 200, 150)], cw=780, cards=[
    K(181, 'maniche a sbuffo', 'Le <b>maniche a sbuffo</b>, ad attaccatura bassa, sono molto gonfie sulla parte superiore del braccio e aderenti all’avambraccio.'),
    K(184, 'maniche larghe', 'Le <b>maniche larghe</b> derivano dai modelli ad ala e mostrano la ricchezza dei tessuti sottostanti.'),
    K(185, 'sviluppo orizzontale', 'Favoriscono lo <b>sviluppo orizzontale</b> della figura.', 0.55)]),
 ]),
 dict(id='D5b', arg=5, segs=(187, 197), slides=[
  dict(k=KICK[5], title='La Bella Nanni', imgs=[I(A + 's18_2.jpg', 192, 300, 420), I(A + 's19_2.jpg', 192, 200, 270)], cw=780, cards=[
    K(187, 'eleganza veneziana', 'L’<b>eleganza veneziana</b> e la ricercatezza dei dettagli risaltano nei capolavori del tardo ’500.'),
    K(188, 'tagli floreali', 'Le maniche hanno elaborati tagli con motivi floreali.'),
    K(192, 'La Bella Nanni', 'Nel dipinto <b>La Bella Nanni</b> compaiono un velo rettangolare trasparente, una cintura con gioiello e un cordoncino dorato.')]),
  dict(k=KICK[5], title='Merletto e busto di ferro', imgs=[I(A + 's19_3.jpg', 196, 300, 160), I(A + 's19_4.jpg', 197, 220, 300)], cw=780, cards=[
    K(194, 'merletto bianco', 'La scollatura e i polsini sono arricchiti dal <b>candido merletto bianco</b>.', 0.3),
    K(197, 'busto di ferro', 'Sotto la veste, la donna indossa un rigido <b>busto di ferro</b>, visibile in molti musei.')]),
 ]),
 dict(id='D5c', arg=5, segs=(198, 242), slides=[
  dict(k=KICK[5], title='La soprana in raso rosso', imgs=[I(A + 's20_2.jpg', 199, 200, 360), I(A + 's21_2.jpg', 205, 230, 330)], cw=780, cards=[
    K(198, 'soprana in raso rosso', 'La <b>soprana del 1570</b> è in raso rosso, senza maniche e aperta sul davanti.'),
    K(200, 'corpetto con tagli', 'Il corpetto, aderente e appuntito, è decorato da <b>tagli verticali</b> con ricami in filo d’oro.', 0.3),
    K(203, 'orecchini e collana', 'L’abito si arricchisce con <b>orecchini lunghi</b>, una collana corta di perle e una <b>scriminatura centrale</b>.')]),
  dict(k=KICK[5], title='I baragoni o brodoni', imgs=[I(A + 's21_3.jpg', 210, 220, 300), I(A + 's22_2.jpg', 211, 180, 230), I(A + 's22_3.jpg', 213, 250, 190), I(A + 's22_4.jpg', 217, 190, 230)], cw=780, cards=[
    K(210, 'baragoni o brodoni', 'Le spalle e la parte alta delle maniche sono valorizzate dai <b>baragoni o brodoni</b>, rigonfiamenti decorativi.'),
    K(212, 'prima metà del secolo', 'Nella <b>prima metà</b> del secolo sono ampi e occupano quasi tutta la parte superiore del braccio.', 0.75),
    K(213, 'seconda metà del secolo', 'Nella <b>seconda metà</b> hanno un doppio rigonfiamento, poi diventano grossi rulli imbottiti e, a fine secolo, rulli quasi verticali.', 0.3)]),
  dict(k=KICK[5], title='Reti e gorgiere', imgs=[I(A + 's22_5.jpg', 219, 270, 230), I(A + 's22_6.jpg', 221, 190, 250)], cw=780, cards=[
    K(218, 'reti, colletti, gorgiere', 'Il collo e il busto sono protetti e decorati da <b>reti, colletti e gorgiere</b>.'),
    K(221, 'reti', 'Le <b>reti</b>, in filo d’oro, argento o seta colorata, velano le ampie scollature.'),
    K(221, 'gorgiera', 'La <b>gorgiera</b> è un colletto pieghettato a cerchio, detto anche <b>colletto albo</b>.', 0.55)]),
  dict(k=KICK[5], title='I colletti del Cinquecento', imgs=[I(A + 's23_2.jpg', 223, 200, 230), I(A + 's23_3.jpg', 224, 220, 190), I(A + 's23_4.jpg', 224, 190, 250, 0.5)], cw=780, cards=[
    K(223, 'colletto rialzato', 'Il <b>colletto rialzato</b> dietro la nuca è aperto sul davanti.'),
    K(224, 'colletto di velo', 'Il <b>colletto di velo leggero</b> è decorato con catene d’oro.'),
    K(224, 'piccole arricciature', 'Il colletto con <b>piccole arricciature</b> scende sul petto lasciando scoperta la gola.', 0.5)]),
  dict(k=KICK[5], title='Il colletto semplice e la zimarra', imgs=[I(A + 's23_5.jpg', 225, 190, 260), I(A + 's24_2.jpg', 227, 240, 300)], cw=780, cards=[
    K(225, 'colletto semplice', 'Il <b>colletto semplice</b> è in lino bianco, senza ricami o decorazioni.'),
    K(227, 'zimarra', 'La <b>zimarra</b> è la sopravveste più importante del tardo ’500, di derivazione spagnola.'),
    K(229, 'lunga fino ai piedi', 'È lunga fino ai piedi, svasata e molto ampia, con <b>maniche corte o quasi assenti</b>.')]),
  dict(k=KICK[5], title='Acconciature e copricapi', imgs=[I(A + 's24_3.jpg', 233, 220, 270), I(A + 's24_4.jpg', 236, 220, 270)], cw=780, cards=[
    K(233, 'capigliara a turbante', 'La <b>capigliara a forma di turbante</b> è una rete di velluto con piccoli nodi di nastro rossi.'),
    K(236, 'balzo', 'Il <b>balzo</b>, di dimensioni ridotte, è incorniciato da tessuto in oro o seta.')]),
  dict(k=KICK[5], title='Veli e berretta', imgs=[I(A + 's25_2.jpg', 240, 230, 290), I(A + 's25_3.jpg', 241, 230, 290)], cw=780, cards=[
    K(240, 'lungo velo', 'Il <b>lungo velo</b> color avorio copre il capo.'),
    K(241, 'velo finissimo', 'Il <b>velo finissimo</b> è sostenuto da una berretta arretrata e spillato sul petto.')]),
 ]),
 dict(id='D6', arg=6, segs=(243, 250), slides=[
  dict(k=KICK[6], title='Dalla storia alla moda di oggi', imgs=[I(A + 's26_2.jpg', 244, 380, 515)], cw=800, cards=[
    K(243, 'volumi storici', 'I <b>volumi storici</b> delle maniche del ’500 ispirano ancora la moda attuale.'),
    K(244, 'maniche a prosciutto', 'Le ampie <b>maniche a prosciutto</b> e i tagli a sbuffo tornano nell’alta moda tra il <b>2002 e il 2004</b>.')]),
  dict(k=KICK[6], title='I bozzetti di moda', imgs=[I(A + 's27_2.jpg', 246, 380, 500)], cw=800, cards=[
    K(245, 'rielaborazione geometrica', 'La rielaborazione geometrica dei volumi diventa <b>bozzetto di moda</b>.'),
    K(246, 'prima proposta', '<b>Prima proposta</b>: top blu a collo alto con decorazioni floreali, gonna a palloncino blu e calze gialle.'),
    K(247, 'seconda proposta', '<b>Seconda proposta</b>: top nero con volant rossi e gonna a palloncino grigia plissettata, con fodera rossa.')]),
 ]),
]
