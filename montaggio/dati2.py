# Argomenti 2-5
def C(seg, anc, html): return (seg, anc, html)
T2 = dict(n=2, titolo='Isole britanniche e Francia', a=44, b=60, slides=[
 dict(t='Gran Bretagna: influenze e prodotti', kw=['Influenze coloniali','Mele e prugne','Gran Bretagna'], cards=[
  C(44,None,"La <b>Gran Bretagna</b> ha avuto influenze <b>coloniali</b>."),
  C(45,None,"Nella sua cultura le tradizioni <b>etniche</b> accompagnano la cucina <b>tradizionale</b>."),
  C(46,None,"I prodotti ortofrutticoli sono molto limitati: soprattutto <b>mele</b> e <b>prugne</b>.")]),
 dict(t='Formaggi e salumi britannici', kw=['Settore caseario','Cheddar','York ham'], cards=[
  C(47,None,"Il settore <b>caseario</b> è tra i più grandi del mondo: è un settore d'<b>eccellenza</b>."),
  C(48,None,"I formaggi: <b>cheddar</b>, <b>stilton</b>, <b>sage derby</b> e <b>gloucester</b>."),
  C(49,None,"Tra i salumi più pregiati troviamo lo <b>York ham</b>.")]),
 dict(t='La colazione e i simboli britannici', kw=['Colazione salata','Porridge','Fish and chips'], cards=[
  C(51,None,"Nella cultura britannica si parla di <b>colazione salata</b>."),
  C(52,None,"Si basa su <b>uova</b>, <b>bacon</b> e <b>fagioli</b>, oppure sul <b>porridge</b> scozzese."),
  C(52,'diciamo i simboli',"I simboli della gastronomia britannica: il <b>fish and chips</b> e l'arrosto della domenica, il <b>Sunday roast</b>.")]),
 dict(t='Francia: identità regionale', kw=['Cucina del Sud','Olio d\'oliva','Centro-Nord'], cards=[
  C(53,None,"La cucina <b>francese</b> si divide a seconda dell'<b>identità regionale</b>."),
  C(53,'una cucina del',"Il <b>Sud</b> è influenzato dal <b>Mediterraneo</b>, con l'uso dell'<b>olio d'oliva</b>."),
  C(55,None,"Il <b>Centro-Nord</b> si basa su <b>burro</b>, <b>formaggi</b> e <b>carni</b>.")]),
 dict(t='Francia: prodotti e piatti', kw=['Baguette','Formaggi DOP','Foie gras'], cards=[
  C(56,None,"Simbolo della nazione è la <b>baguette</b>, insieme al <b>pain au chocolat</b>."),
  C(56,'tra i numerosi',"Tra i numerosi formaggi <b>DOP</b> francesi: <b>brie</b>, <b>camembert</b>, <b>roquefort</b> e <b>reblochon</b>."),
  C(60,None,"Piatti celebri: il <b>foie gras</b>, le <b>escargot</b>, la <b>soupe à l'oignon</b> e la <b>bouillabaisse</b>.")]),
])
T3 = dict(n=3, titolo='Mitteleuropa e Nord Europa', a=61, b=86, slides=[
 dict(t='Germania e Austria', kw=['Origini contadine','Birra','Wurstel'], cards=[
  C(62,None,"La cucina <b>tedesca</b> e <b>austriaca</b> ha origini <b>contadine</b> e sapori molto <b>decisi</b>."),
  C(63,None,"Entrambi i paesi sono simboli importanti nella produzione della <b>birra</b>."),
  C(64,None,"I <b>salumi</b> sono l'alimento principale, in particolare i <b>wurstel</b>.")]),
 dict(t='Nord di Germania e Austria', kw=['Pesce affumicato','Patate','Crauti'], cards=[
  C(66,None,"Nelle regioni del <b>Nord</b> di entrambi i paesi si consuma molto pesce <b>affumicato</b> o <b>marinato</b>."),
  C(67,'ma anche',"Si consumano anche <b>patate</b> e <b>crauti</b>."),
  C(68,None,"Tra i pasti tipici dobbiamo ricordare la <b>Frittatensuppe</b>.")]),
 dict(t='Piatti di carne', kw=['Tafelspitz','Wiener Schnitzel','Selvaggina'], cards=[
  C(69,None,"Poi altri piatti di carne, tra cui il <b>Tafelspitz</b> e la <b>Wiener Schnitzel</b>."),
  C(71,None,"Altre preparazioni fanno riferimento alla <b>selvaggina</b>, una carne a cui nel Mediterraneo siamo meno abituati.")]),
 dict(t='Nord Europa: la Nordic cuisine', kw=['Nordic cuisine','Danimarca','Smørrebrød'], cards=[
  C(73,None,"Per i paesi del <b>Nord Europa</b> parliamo di <b>Nordic cuisine</b>, la cucina nordica."),
  C(75,None,"Una tradizione di piatti poco fantasiosi, ma molto <b>leggera</b> e anche un po' <b>creativa</b>."),
  C(76,None,"In <b>Danimarca</b> la tradizione si costruisce sulle tartine chiamate <b>smørrebrød</b>.")]),
 dict(t='Danimarca, Svezia e Scandinavia', kw=['Pane di segale','Tentazione di Jansson','Pesce'], cards=[
  C(77,None,"Sono fette di <b>pane di segale</b> con il burro spalmato e salmone, caviale, patè di fegato, filetti di trota o aringa."),
  C(79,None,"In <b>Svezia</b> c'è la <b>tentazione di Jansson</b>: gratin di patate con cipolla, pangrattato e piccoli pesci chiamati <b>spratti</b>."),
  C(79,'In ogni caso',"In <b>Scandinavia</b> l'alimento principale è il <b>pesce</b>: salmone, merluzzo e aringhe.")]),
 dict(t='Islanda', kw=['Carne salata','Pesce fermentato','Skyr'], cards=[
  C(81,None,"In <b>Islanda</b> si usano carne <b>salata</b>, pesce <b>essiccato</b> e pesce <b>fermentato</b>."),
  C(83,None,"Molto usata la <b>selvaggina</b> locale: la <b>pulcinella di mare</b> e la <b>renna</b>."),
  C(84,None,"Altri prodotti: lo <b>skyr</b>, formaggio al latte fermentato, e le frittelle <b>astapurpungur</b>.")]),
 dict(t='Repubbliche Baltiche', kw=['Influenze tedesche','Maiale','Crauti'], cards=[
  C(85,None,"Nelle <b>Repubbliche Baltiche</b> la gastronomia è influenzata da altri paesi, come la Germania, la Polonia e la Russia."),
  C(86,None,"Si consumano molta carne di <b>maiale</b> e <b>crauti</b>, e ortaggi come <b>cavoli</b>, <b>barbabietole</b> e <b>patate</b>.")]),
])
T4 = dict(n=4, titolo='Cibo e religioni, cucina slava', a=87, b=126, slides=[
 dict(t='Tradizioni, piatti e ingredienti', kw=['Piatti simbolo','Ingredienti','Clima'], cards=[
  C(87,None,"Ogni tradizione gastronomica ha dei <b>piatti</b> che identificano una nazione in un determinato territorio."),
  C(89,None,"Conta anche la vastità degli <b>ingredienti</b> che possono essere utilizzati."),
  C(90,None,"Animali, verdure, ortaggi e frutta dipendono dal <b>clima</b> e dal <b>territorio</b>.")]),
 dict(t='La globalizzazione', kw=['Globalizzazione','Flussi migratori','Precetti religiosi'], cards=[
  C(92,None,"Al giorno d'oggi abbiamo comunque una <b>globalizzazione</b>."),
  C(94,None,"Abbiamo conosciuto altre culture gastronomiche, ma anche culture dal punto di vista <b>politico</b>, <b>culturale</b> e <b>religioso</b>."),
  C(97,None,"I <b>flussi migratori</b> hanno portato la conoscenza delle religioni e dei loro <b>precetti religiosi</b>.")]),
 dict(t='Religioni e alimentazione', kw=['Precetti','Religioni in Italia','Abitudini alimentari'], cards=[
  C(99,None,"Nella <b>religione</b> ci sono precetti legati all'<b>alimentazione</b> stessa."),
  C(101,None,"In Italia abbiamo una popolazione di <b>cristiani</b>, <b>musulmani</b>, <b>ebrei</b>, <b>induisti</b> e <b>buddhisti</b>."),
  C(103,None,"In Italia serve particolare attenzione alle <b>abitudini alimentari</b> che derivano dai precetti religiosi.")]),
 dict(t='Divieti e interculturalità', kw=['Divieti specifici','Interculturalità','Cibo sacro'], cards=[
  C(105,None,"Sono subentrati anche dei <b>divieti specifici</b> per la religione di riferimento."),
  C(107,None,"Un campo culinario legato a religione e cultura deve garantire l'<b>interculturalità</b>."),
  C(109,None,"Nelle diverse religioni il cibo viene donato da Dio e diventa automaticamente <b>sacro</b>.")]),
 dict(t='Russia: due gastronomie', kw=['Area slava','Aristocratica','Popolare'], cards=[
  C(113,None,"Per la <b>Russia</b> parliamo di un'area slava con due categorie: <b>gastronomia aristocratica</b> e <b>gastronomia popolare</b>."),
  C(115,None,"La gastronomia <b>aristocratica</b> ha un'influenza <b>francese</b>: il <b>caviale</b> e il <b>filetto alla Stroganoff</b>."),
  C(116,None,"Altri piatti aristocratici: il <b>risotto allo zafferano</b> e i piatti della <b>tradizione classica</b>.")]),
 dict(t='Russia: gastronomia popolare', kw=['Piatti umili','Panna acida','Rafano'], cards=[
  C(117,'popolare invece',"La gastronomia <b>popolare</b> ha piatti molto più <b>umili</b> e preparazioni più <b>semplici</b>."),
  C(118,None,"I prodotti caratteristici: <b>panna acida</b>, <b>aceto</b>, <b>rafano</b>, <b>paprika</b> e <b>zenzero</b>."),
  C(118,'mentre',"Tra gli ortaggi: <b>cipolla</b>, <b>patate</b>, <b>cavolo</b> e <b>cetrioli</b>.")]),
 dict(t='Russia: carni, pesci e piatti simbolo', kw=['Storione','Blinis','Borscht'], cards=[
  C(119,None,"Le carni utilizzate sono quelle di <b>maiale</b> e di <b>bovino</b>."),
  C(120,None,"Si usano pesci d'<b>acqua dolce</b>, come lo <b>storione</b>."),
  C(121,None,"Tra i piatti simbolo: i <b>blinis</b>, serviti con panna acida o caviale, e la zuppa <b>borscht</b> di carne e barbabietole.")]),
 dict(t='Polonia e penisola balcanica', kw=['Pierogi','Sarmale','Ćevapčići'], cards=[
  C(122,None,"In <b>Polonia</b> troviamo i <b>pierogi</b>: tortellini di pasta con ripieno dolce o salato."),
  C(123,None,"Altre specialità: il <b>kulibiac</b> di salmone, le polpette di pollo <b>pojarski</b> e gli involtini <b>sarmale</b>."),
  C(124,None,"Nella penisola <b>balcanica</b> troviamo i <b>ćevapčići</b>: polpettine di carne speziata cotte alla <b>brace</b>.")]),
])
T5 = dict(n=5, titolo="L'area mediterranea", a=127, b=155, slides=[
 dict(t='Le tre aree del Mediterraneo', kw=['Area europea','Area asiatica','Area nordafricana'], cards=[
  C(127,None,"Il territorio <b>mediterraneo</b> è molto vasto. L'<b>area europea</b>: Spagna, Francia del Sud, costa croata, Italia, costa albanese e Grecia."),
  C(129,None,"L'<b>area asiatica e medio-orientale</b>: Turchia, Israele e Libano."),
  C(129,'nordafricana quindi',"L'<b>area nordafricana</b>: Egitto, Libia, Algeria, Tunisia e Marocco.")]),
 dict(t='Storia e religioni del Mediterraneo', kw=['Influenze culturali','Cristianesimo','Islam'], cards=[
  C(130,None,"Le nazioni sono diverse tra loro, ma accomunate nel corso della storia dalle <b>influenze culturali</b>."),
  C(132,None,"Le culture dominanti: <b>greca</b>, <b>romana</b>, <b>ottomana</b> e <b>araba</b>."),
  C(133,None,"Dal punto di vista religioso: <b>cristianesimo</b>, <b>ebraismo</b> e <b>islam</b>, tre confessioni <b>monoteiste</b>.")]),
 dict(t='Prodotti e pane', kw=['Olio e olive','Cereali e legumi','Pita'], cards=[
  C(135,None,"Accomunano queste culture l'<b>olio extravergine d'oliva</b>, le <b>olive</b> e la <b>frutta secca</b>: fichi, datteri e pistacchi."),
  C(138,None,"La dieta si basa su <b>cereali</b> e <b>legumi</b>."),
  C(139,None,"Molto usato il <b>pane</b>, come la <b>pita</b>, utilizzata come cucchiaio per raccogliere il cibo.")]),
 dict(t='Carne e pesce', kw=['Maiale','Ovini e caprini','Mezedes'], cards=[
  C(141,None,"Il <b>maiale</b> è ridimensionato, perché dipende dalla <b>religione</b>; ovini, bovini e caprini sono molto più diffusi."),
  C(142,None,"Il <b>pesce</b> si trova soprattutto nelle <b>zone costiere</b>."),
  C(143,None,"Piatti tipici: i <b>mezedes</b>, antipasti con creme spalmabili a base di <b>yogurt e cetrioli</b> o di <b>melanzane e carne</b>.")]),
 dict(t='Carni, falafel e carboidrati', kw=['Souvlaki','Gyros kebab','Bulgur'], cards=[
  C(145,None,"Tra le carni: gli spiedini alla brace, il <b>gyros kebab</b>, cotto su uno spiedo posto in <b>verticale</b>."),
  C(147,None,"Altre specialità: l'<b>hummus di ceci</b>, il <b>falafel</b> e le polpette di carne chiamate <b>koftas</b>."),
  C(148,None,"I carboidrati: il <b>bulgur</b>, grano duro frantumato, e il <b>couscous</b>.")]),
 dict(t='Couscous e tajine', kw=['Couscous','Tajine','Terracotta'], cards=[
  C(149,None,"Il <b>couscous</b> è una semola di frumento cotta a <b>vapore</b>, accompagnata da verdure, legumi o carni."),
  C(150,None,"In <b>Nordafrica</b> c'è il <b>tajine</b>: uno stufato di carne o pesce cotto molto lentamente."),
  C(151,None,"Si cuoce in un recipiente di <b>terracotta</b>, che mantiene il calore anche oltre i tempi di cottura.")]),
 dict(t='Terracotta e pasticceria', kw=['Terracotta','Makroud','Baklavas'], cards=[
  C(152,None,"Quando si spegne il fuoco, la <b>terracotta</b> continua a cuocere il cibo."),
  C(154,None,"Per la <b>pasticceria</b>: i <b>makroud</b>, semola con datteri, i <b>kataifi</b> e l'<b>halva</b>, pasta di sesamo."),
  C(155,'baclavas',"Oppure i <b>baklavas</b>: pasta a filo e frutta secca.")]),
])
