# -*- coding: utf-8 -*-
# Schermate del prof: card = frasi del prof (slide corrette dei refusi). (testo, frase_trigger, dopo_s)  trigger=None -> inizio pezzo
# Tempi sorgente (s) dei pezzi del prof
CLIPS={'A0':(0.95,42.55),'A1':(42.95,565.40),'A2':(565.85,876.45),'A3':(876.45,1337.0)}
S={}
S['A1']=[
 dict(title='Prima dell\u2019antropologia e i suoi precursori',kw=['precursori','viaggiatori','Erodoto','Marco Polo','Ibn Battuta'],cards=[
  ('L\u2019antropologia \u00e8 la disciplina scientifica che studia l\u2019essere umano sotto il profilo culturale e sociale.',None,0),
  ('Le origini della disciplina: l\u2019antropologia nasce ufficialmente nell\u2019Ottocento, ma ha diversi precursori storici e viaggiatori nel passato.','E sebbene la sua nascita',50),
  ('Erodoto (V secolo a.C., cio\u00e8 avanti Cristo): nelle sue Storie offre informazioni e riflessioni sulle usanze dei popoli con cui i Greci entrarono in contatto.','Quindi si infatti',60),
  ('Marco Polo (1254-1324): viaggiatore veneziano che soggiorn\u00f2 in Cina per 25 anni.','Oppure potremmo citare ancora',90),
  ('Ibn Battuta (1304-1377 circa): viaggiatore marocchino che esplor\u00f2 gran parte del mondo allora conosciuto, dall\u2019Africa all\u2019India e alla Cina.','Oppure il marocchino',110),
  ('Temi anticipati dai precursori: la curiosit\u00e0 per le usanze di popoli lontani; l\u2019importanza accordata all\u2019osservazione diretta.','Le loro opere contengono',124),
  ('Il relativismo culturale, ovvero la consapevolezza della relativit\u00e0 di usi e costumi.','Ed un iniziale',140)]),
 dict(title='Dal viaggio al confronto nell\u2019et\u00e0 moderna',kw=['esplorazioni','pluralismo culturale','Montaigne','Dei cannibali'],cards=[
  ('L\u2019impatto delle esplorazioni: le scoperte geografiche in America (XV secolo) e Oceania (Settecento) mettono l\u2019Europa di fronte al pluralismo culturale dell\u2019umanit\u00e0.','L\u2019et\u00e0 moderna inaugurata',176),
  ('Michel de Montaigne (1533-1593): tra i primi a confrontare la propria cultura con l\u2019altro in modo comparativo.','Il filosofo francese Michel de Montaigne',200),
  ('Lo scritto Dei cannibali (1580): descrive senza pregiudizi una comunit\u00e0 brasiliana, spiegando la poligamia e il cannibalismo non come barbarie, ma come un rituale bellico simbolico per assorbire la forza dei nemici.','nel suo celebre saggio',204)]),
 dict(title='Il relativismo degli illuministi',kw=['Illuministi','Montesquieu','Diderot','eurocentrismo'],cards=[
  ('Gli Illuministi del Settecento ereditarono questa attitudine: utilizzarono lo sguardo dell\u2019altro come strumento critico contro la propria societ\u00e0.','Bene questa attitudine',250),
  ('Montesquieu e lo sguardo esterno: nelle Lettere persiane (1721) usa il punto di vista di due viaggiatori persiani in Francia per rendere bizzarri e relativi i costumi europei, favorendo l\u2019autoconsapevolezza.','Montesquieu nelle',265),
  ('Diderot e la critica all\u2019eurocentrismo: nel Supplemento al viaggio di Bougainville (1772) usa il confronto con i tahitiani per criticare la civilt\u00e0 europea, contrapponendo la razionalit\u00e0 naturale alla moralit\u00e0 artificiale dell\u2019Occidente.','Mentre Diderot',275)]),
 dict(title='Concetti chiave: relativismo e etnocentrismo',kw=['relativismo culturale','etnocentrismo','contesto'],cards=[
  ('Etnocentrismo: \u00e8 la tendenza a giudicare le altre culture secondo i parametri della propria, considerandole inferiori o inadeguate.','in questo modo l\u2019illuminismo',289),
  ('Relativismo culturale: implica la convinzione che nessuna cultura sia intrinsecamente superiore o detenga un valore assoluto. Ogni pratica va compresa nel suo contesto specifico.','In un certo senso la crisi',311)]),
 dict(title='L\u2019antropologia delle origini: l\u2019evoluzionismo',kw=['evoluzionismo','Darwin','leggi generali','Spencer'],cards=[
  ('Il contesto: si sviluppa nella seconda met\u00e0 dell\u2019Ottocento, parallelamente alla teoria dell\u2019evoluzione biologica di Charles Darwin.','Nel XIX secolo quindi',359),
  ('Il principio di base: l\u2019idea che tutta la realt\u00e0 evolva da forme semplici a forme pi\u00f9 complesse. Gli antropologi cercano leggi generali valide per tutte le civilt\u00e0.','Gli antropologi evoluzionisti',392),
  ('Lewis Morgan e l\u2019evoluzione storico-sociale: traccia uno schema evolutivo obbligatorio per l\u2019umanit\u00e0 diviso in tre tappe: selvaggia, barbarie e civilt\u00e0.','All\u2019interno di questo filone',404),
  ('Edward Tylor e la coscienza religiosa: applica l\u2019evoluzionismo alle religioni, tracciando un percorso che va dall\u2019animismo (pi\u00f9 primitivo), passando per il politeismo, fino al monoteismo.','Parallelamente l\u2019inglese Edward',455),
  ('Tylor teorizz\u00f2 inoltre il concetto di sopravvivenze, ovvero elementi culturali antichi, rimasti inalterati in epoche successive, come fossili sociali.','Insomma Taylor teorizz',502)]),
 dict(title='James Frazer e il pensiero magico',kw=['magia','religione','scienza','Il ramo d\u2019oro'],cards=[
  ('L\u2019evoluzione della conoscenza: nell\u2019opera Il ramo d\u2019oro definisce la magia, la religione e la scienza come tappe di un cammino evolutivo.','Sulla scia di Taylor',515),
  ('Magia e religione: la magia tenta di dominare la natura con finti sistemi di leggi; quando fallisce, si passa alla religione, che delega il controllo a potenze superiori.','teorizzando il passaggio obbligato',533),
  ('La scienza: rappresenta l\u2019ultimo stadio, in cui l\u2019uomo rinuncia alle illusioni e impara a spiegare e governare la realt\u00e0 in modo efficace.','E infine alla scienza',558)])]
