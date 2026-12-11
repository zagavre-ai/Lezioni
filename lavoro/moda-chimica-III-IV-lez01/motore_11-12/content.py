from lib import *
S=lambda i:SEGS[i]['inizio']
# Ogni pezzo della prof: (id, t_inizio, t_fine, [slide...]) ; slide=(titolo, kw, [(testo_card, t_orig),...])
def B(x): return x
PEZZI={}
PEZZI['A1']=dict(arg=1,t0=S(5),t1=SEGS[30]['fine'],slides=[
 ('Che cos’è una fibra tessile',['Fibra tessile','Filatura','Tessitura','Feltro'],[
  ('Le fibre tessili sono sostanze che si presentano in natura o vengono prodotte dall’uomo con un aspetto <b>filamentoso</b> o <b>fusiforme</b>, caratterizzate da morfologia, resistenza, elasticità e flessibilità da permetterne la <b>filatura</b> e la <b>tessitura</b>.',S(5)),
  ('Esistono materiali a <b>fibra corta</b> che, pur non essendo adatti alla filatura, possono essere compattati per formare il <b>feltro</b>.',S(10)),
  ('La distinzione fondamentale tra questi materiali avviene in base alla loro <b>origine</b>.',S(12))]),
 ('Le fibre naturali',['Fibre naturali','Fibre animali','Fibre secretive','Fibre vegetali','Cellulosa'],[
  ('Le <b>fibre naturali</b> si trovano in natura sotto forma di filamenti e si classificano in base alla loro derivazione <b>biologica</b> o <b>minerale</b>.',S(16)),
  ('Le <b>fibre animali</b> sono ricavate dal vello di mammiferi, come pecore, capre o camelidi; le <b>fibre secretive</b> sono prodotte da insetti, come il baco da seta, o da molluschi, come il bisso.',S(18)),
  ('Le <b>fibre vegetali</b> sono composte prevalentemente da <b>cellulosa</b> e si distinguono a seconda della parte della pianta da cui provengono.',S(19))]),
 ('Minerali e tecnofibre',['Amianto','Tecnofibre','Man-made','Artificiali','Sintetiche'],[
  ('Esistono anche fibre naturali di origine <b>minerale</b>: l’uso dell’<b>amianto</b> è stato eliminato per la sua tossicità.',S(20)),
  ('Le <b>tecnofibre</b>, o fibre <b>man-made</b>, sono prodotte dall’uomo e si dividono in <b>artificiali</b> e <b>sintetiche</b>.',S(24))]),
 ('Fibre artificiali e sintetiche',['Viscosa','Acetato','Poliesteri','Poliammidi','Acrilici'],[
  ('Le <b>fibre artificiali</b> sono ottenute trasformando materie prime polimeriche già esistenti in natura: di origine vegetale, come <b>viscosa</b> e <b>acetato</b>, o inorganica, come la fibra di vetro e i filamenti metallici.',tf(25,'Le fibre artificiali vengono')),
  ('Le <b>fibre sintetiche</b> sono create con processi di polimerizzazione di composti chimici semplici (idrocarburi): <b>poliesteri</b>, <b>poliammidi</b>, polimeri <b>acrilici</b> e <b>poliuretanici</b>.',S(29))])])
