# Contenuti della lezione 11 · I maestri dell'architettura moderna (solo dal materiale del docente: slide, parlato, mappa, domande)
import json
TITOLO="I maestri dell'architettura moderna"
ARG=["Razionalismo e Funzionalismo","Mies van der Rohe e la nuova bellezza","Le Corbusier e la razionalità del progetto","Frank Lloyd Wright e l'Architettura Organica","Alvar Aalto e il Funzionalismo finlandese"]
IMG='/tmp/claude-0/s/935009257754/scratchpad/w/build/img/'
K1=['Razionalismo','Funzionalismo','Standardizzazione','Hufeisensiedlung','Efficienza economica']
K2=['Mies van der Rohe','Padiglione tedesco','Travertino e vetro','Meno è meglio','Casa Tugendhat']
K3=['Le Corbusier','Casa Dom-Ino','I cinque punti','Pilotis (pilastri)','Villa Savoye']
K4=['Frank Lloyd Wright','Architettura organica','Prairie Houses','Robie House','Fallingwater']
K5=['Alvar Aalto','Funzionalismo finlandese','Villa Mairea','Materiali naturali','Casa nel bosco']
# a,b = secondi dell'originale (prima e ultima parola del pezzo). blocks in ordine di tempo:
# ('cards', titolo, parole_chiave, [(t, testo)...])   ('img', titolo, parole_chiave, [(t, chiave_immagine, didascalia)...])
PEZZI=[
 dict(id='T1',n=1,a=30.5,b=297.92,blocks=[
  ('img',"Il complesso residenziale di Berlino",K1,[(30.5,'hufe_full',"Bruno Taut e Martin Wagner, Hufeisensiedlung, 1925-33, Berlino")]),
  ('cards',"Razionalismo e Funzionalismo",K1,[
    (104.4,"Il razionalismo, l'architettura razionalista: di che cosa si sta parlando?"),
    (109.0,"Il movimento moderno e l'architettura organica rappresentano le due principali correnti del Novecento."),
    (118.7,"Hanno ridefinito il modo di concepire l'abitare attraverso figure come Mies van der Rohe, Le Corbusier, Frank Lloyd Wright e Alvar Aalto."),
    (134.3,"Nella pianificazione urbana razionalista ha un ruolo pionieristico il complesso residenziale progettato a Berlino da Bruno Taut e Martin Wagner, tra il 1925 e il 1933.")]),
  ('img',"Il complesso residenziale di Berlino",K1,[(165.0,'hufe_zoom',"Hufeisensiedlung: gli edifici disposti a ferro di cavallo")]),
  ('cards',"Il complesso residenziale di Berlino",K1,[
    (168.7,"Questa realizzazione è una risposta concreta alle urgenze sociali dell'industrializzazione e incarna i principi del razionalismo e del funzionalismo."),
    (187.8,"Li applica alla scala di quartiere, non solo di un edificio."),
    (190.4,"L'impianto planimetrico si distingue per l'iconica disposizione a ferro di cavallo degli edifici."),
    (198.3,"Una scelta geometrica rigorosa, che ottimizza lo spazio residenziale e crea una corte interna protetta e una forte coesione comunitaria."),
    (211.3,"L'architettura adotta volumetrie pulite ed essenziali, escludendo ogni decorazione superflua in nome della standardizzazione costruttiva e dell'efficienza economica."),
    (224.9,"Sono moduli tutti uguali, pensati razionalmente per ridurre l'impatto economico e dare uno standard costruttivo generale.")]),
  ('cards',"Razionalismo e Funzionalismo",K1,[
    (246.9,"Nasce l'architettura moderna. Che cosa significa razionalismo? Razionalizzare i costi, gli spazi e rendere tutto molto omogeneo, per renderlo funzionale."),
    (257.2,"Questa è, in due parole, la definizione di razionalismo e di funzionalismo."),
    (264.8,"Si cerca di razionalizzare l'architettura e di non renderla floreale alla Liberty, borghese o aristocratica, come i palazzi principeschi ottocenteschi."),
    (288.1,"È la base che architetti come Mies van der Rohe hanno inaugurato e nella quale hanno creduto.")]),
 ]),
 dict(id='T2',n=2,a=298.37,b=685.19,blocks=[
  ('cards',"Mies van der Rohe e la nuova bellezza",K2,[
    (298.4,"Si parte da Mies van der Rohe con il Padiglione tedesco per l'Esposizione di Barcellona, progettato nel 1929."),
    (320.4,"La Germania è ancora quella della Repubblica, del Parlamento e del pluripartitismo, non ancora quella di Hitler."),
    (333.7,"Mies porta il suo razionalismo e il suo funzionalismo, che vengono dal mondo della Bauhaus tedesca e hanno legami con il gruppo De Stijl di Mondrian."),
    (362.7,"Questo padiglione incarna il manifesto estetico della purezza geometrica e del «less is more»: meno è meglio.")]),
  ('img',"Il Padiglione tedesco di Barcellona",K2,[
    (376.4,'pad_full',"Padiglione tedesco, Barcellona, 1929: esterno, disegno assonometrico e interno"),
    (399.5,'pad_ext',"L'esterno, con lo specchio d'acqua rettangolare"),
    (462.0,'pad_plan',"Pianta a spazio libero di 17×53 metri"),
    (497.0,'pad_int',"L'interno: marmo, travertino, vetro e la Poltrona Barcellona"),
    (522.0,'pad_ext',"Lo specchio d'acqua davanti al padiglione")]),
  ('img',"Casa Tugendhat a Brno",K2,[
    (546.0,'tug_ext',"Mies van der Rohe, Casa Tugendhat, 1928-30, Brno: facciata sul giardino"),
    (596.0,'tug_liv',"Il soggiorno: un ambiente unico e fluido, con la grande vetrata"),
    (644.0,'tug_pl',"Sezione e pianta del piano principale")]),
 ]),
 dict(id='T3',n=3,a=687.88,b=974.37,blocks=[
  ('cards',"Le Corbusier e la razionalità del progetto",K3,[
    (687.9,"Ci spostiamo in Francia, con Le Corbusier."),
    (695.0,"In Francia, parallelamente, Le Corbusier codifica i canoni del movimento moderno."),
    (710.0,"Sulla scia del Bauhaus evoluto di Mies van der Rohe, tutto torna: progetta Villa Savoye, a Poissy.")]),
  ('img',"Villa Savoye a Poissy",K3,[(731.5,'sav_ext',"Le Corbusier, Villa Savoye, 1928-31, Poissy: esterno")]),
  ('cards',"La casa-tipo e la città",K3,[
    (752.6,"Le Corbusier concepisce l'abitazione come una struttura industriale prodotta in serie, studiando prototipi economici come la Casa Dom-Ino."),
    (764.0,"Il suo obiettivo è garantire requisiti minimi di spazio, luce e funzionalità: ecco il funzionalismo."),
    (775.0,"L'architetto estende la razionalizzazione alla scala cittadina, con progetti utopici come la città per 3 milioni di abitanti."),
    (784.2,"In queste visioni propone ampie aree verdi, arterie stradali efficienti e grattacieli per uffici e residenze."),
    (796.0,"È lo stesso concetto del complesso residenziale di Berlino, applicato ora in Germania, ora in Francia."),
    (809.0,"I cinque punti della nuova architettura: nel 1926 Le Corbusier stabilisce le regole fondamentali per il cemento armato."),
    (818.0,"I pilotis, pilastri che sollevano la casa, il tetto giardino, la pianta libera, la facciata libera e la finestra a nastro.")]),
  ('cards',"L'esempio di Villa Savoye",K3,[
    (833.9,"Villa Savoye mette in pratica tutti e cinque i punti teorizzati."),
    (839.0,"L'edificio appare come un parallelepipedo bianco sospeso su esili colonne cilindriche.")]),
  ('img',"Villa Savoye a Poissy",K3,[
    (848.0,'sav_ext',"Villa Savoye: il parallelepipedo bianco sospeso sui pilotis"),
    (870.0,'sav_axo',"Assonometria: i pilotis, la facciata libera, le finestre a nastro, il tetto-terrazzo"),
    (902.0,'sav_ter',"Il tetto terrazzo con il solarium e il giardino pensile"),
    (938.0,'sav_ramp',"La rampa e la scala a chiocciola: una continua passeggiata architettonica"),
    (955.5,'sav_liv',"Gli interni, con la finestra a nastro")]),
 ]),
 dict(id='T4',n=4,a=974.89,b=1400.58,blocks=[
  ('cards',"Frank Lloyd Wright e l'Architettura Organica",K4,[
    (975.0,"E poi andiamo oltreoceano, in America, con Frank Lloyd Wright e l'architettura organica."),
    (989.0,"Wright propone negli Stati Uniti una visione alternativa, integrata con l'ambiente naturale."),
    (1024.0,"Dobbiamo realizzare un'esperienza domestica nella natura e portare la natura all'interno della casa."),
    (1052.0,"L'ambiente naturale deve essere integrato all'architettura: per questo si parla di architettura organica."),
    (1062.0,"L'edificio non deve imporsi sull'ambiente, ma crescere in armonia con esso, come un organismo vivente.")]),
  ('img',"La Robie House a Chicago",K4,[
    (1083.0,'robie_ext',"Frank Lloyd Wright, Robie House, 1909-10, Chicago: esterno"),
    (1144.0,'robie_int',"Lo spazio fluido e continuo attorno al grande camino centrale"),
    (1159.0,'robie_pl',"Piante: i locali di servizio al piano terra, la zona giorno al piano superiore")]),
  ('cards',"Fallingwater, la casa sulla cascata",K4,[
    (1177.0,"Sulla scia della Robie House, Wright costruisce per Edgar Kaufmann, in Pennsylvania, Fallingwater: la casa sulla cascata."),
    (1199.3,"È considerata il simbolo dell'architettura organica di Wright: lo spazio esterno entra nella casa.")]),
  ('img',"Fallingwater",K4,[
    (1229.0,'fall_main',"Frank Lloyd Wright, Fallingwater, 1936-38, Mill Run (Pennsylvania)"),
    (1287.0,'fall_low',"La scala della casa si intreccia ai muri e all'ambiente circostante"),
    (1308.0,'fall_int',"Il grosso salone centrale: non ci sono stanze"),
    (1343.0,'fall_main',"La casa è posizionata direttamente sopra la cascata del torrente"),
    (1361.0,'fall_int',"Vetrate continue e angoli trasparenti, pavimento in pietra"),
    (1380.0,'fall_low',"Le terrazze esterne bilanciano le stanze interne")]),
 ]),
 dict(id='T5',n=5,a=1401.0,b=1577.44,blocks=[
  ('cards',"Alvar Aalto e il Funzionalismo finlandese",K5,[
    (1401.0,"In Europa si ritorna, nell'Europa del Nord, con Alvar Aalto e il funzionalismo finlandese."),
    (1416.4,"È un grande ritorno all'Europa, ma la lezione di Frank Lloyd Wright e della sua architettura organica fa scuola."),
    (1463.4,"Alvar Aalto progetta Villa Mairea a Noormarkku, in Finlandia, nel 1937.")]),
  ('img',"Villa Mairea",K5,[
    (1474.0,'mair_ext',"Alvar Aalto, Villa Mairea, 1937-39, Noormarkku (Finlandia)"),
    (1481.0,'mair_pl',"Pianta a L: una corte semiaperta rivolta verso la foresta, con piscina e sauna"),
    (1508.0,'mair_ext',"Materiali naturali e caldi: legno, pietra e mattone intonacato"),
    (1520.0,'mair_int',"Il soggiorno dialoga con la natura attraverso grandi vetrate"),
    (1555.0,'mair_ext',"Villa Mairea: una dimensione intima, psicologica e profondamente umana")]),
 ]),
]
APPROF={
 'T1':("Un quartiere pensato come una macchina per abitare bene",[
   (0,"Un quartiere razionale: Berlino, 1925-1933",'hufe_full',"Bruno Taut e Martin Wagner, Hufeisensiedlung"),
   (2,"Hufeisen vuol dire «ferro di cavallo»: la forma degli edifici",'hufe_zoom',"La corte interna protetta"),
   (3,"Una scelta geometrica rigorosa: più spazio e più comunità",'hufe_zoom',"La corte interna protetta"),
   (4,"Volumetrie pulite, senza decorazioni: standardizzazione ed efficienza",'hufe_full',"Hufeisensiedlung, Berlino"),
   (5,"Il razionalismo applicato alla scala del quartiere",'hufe_full',"Hufeisensiedlung, Berlino")]),
 'T2':("Meno è meglio: il Padiglione tedesco",[
   (1,"Barcellona, 1929: la purezza geometrica di Mies van der Rohe",'pad_ext',"Padiglione tedesco, esterno"),
   (2,"Basamento in travertino di 17×53 metri",'pad_plan',"Pianta del padiglione"),
   (3,"8 sottili pilastri in acciaio cromato a sezione cruciforme",'pad_plan',"Pianta del padiglione"),
   (4,"Pareti libere, non portanti: marmo verde, travertino e vetro",'pad_int',"L'interno con la Poltrona Barcellona"),
   (5,"Specchi d'acqua: interno ed esterno in un flusso continuo",'pad_ext',"Padiglione tedesco, esterno")]),
 'T3':("I cinque punti e Villa Savoye",[
   (1,"1926: le regole per il cemento armato",'sav_axo',"Assonometria di Villa Savoye"),
   (2,"Pilotis (pilastri) e tetto giardino",'sav_axo',"Assonometria di Villa Savoye"),
   (4,"Pianta libera e facciata libera",'sav_pl',"Piante di Villa Savoye"),
   (6,"Finestra a nastro: illumina gli interni",'sav_ext',"Villa Savoye, esterno"),
   (7,"Villa Savoye, a Poissy: tutti i punti",'sav_ext',"Villa Savoye, esterno"),
   (8,"Rampa e scala a chiocciola",'sav_ramp',"La rampa")]),
 'T4':("Fallingwater, la casa sulla cascata",[
   (0,"Fallingwater: la casa sulla cascata",'fall_main',"Fallingwater, Mill Run (Pennsylvania)"),
   (1,"1936: un rifugio per il fine settimana di Edgar Kaufmann",'fall_main',"Fallingwater, Mill Run (Pennsylvania)"),
   (2,"La casa sorge direttamente sopra la cascata",'fall_main',"Fallingwater, Mill Run (Pennsylvania)"),
   (3,"Piani in cemento armato a sbalzo, ancorati a una torre di pietra",'fall_low',"Fallingwater, i terrazzamenti"),
   (4,"Vetrate continue: dentro e fuori senza barriera visiva",'fall_int',"Il soggiorno"),
   (6,"Il culmine del pensiero organico di Wright",'fall_main',"Fallingwater, Mill Run (Pennsylvania)")]),
 'T5':("La casa nel bosco: Villa Mairea",[
   (1,"1937, Noormarkku (Finlandia): Villa Mairea di Alvar Aalto",'mair_ext',"Villa Mairea, esterno"),
   (2,"Pianta a L: una corte semiaperta verso la foresta",'mair_pl',"Pianta di Villa Mairea"),
   (3,"Funzionalismo e tradizione locale: legno, pietra, mattone",'mair_ext',"Villa Mairea, esterno"),
   (4,"Il soggiorno e i pilastri come tronchi del bosco",'mair_int',"Il soggiorno"),
   (5,"Un ambiente intimo, psicologico e profondamente umano",'mair_int',"Il soggiorno")]),
}
PILL={
 'T1':["All'inizio del Novecento nasce l'architettura moderna, che risponde alle esigenze della società industriale e urbana","Le forme e i volumi nascono dalla funzione dell'edificio","Standardizzazione ed efficienza economica guidano il progetto","Riviste, saggi e i CIAM (Congressi internazionali di architettura moderna) diffondono queste idee","Nasce l'International Style, fondato su regolarità e geometria"],
 'T2':["La forma è legata ai compiti pratici: i primi progetti sono grattacieli di vetro con struttura a scheletro metallico","Il Padiglione tedesco di Barcellona poggia su un basamento in travertino","Una lastra rettangolare in cemento armato è sorretta da 8 pilastri d'acciaio cromato","Le pareti libere creano spazi aperti: interno ed esterno fluiscono l'uno nell'altro","Marmo verde, acciaio cromato, vetro e la Poltrona Barcellona"],
 'T3':["La casa è una struttura industriale prodotta in serie, come la Casa Dom-Ino","La pianificazione urbana arriva alla città per 3 milioni di abitanti","Nel 1926 Le Corbusier stabilisce i cinque punti della nuova architettura","Pilotis (pilastri), tetto giardino, pianta libera, facciata libera e finestra a nastro","Villa Savoye, a Poissy, li mette tutti in pratica"],
 'T4':["La modernità americana nasce lontano dalla metropoli, ispirata dalla natura","L'architettura organica cresce in armonia con l'ambiente, come un organismo vivente","Le Prairie Houses (case della prateria) hanno linee orizzontali e spazi attorno a un camino centrale","Fallingwater, del 1936, sorge sopra una cascata","Piani in cemento armato a sbalzo, ancorati a una torre di pietra arenaria"],
 'T5':["Aalto unisce le tendenze europee con la tradizione della Scandinavia","Al centro del progetto ci sono i bisogni psicologici ed emotivi della persona","Il Sanatorio di Paimio orienta i padiglioni alla luce del sole e usa colori rilassanti, come il giallo nei corridoi","Villa Mairea fonde forme moderne con legno e pietra locale","I pilastri del soggiorno richiamano il ritmo degli alberi"],
}
GLOSS=[("Razionalismo","L'architettura si fonda sull'efficienza e sulla razionalizzazione."),
 ("Funzionalismo","Le forme e i volumi dipendono dalla funzione dell'edificio."),
 ("International Style","Stile internazionale, basato su regolarità e geometria."),
 ("CIAM","Congressi internazionali di architettura moderna."),
 ("Pilotis","Pilastri che sollevano la casa da terra."),
 ("Pianta libera","Pianta non vincolata da muri portanti."),
 ("Finestra a nastro","Finestra continua che illumina uniformemente gli interni."),
 ("Architettura organica","L'edificio cresce in armonia con l'ambiente, come un organismo vivente."),
 ("Prairie Houses","Case della prateria, con linee orizzontali."),
 ("Sbalzo","Parte di struttura che sporge senza appoggio sotto.")]