S['A2']=[
 dict(title='Franz Boas e il particolarismo culturale',kw=['Boas','particolarismo culturale','ricerca sul campo','induttivo'],cards=[
  ('Il Novecento segn\u00f2 il definitivo superamento degli schemi rigidi dell\u2019evoluzionismo.',None,0),
  ('Ogni cultura \u00e8 unica: ogni cultura ha una sua storia specifica e deve essere studiata in relazione all\u2019ambiente e alle risposte che offre ai propri problemi.','Negli Stati Uniti Franz Boas',575),
  ('Il metodo induttivo: l\u2019antropologo deve fare ricerca sul campo, osservando direttamente i fatti, raccogliendo dati e parlando la lingua locale prima di elaborare teorie.','un approccio storico e induttivo',580)]),
 dict(title='La scuola \u201cCultura e personalit\u00e0\u201d e gli studi di genere',kw=['socializzazione','Margaret Mead','Samoa','genere'],cards=[
  ('L\u2019influenza di Boas: i suoi allievi studiano come la cultura influenzi la personalit\u00e0 degli individui attraverso i processi di socializzazione.','I suoi allievi fondarono',626),
  ('Margaret Mead: studia l\u2019adolescenza e i ruoli di genere in Samoa e in Nuova Guinea.','Tra questi Margaret Mead',652),
  ('La costruzione culturale della personalit\u00e0: dimostra che i tratti considerati \u201cmaschili\u201d o \u201cfemminili\u201d non dipendono dalla biologia, ma dalle aspettative e dai modelli educativi della societ\u00e0.','ma dimostrando che i comportamenti',660)]),
 dict(title='Bronis\u0142aw Malinowski e il funzionalismo',kw=['osservazione partecipante','funzione','Kula','isole Trobriand'],cards=[
  ('La ricerca sul campo: Malinowski \u00e8 il padre dell\u2019osservazione partecipante, metodo basato sul vivere a lungo e direttamente tra le popolazioni studiate (es. nelle isole Trobriand).','Un altro approccio si affermò',712),
  ('Il concetto di funzione: la cultura \u00e8 un apparato che serve a soddisfare i bisogni biologici e derivati dell\u2019uomo.','Per Malinowski la cultura',741),
  ('Lo scambio Kula: un rituale di scambio di monili tra varie isole che, oltre alla funzione economica, serve a stabilire relazioni pacifiche, solidariet\u00e0 e prestigio sociale.','Ad esempio lo scambio cerimoniale',760)]),
 dict(title='Claude L\u00e9vi-Strauss e lo strutturalismo',kw=['strutturalismo','strutture','incesto','esogamia'],cards=[
  ('La ricerca delle strutture costanti: cerca gli elementi universali e stabili che stanno alla base di tutte le culture, nascosti sotto le apparenze.','Francia Claude',800),
  ('Le strutture della parentela: il passaggio dalla natura alla cultura avviene con la proibizione dell\u2019incesto.','studiando i sistemi di parentela',829),
  ('La regola dell\u2019esogamia: l\u2019obbligo di sposarsi al di fuori del proprio gruppo costringe a stabilire legami di alleanza e reciprocit\u00e0 con altri gruppi sociali.','impone la regola dell\u2019esogamia',841)])]