PEZZI['A2a']=dict(arg=2,t0=S(31),t1=SEGS[50]['fine'],slides=[
 ('La struttura polimerica',['Polimero','Macromolecole','Monomeri','Legami covalenti'],[
  ('La fibra tessile è la <b>materia prima</b> che permette di ottenere il tessuto finale.',S(31)),
  ('Le fibre tessili hanno una natura prevalentemente <b>polimerica</b>: sono costituite da <b>macromolecole</b> organiche formate dall’unione di numerosissime unità strutturali elementari.',S(35)),
  ('Queste unità si chiamano <b>monomeri</b> o unità ripetitive e sono legate tra loro da <b>legami covalenti</b>.',tf(36,'Queste unità'))]),
 ('Perché è importante la struttura',['Struttura chimica','Proprietà','Funzionalità'],[
  ('Dalla <b>composizione chimica</b> derivano le proprietà intrinseche del tessuto: se è più elastico, più tenace, più scorrevole o più rigido.',S(37)),
  ('Il nostro focus è la chimica, più che la presentazione visiva ed estetica del tessuto finale.',S(38)),
  ('La capacità di un’unità strutturale di connettersi ad altre unità definisce la <b>funzionalità</b> della fibra.',S(40))]),
 ('Funzionalità e tipi di polimeri',['Bifunzionali','Omopolimero','Copolimero','Copolimeri a blocchi','Copolimeri innestati'],[
  ('Le unità possono essere <b>bifunzionali</b>, <b>trifunzionali</b> o superiori, e influenzano la complessità dell’intera catena.',S(42)),
  ('Con un unico tipo di monomero si parla di <b>omopolimero</b>; con due o più tipi diversi di unità si ha un <b>copolimero</b>.',S(43)),
  ('Nei copolimeri la distribuzione delle unità può essere <b>casuale</b>, a <b>blocchi</b> o <b>innestata</b> su una catena principale di natura differente.',S(44))]),
 ('Massa molecolare e forma',['Massa molecolare','Grado di polimerizzazione','Polimeri lineari','Polimeri ramificati'],[
  ('La <b>massa molecolare</b> media determina le proprietà fisiche e meccaniche e dipende dal <b>grado di polimerizzazione</b>, cioè il numero totale di unità strutturali della macromolecola.',S(46)),
  ('<b>Polimeri lineari</b>: lunghe catene di unità bifunzionali.',tf(47,'Abbiamo i polimeri lineari')),
  ('<b>Polimeri ramificati</b>: catene bifunzionali a cui si attaccano catene laterali più corte, in corrispondenza di unità trifunzionali.',tf(47,'Polimeri ramificati'))]),
 ('Reticolati e legami trasversali',['Polimeri reticolati','Fibre proteiche','Ponti salini','Legami cistinici'],[
  ('<b>Polimeri reticolati</b> o tridimensionali: un reticolo a maglia in cui le catene sono collegate da unità tri- o tetrafunzionali.',tf(48,'Infine abbiamo i polimeri reticolati')),
  ('I polimeri che compongono le fibre tessili possono essere <b>lineari</b> o leggermente <b>ramificati</b>.',tf(49,'I polimeri quindi che vanno')),
  ('Nelle <b>fibre proteiche</b> i legami trasversali chimici sono molto più forti: <b>ponti salini</b> e <b>legami cistinici</b>.',tf(49,'Nel momento in cui parliamo comunque di fibre proteiche'))])])
PEZZI['A2b']=dict(arg=2,t0=S(51),t1=SEGS[62]['fine'],slides=[
 ('Zone cristalline e zone amorfe',['Cristalliti','Zone cristalline','Zone amorfe','Dualità strutturale'],[
  ('L’allineamento ordinato delle catene forma zone con un ordine tridimensionale perfetto, dette <b>cristalliti</b> o <b>zone cristalline</b>.',S(51)),
  ('Le parti in cui le catene restano disordinate costituiscono le <b>zone amorfe</b>.',S(52)),
  ('Questa <b>dualità strutturale</b> è fondamentale per le prestazioni della fibra.',tf(54,'Questa dualità'))]),
 ('Che cosa danno le due zone',['Tenacità','Rigidezza','Flessibilità','Elasticità','Tingibilità'],[
  ('Le <b>zone cristalline</b> conferiscono <b>tenacità</b>, stabilità chimica e <b>rigidezza</b>, opponendosi allo scorrimento delle catene.',tf(54,'Infatti nel momento in cui abbiamo zone cristalline')),
  ('Le <b>zone amorfe</b> garantiscono <b>flessibilità</b>, <b>elasticità</b> e <b>tingibilità</b>.',tf(55,'Le zone amorfe, invece')),
  ('Le zone amorfe sono meno dense e fisicamente più deboli: più solubili e reattive, sono i punti in cui coloranti e reagenti penetrano per primi nella fibra.',S(56))]),
 ('Estrusione, stiramento, cristallinità',['Tecnofibre','Estrusione','Stiramento','Cristallinità'],[
  ('Nelle <b>tecnofibre</b> cristallinità e orientamento molecolare sono accentuati artificialmente durante l’<b>estrusione</b>.',S(57)),
  ('Lo <b>stiramento</b> meccanico obbliga le macromolecole a disporsi parallelamente all’asse della fibra, che viene molto rinforzata.',S(58)),
  ('Un’eccessiva cristallinità aumenta la resistenza, ma rende la fibra rigida, fragile e difficile da lavorare o tingere.',tf(58,'È importante anche sottolineare'))]),
 ('Orientamento nelle fibre naturali',['Orientamento molecolare','Lino','Cotone','Andamento elicoidale'],[
  ('L’<b>orientamento molecolare</b> varia in modo accentuato anche tra le fibre naturali.',tf(59,'Nel momento in cui abbiamo l’orientamento')),
  ('Nel <b>lino</b> le molecole sono disposte parallelamente all’asse.',S(60)),
  ('Nel <b>cotone</b> assumono un andamento <b>elicoidale</b>, che dà maggiore elasticità e una resistenza media.',tf(60,'invece a differenza del lino nel cotone'))])])