MAPPE={
 'M1':dict(title="Quali sono i maestri dell'architettura moderna?",boxes={
   'B1':(700,262,520,100,'pesca',"Architettura moderna"),
   'B2':(310,440,1300,170,'paglierino',"**Mies van der Rohe e Le Corbusier**\nforme e volumi in base alla funzione dell'edificio"),
   'B3':(90,730,540,215,'menta',"**Padiglione tedesco di Barcellona**\nVan der Rohe"),
   'B4':(690,700,540,265,'menta',"Frank Lloyd Wright\nArchitettura organica\n**Prairie Houses**\n**Fallingwater**"),
   'B5':(1290,700,540,265,'menta',"Le Corbusier:\n**I cinque punti;**\n**Casa Dom-Ino**\n**Villa Savoye**")},
  arrows={'A1':(960,364,960,436),'A2':(560,614,400,726),'A3':(960,614,960,696),'A4':(1360,614,1520,696)},
  order=[('B1',None),('B2','A1'),('B3','A2'),('B4','A3'),('B5','A4')],voce='MAPPA'),
}
QUIZ={
 'T1':[("Che cosa vuol dire, in architettura, razionalizzare?",["Razionalizzare i costi e gli spazi per rendere gli edifici funzionali","Decorare gli edifici con elementi floreali","Imitare i palazzi principeschi dell'Ottocento","Costruire soltanto con la pietra"]),
       ("Quale disposizione hanno gli edifici dell'Hufeisensiedlung di Berlino?",["A ferro di cavallo","A croce","A stella","A griglia quadrata"]),
       ("Chi progetta l'Hufeisensiedlung a Berlino tra il 1925 e il 1933?",["Bruno Taut e Martin Wagner","Mies van der Rohe e Le Corbusier","Frank Lloyd Wright e Alvar Aalto","Walter Gropius e Peter Behrens"]),
       ("In nome di che cosa l'architettura rinuncia a ogni decorazione superflua?",["Della standardizzazione costruttiva e dell'efficienza economica","Del prestigio dei committenti più ricchi","Del gusto floreale del Liberty","Della tradizione aristocratica"]),
       ("Che cosa significa la sigla CIAM?",["Congressi internazionali di architettura moderna","Centro internazionale di arte moderna","Comitato italiano di architettura e materiali","Cantieri industriali di architettura mondiale"])],
 'T2':[("Per quale occasione Mies van der Rohe progetta il Padiglione tedesco?",["L'Esposizione internazionale di Barcellona del 1929","L'Esposizione universale di Parigi del 1937","Una mostra del Bauhaus a Weimar","Le Olimpiadi di Berlino"]),
       ("Su che cosa poggia il Padiglione tedesco di Barcellona?",["Su un basamento in travertino","Su una piattaforma di legno","Su un basamento in marmo nero","Su una cupola di vetro"]),
       ("Quanti sottili pilastri in acciaio cromato sorreggono la lastra di copertura?",["Otto","Quattro","Dodici","Venti"]),
       ("Che funzione hanno le pareti del padiglione?",["Sono setti liberi che non svolgono funzioni portanti","Sorreggono la lastra di cemento armato","Chiudono ogni ambiente in una stanza","Sono pareti di mattoni a vista"]),
       ("Quale celebre arredo è nel Padiglione tedesco?",["La Poltrona Barcellona","La chaise-longue","La sedia a dondolo","La panca di legno"])],
 'T3':[("Che cosa sono i pilotis?",["Pilastri che sollevano la casa da terra","Finestre continue lungo la facciata","Giardini pensili sul tetto","Pareti portanti in muratura"]),
       ("In quale anno Le Corbusier stabilisce i cinque punti della nuova architettura?",["Nel 1926","Nel 1909","Nel 1937","Nel 1945"]),
       ("Quale prototipo di casa economica studia Le Corbusier?",["La Casa Dom-Ino","La Casa Tugendhat","La Robie House","Villa Mairea"]),
       ("Dove si trova Villa Savoye?",["A Poissy","A Brno","A Chicago","A Noormarkku"]),
       ("Che cosa ospita il tetto-terrazzo di Villa Savoye?",["Un solarium con giardino pensile","Una piscina coperta","Una sauna con tetto d'erba","Una serra di vetro"])],
 'T4':[("Come si chiama l'architettura di Wright, integrata con l'ambiente naturale?",["Architettura organica","Razionalismo","International Style","Funzionalismo finlandese"]),
       ("Quale corrente filosofica ispira l'architettura organica di Wright?",["Il Trascendentalismo","Il Costruttivismo","Il Funzionalismo","Il Razionalismo"]),
       ("Dove sorge la Robie House, costruita nel 1909?",["A Chicago","A New York","In Pennsylvania","A Berlino"]),
       ("Per quale committente Wright progetta Fallingwater nel 1936?",["Edgar Kaufmann","Greta e Fritz Tugendhat","Marie Gullichsen","Louis Henry Sullivan"]),
       ("Dove viene posizionata la casa Fallingwater?",["Direttamente sopra la cascata del torrente","In cima a una collina, lontano dall'acqua","Dentro un bosco di pini","Sulla riva del mare"])],
 'T5':[("In quale paese lavora l'architetto Alvar Aalto?",["In Finlandia","In Francia","In Germania","Negli Stati Uniti"]),
       ("Che cosa mette al centro del progetto la visione di Aalto?",["I bisogni psicologici ed emotivi dell'individuo","La produzione in serie","La monumentalità","La riduzione dei costi"]),
       ("Per quali malati è progettato il Sanatorio di Paimio?",["Per i malati di tubercolosi","Per i feriti di guerra","Per gli anziani","Per i bambini"]),
       ("Che forma ha la pianta di Villa Mairea?",["A forma di L","A ferro di cavallo","Circolare","A croce"]),
       ("Quali materiali naturali usa Aalto a Villa Mairea?",["Legno, pietra e mattone intonacato","Acciaio cromato e marmo verde","Solo cemento armato e vetro","Travertino e vetro"])],
}
COMPITI=json.load(open('/tmp/claude-0/s/935009257754/scratchpad/w/build/compiti_pdf.json'))