S['A3']=[
 dict(title='Sviluppi del Novecento: il neoevoluzionismo e il materialismo culturale',kw=['neoevoluzionismo','energia','materialismo culturale','tab\u00f9 alimentari'],cards=[
  ('Il neoevoluzionismo (Leslie White e Julian Steward): riprende i modelli evolutivi legandoli alla tecnologia, al consumo di energia e alla pluralit\u00e0 dei percorsi di sviluppo in base all\u2019ambiente.',None,0),
  ('Il materialismo culturale (Marvin Harris): spiega i comportamenti culturali partendo da cause materiali e biologiche.','Poi c\u2019\u00e8 anche Marvin Harris',930),
  ('Le preferenze alimentari: Harris analizza ad esempio i tab\u00f9 religiosi o le scelte alimentari (come il consumo di insetti) dimostrando che rispondono a precise necessit\u00e0 di adattamento ed economicit\u00e0 ecologica.','Anche quelle apparentemente bizzarre',944)]),
 dict(title='L\u2019antropologia interpretativa e postmoderna',kw=['Geertz','simboli','etnografia','postmoderna'],cards=[
  ('Clifford Geertz e l\u2019antropologia interpretativa: la cultura \u00e8 vista come un testo scritto, una rete di simboli che l\u2019antropologo deve decifrare e interpretare \u201cdall\u2019interno\u201d.','In totale contrapposizione',1007),
  ('La peculiarit\u00e0 dell\u2019etnografia: non \u00e8 una scienza esatta, ma una descrizione densa di significati mediati dall\u2019antropologo.','decodificandola tramite una descrizione',1036),
  ('La svolta postmoderna: dagli anni Ottanta si critica l\u2019oggettivit\u00e0 della disciplina, mettendo in discussione la stessa scrittura etnografica e l\u2019autorit\u00e0 dell\u2019antropologo nel descrivere gli altri.','L\u2019antropologia postmoderna',1046)]),
 dict(title='L\u2019antropologia del nuovo millennio e la globalizzazione',kw=['globalizzazione','villaggio globale','ibridazione culturale','non-luoghi','Marc Aug\u00e9'],cards=[
  ('Il pianeta interconnesso: la globalizzazione riduce le distanze culturali, trasformando il mondo in un villaggio globale e mettendo in crisi l\u2019idea di culture isolate o pure.','Nel nuovo millennio di fronte',1090),
  ('La dialettica locale-globale: i flussi globali (immagini, denaro, tecnologie) vengono rielaborati a livello locale, creando forme di ibridazione culturale e risposte indigene.','Gli antropologi oggi studiano la dialettica',1107),
  ('Marc Aug\u00e9 e lo studio dei \u201cnon-luoghi\u201d: spazi tipici della modernit\u00e0 (aeroporti, centri commerciali, autostrade) privi di identit\u00e0, storia e relazioni, dove le persone transitano senza integrarsi.','Insomma non si rivolgono',1170)]),
 dict(title='Nuovi indirizzi di ricerca contemporanea',kw=['postcoloniale','femminista','sesso e genere','Descola'],cards=[
  ('L\u2019antropologia postcoloniale: analizza il rapporto con i popoli ex colonizzati, decostruendo gli stereotipi occidentali e dando voce alla loro prospettiva.','Infine',1240),
  ('L\u2019antropologia femminista: nasce per colmare l\u2019assenza delle donne nelle prime ricerche, distinguendo tra sesso (biologico) e genere (costruzione culturale dei ruoli maschili e femminili).','L\u2019antropologia femminista scardina',1255),
  ('L\u2019antropologia della natura (Philippe Descola): supera l\u2019opposizione occidentale tra natura e cultura. Mostra come in molte culture non occidentali piante, animali e fiumi siano visti come soggetti dotati di spirito e veri e propri interlocutori sociali.','L\u2019antropologia della natura',1263)])]