PEZZI['A3']=dict(arg=3,t0=S(63),t1=None,t1key=(82,'Quindi la verifica'),slides=[
 ('Quando una sostanza è una fibra',['Fibra tessile','Proprietà specifiche','Lavorabile','Funzionale'],[
  ('Per essere considerata una fibra tessile, una sostanza deve avere un insieme di <b>proprietà specifiche</b>, non solo un aspetto filamentoso.',S(63)),
  ('Le proprietà devono renderla <b>lavorabile</b>, <b>resistente</b> ai processi di trasformazione e <b>funzionale</b> per il consumatore finale.',tf(63,'Nel momento in cui parliamo di classificazione')),
  ('Le proprietà della fibra determinano la qualità del prodotto e la sua destinazione d’uso.',S(65))]),
 ('Le quattro categorie',['Morfologico-organolettici','Lunghezza','Finezza','Lucentezza','Mano'],[
  ('Le proprietà fondamentali delle fibre si dividono in <b>quattro categorie</b>.',tf(68,'Infatti le proprietà fondamentali')),
  ('<b>Caratteri morfologico-organolettici</b>: requisiti dimensionali e sensoriali, come <b>lunghezza</b> e <b>finezza</b>, cioè il diametro della fibra.',S(70)),
  ('A questi si aggiungono la <b>lucentezza</b>, cioè la riflessione della luce sulla superficie, e la <b>mano</b>: sofficità, morbidezza e voluminosità.',tf(70,'A questi poi'))]),
 ('Fisico-meccanici e chimici',['Fisico-meccanici','Igroscopicità','Stabilità termica','Caratteri chimici'],[
  ('<b>Caratteri fisico-meccanici</b>: il comportamento della fibra sotto l’azione di sollecitazioni esterne o di agenti ambientali.',tf(72,'Un’altra categoria fa parte')),
  ('Ne sono esempi l’<b>igroscopicità</b>, cioè la capacità di assorbire l’umidità, e la <b>stabilità termica</b>.',S(74)),
  ('<b>Caratteri chimici</b>: la resistenza e la reattività della fibra verso agenti esterni come basi, acidi e solventi organici.',tf(74,'Un’altra categoria si riferisce'))]),
 ('Chimici, fisiologici e valore',['Lavaggio','Candeggio','Tintura','Caratteri fisiologici','Anallergicità'],[
  ('Conoscere i caratteri chimici serve a determinare i processi di <b>lavaggio</b>, <b>candeggio</b> e <b>tintura</b>.',S(75)),
  ('<b>Caratteri fisiologici</b>: il modo in cui il materiale tessile interagisce con l’organismo umano, per esempio l’<b>anallergicità</b> e la sensazione di caldo o di freddo.',S(76)),
  ('L’equilibrio tra queste categorie definisce il carattere e il <b>valore commerciale</b> di una fibra.',S(79))]),
 ('Le proprietà chimiche',['Agenti chimici','Solventi','Temperatura','Candeggina'],[
  ('Le <b>proprietà chimiche</b> descrivono il comportamento della fibra quando interagisce con agenti chimici e solventi.',S(80)),
  ('Si valuta quanto una fibra regge a una certa temperatura o a un lavaggio e quanto resiste, si scioglie o si degrada con un solvente come la <b>candeggina</b>.',S(81))])])
