# card (frasi intere dalle slide del prof). id -> (testo, parole chiave)
def q(s): return s.replace("'","’")
C={}
def add(i,t,k): C[i]=(q(t),k)
add('p1',"**La definizione principale:** il termine indica in modo generico un vincolo naturale o giuridico che unisce due o più persone all'interno di una società.",['parentela','vincolo'])
add('p2',"**La doppia natura del legame:** la parentela antropologica include fattori sia biologici sia culturali, ed è fondata su regole precise.",['biologico','culturale'])
add('p3',"**La discendenza:** rappresenta la relazione lineare che si stabilisce in modo verticale tra genitori e figli.",['discendenza'])
add('p4',"**La collateralità:** indica la relazione tra individui che condividono un antenato comune ma non discendono gli uni dagli altri.",['collateralità'])
add('p5',"**L'affinità:** costituisce la parentela cosiddetta \"affine\" che viene stabilita ufficialmente attraverso l'istituto del matrimonio.",['affinità'])
add('p6',"**La misurazione dei rapporti:** l'unità di misura è il grado, che viene usato sia nel senso comune sia nel diritto per calcolare la vicinanza dei parenti.",['grado'])
add('d1',"**La discendenza indifferenziata:** si tratta del sistema tipico delle società occidentali in cui si tiene conto della parentela sia paterna sia materna.",['indifferenziata'])
add('d2',"**La discendenza unilineare:** in questo caso i diritti, i doveri e i beni si trasmettono esclusivamente attraverso una sola linea di sesso.",['unilineare'])
add('d3',"**La patrilinea:** è la linea maschile che determina la discendenza e regola aspetti formali come la trasmissione del cognome.",['patrilinea'])
add('d4',"**La matrilinea:** è la linea materna che governa il gruppo, come accade nelle note società studiate nelle isole Trobriand.",['matrilinea','Trobriand'])
add('d5',"**L'istituto dell'adozione:** questa pratica dimostra che la parentela è una costruzione sociale, capace di creare legami parificati a quelli biologici.",['adozione'])
add('m1',"**Un fenomeno universale:** il matrimonio trasforma l'accoppiamento in un atto disciplinato, diventando il cardine dell'organizzazione sociale e della cultura.",['matrimonio'])
add('m2',"**Il tabù dell'incesto:** rappresenta il divieto universale di contrarre unioni sessuali e matrimoniali tra individui considerati parenti stretti.",['incesto'])
add('m3',"**L'esogamia:** definisce l'obbligo sociale di scegliere il proprio coniuge al di fuori del proprio gruppo di appartenenza.",['esogamia'])
add('m4',"**L'endogamia:** indica la consuetudine di sposarsi dentro il proprio gruppo, come il matrimonio preferenziale tra cugini.",['endogamia'])
add('m5',"**La monogamia:** consiste nell'unione matrimoniale tra due soli partner per tutta la durata del legame.",['monogamia'])
add('m6',"**La poligamia:** si divide in poliginia, quando un uomo ha più mogli, e poliandria, quando una donna ha più mariti.",['poliginia','poliandria'])
add('e1',"**Oltre il sentimento dell'amore:** il matrimonio è stato storicamente utilizzato come uno strumento per stringere alleanze politiche e calcoli economici.",['alleanze'])
add('e2',"**L'unione tra donne:** viene praticata dai pastori Nuer per dare una discendenza legittima a un uomo che è morto senza eredi.",['Nuer'])
add('e3',"**Il matrimonio con il fantasma:** prevede che una donna sposi lo spirito di un defunto per preservarne il nome e il patrimonio.",['fantasma'])
add('e4',"**La ricchezza della sposa:** consiste nel passaggio di beni materiali dal gruppo dello sposo a quello della sposa.",['ricchezza della sposa'])
add('e5',"**Il servizio per la sposa:** si verifica quando lo sposo presta il proprio lavoro per un periodo presso la famiglia di lei.",['servizio per la sposa'])
add('e6',"**La dote:** rappresenta l'insieme di beni che la sposa porta con sé per contribuire alle spese della nuova famiglia.",['dote'])
add('g1',"**Il superamento del binarismo:** l'antropologia dimostra che la distinzione maschio/femmina va oltre il dato biologico ed è un vero costrutto sociale.",['genere','costrutto sociale'])
add('g2',"**L'identità alternativa in India:** la comunità delle hijra accoglie persone con una identità di genere intermedia che non è né maschile né femminile.",['hijra'])
add('g3',"**La tradizione dei nativi americani:** la figura dei \"due spiriti\" indica individui che riassumono in sé caratteristiche di entrambi i sessi.",['due spiriti'])
add('g4',"**Le vergini giurate in Albania:** si tratta di donne che scelgono la castità per poter assumere legalmente il ruolo sociale e i diritti degli uomini.",['vergini giurate'])
add('r1',"**La trasformazione storica dei ruoli:** la divisione del lavoro e i confini tra compiti maschili e femminili sono cambiati grazie alle riforme sociali.",['ruoli'])
add('r2',"**La persistenza degli stereotipi:** le aspettative sociali rigide resistono ancora oggi all'interno dei percorsi educativi e nel mondo del lavoro.",['stereotipi'])
add('r3',"**La situazione contemporanea:** nonostante i progressi occidentali verso la parità, rimangono forti divari occupazionali e differenze nell'educazione dei giovani.",['parità'])
# slide: (titolo, etichetta, [card])
SL={'p':("Introduzione alla parentela","01 · La parentela",['p1','p2','p3','p4','p5','p6']),
    'd':("Le forme della discendenza","02 · Le forme della discendenza",['d1','d2','d3','d4','d5']),
    'm':("Il matrimonio come istituzione","03 · Il matrimonio",['m1','m2','m3','m4','m5','m6']),
    'e':("Matrimonio, economia e alleanze","03 · Il matrimonio",['e1','e2','e3','e4','e5','e6']),
    'g':("Il genere tra natura e cultura","04 · Il genere",['g1','g2','g3','g4']),
    'r':("L'evoluzione dei ruoli e degli stereotipi","04 · Il genere",['r1','r2','r3'])}
# etichette speciali p3-5