PEZZI['A4']=dict(arg=4,t0=None,t0key=(82,'Quindi la verifica'),t1=SEGS[112]['fine'],slides=[
 ('I saggi chimici',['Saggi chimici','Reattivi specifici','Solubilità','Variazioni cromatiche'],[
  ('La verifica della composizione di una fibra avviene con i <b>saggi chimici</b>.',tf(82,'Quindi la verifica')),
  ('I saggi chimici sono trattamenti con <b>reattivi specifici</b> a concentrazione controllata, che permettono di identificare la natura della fibra attraverso fenomeni di <b>solubilità</b> o <b>variazioni cromatiche</b>.',S(83)),
  ('Per distinguere le fibre animali da quelle vegetali si usano reattivi che sfruttano la diversa resistenza delle <b>proteine</b> e della <b>cellulosa</b>.',S(84))]),
 ('Saggio alla soda caustica',['Soda caustica','Idrossido di sodio','Fibre proteiche','Cellulosa'],[
  ('<b>Saggio alla soda caustica</b>: si fa bollire la fibra in una soluzione di <b>idrossido di sodio</b>.',tf(85,'esempi in questo caso')),
  ('Le <b>fibre proteiche</b> si sciolgono completamente, mentre la <b>cellulosa</b> e le fibre sintetiche restano inalterate.',S(88)),
  ('Le fibre vegetali lignificate possono andare incontro a <b>ingiallimento</b>.',S(90))]),
 ('Acido solforico e acido nitrico',['Acido solforico','Lana','Acido nitrico','Colorazione gialla'],[
  ('<b>Acido solforico concentrato</b>: scioglie quasi tutte le fibre, tranne la <b>lana</b>.',S(92)),
  ('La lana richiede tempi molto lunghi per essere intaccata: fino a due ore.',S(93)),
  ('<b>Acido nitrico concentrato</b>: provoca una colorazione <b>gialla</b>, senza sciogliere la fibra.',S(94))]),
 ('Seta, fibre vegetali e Schweitzer',['Seta','Fibre vegetali','Reattivo di Schweitzer','Soluzione cuproammoniacale'],[
  ('La <b>seta</b> si scioglie molto lentamente; le fibre vegetali non subiscono alcuna variazione di colore o di stato.',S(96)),
  ('<b>Reattivo di Schweitzer</b>: una soluzione <b>cuproammoniacale</b>.',S(99)),
  ('È in grado di sciogliere la <b>seta</b> e le fibre vegetali, mentre la <b>lana</b> rimane integra.',S(100))]),
 ('Lignina: saggi cromatici',['Saggio iodosolforico','Cellulosa pura','Parti lignificate','Fluoroglucina'],[
  ('Il <b>saggio iodosolforico</b> permette una distinzione marcata: la cellulosa pura si colora di <b>azzurro</b>, le parti lignificate hanno una tinta <b>gialla</b>.',tf(105,'saggio iodosolforico')),
  ('Il saggio alla <b>fluoroglucina</b> è un test cromatico sensibile che dà alla fibra una colorazione <b>rossa</b>.',S(109)),
  ('L’intensità del colore varia secondo la percentuale di <b>lignina</b> presente nella fibra.',S(111))])])
PEZZI['A5a']=dict(arg=5,t0=S(113),t1=SEGS[144]['fine'],slides=[
 ('Perché etichettare',['Etichettatura','Fibre artificiali','Consumatore','Frodi commerciali'],[
  ('L’<b>etichettatura</b> dei prodotti tessili è diventata importante dagli anni ’60, con l’introduzione di molte fibre artificiali e sintetiche.',S(115)),
  ('Era necessaria per dare al consumatore informazioni corrette e precise sul capo che stava acquistando.',S(116)),
  ('L’etichettatura tutela il compratore da possibili <b>frodi commerciali</b> e garantisce <b>trasparenza</b> sulla composizione.',S(118))]),
 ('La normativa italiana',['Legge 883','26 novembre 1973','Elementi identificativi','Etichetta di composizione'],[
  ('In Italia la normativa di riferimento è la <b>legge 883 del 26 novembre 1973</b>, con successive modifiche e integrazioni.',S(119)),
  ('Ogni prodotto tessile commercializzato sul territorio nazionale deve avere <b>elementi identificativi</b> chiari e trasparenti.',S(120)),
  ('La normativa richiede l’<b>etichetta di composizione</b>, che riporta le denominazioni di tutte le fibre componenti il prodotto.',tf(122,'Innanzitutto richiede'))]),
 ('Composizione e responsabile',['Diciture ufficiali','Dati del responsabile','Ordine decrescente','Percentuale'],[
  ('Si devono usare le <b>diciture ufficiali</b> previste dalla legge: i termini non possono essere modificati.',S(123)),
  ('Sono richiesti i <b>dati del responsabile</b>: il nome del produttore, il marchio o il soggetto responsabile della commercializzazione.',tf(123,'Un’altra richiesta')),
  ('Le fibre sono elencate in <b>ordine decrescente di peso</b>, con la <b>percentuale</b> specifica di ogni componente.',S(125))]),
 ('Le regole dell’etichetta',['Marchi registrati','Sinonimi devianti','Operatori del settore','Documenti commerciali'],[
  ('È vietato sostituire i nomi generici delle fibre con <b>marchi registrati</b> o usare <b>sinonimi</b> che possano deviare il consumatore.',S(127)),
  ('Se il prodotto non è venduto al pubblico ma scambiato tra <b>operatori del settore</b>, l’etichetta fisica può essere omessa.',S(130)),
  ('Le informazioni vanno allora riportate nei <b>documenti commerciali</b> di accompagnamento, come fattura o bolla.',S(133))]),
 ('Documenti, parti e fodere',['COMITEXTILE','Più elementi','30% del peso','Fodere'],[
  ('Nei documenti di accompagnamento si usa il <b>codice meccanografico internazionale</b> COMITEXTILE.',tf(141,'Come deve essere attuata')),
  ('Nei capi composti da più elementi con fibre diverse, le parti vanno etichettate separatamente se superano il <b>30% del peso totale</b> del manufatto.',tf(141,'Nel momento in cui invece parliamo di capi')),
  ('Le <b>fodere</b> devono sempre essere etichettate in modo distinto, a prescindere dalla loro incidenza in peso.',S(143))])])
PEZZI['A5b']=dict(arg=5,t0=S(145),t1=SEGS[163]['fine'],slides=[
 ('Le tolleranze',['Tolleranze','Dal 2% al 5%','Fibre naturali di alto pregio'],[
  ('Sono ammesse <b>tolleranze</b> sulle percentuali dichiarate, in genere tra il 2% e il 5%.',S(145)),
  ('Per i prodotti con fibre naturali di alto pregio la situazione può cambiare.',S(147))]),
 ('I marchi di garanzia',['Marchi di garanzia','Facoltativi','Pura Lana Vergine','Seta, cotone, lino'],[
  ('I <b>marchi di garanzia</b> sono facoltativi e attestano uno standard di qualità.',S(149)),
  ('Esempio: <b>Pura Lana Vergine</b> certifica l’uso esclusivo di lana di tosa mai precedentemente lavorata.',S(152)),
  ('Esistono marchi simili anche per la <b>seta</b>, il <b>cotone</b> e il <b>lino</b>.',S(153))]),
 ('L’etichetta di manutenzione',['Manutenzione','Non obbligatoria','Simboli internazionali'],[
  ('I marchi proteggono il prodotto da imitazioni: tutelano il prodotto e anche il compratore.',S(155)),
  ('L’<b>etichetta di manutenzione</b> non è obbligatoria per la legge italiana, ma è molto utilizzata.',S(156)),
  ('Indica se usare la lavatrice o lavare a secco, la temperatura, il candeggio, l’asciugatura e la stiratura, con <b>simboli internazionali</b>.',S(161))])])
PEZZI['A5c']=dict(arg=5,t0=S(164),t1=SEGS[166]['fine']+0.3,slides=[
 ('Che cosa abbiamo visto',['Proprietà tessili','Legislazione italiana','Prossima lezione'],[
  ('Questa lezione ha toccato i punti generali sulle proprietà tessili e la <b>legislazione italiana</b> sull’etichettatura.',S(164)),
  ('Nella prossima lezione vedremo <b>fibra per fibra</b> le caratteristiche, attraverso i saggi.',S(165))])])

PEZZI['A0']=dict(arg=0,t0=S(0),t1=SEGS[4]['fine'],slides=[
 ('Le fibre',['Fibra','Caratteristiche','Proprietà del tessuto'],[
  ('Per capire i diversi tessuti dobbiamo focalizzarci su che cos’è la <b>fibra</b> stessa.',S(0)),
  ('Quali sono le sue <b>caratteristiche</b>? Da queste è più semplice capire le proprietà di un tessuto rispetto a un altro.',S(2)),
  ('La parte principale, la base per capire un tessuto, è la <b>fibra</b>.',S(4))])])
