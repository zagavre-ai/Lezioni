# -*- coding: utf-8 -*-
# Dati della lezione scienze-umane-III-V-lez02 (testi, mappe del prof, quiz). Tutto dal materiale del prof.
TAG='scienze-umane-III-V-lez02'
MATERIA='Scienze umane'
TITOLO='Storia e protagonisti dell\u2019antropologia'
PROF='Giorgio Mazzotti'
ARGS=['Dai precursori all\u2019evoluzionismo','Boas, Malinowski e L\u00e9vi-Strauss','Dal secondo Novecento al nuovo millennio']

# colori mappa: c pesca, d celeste, k paglierino, e menta, x lilla
def N(t,say,kind='k',lab=None,ch=None): return dict(t=t,say=say,kind=kind,lab=lab,ch=ch or [])
MAPPE={}
MAPPE['M1']=dict(arg=1,q='Come nasce l\u2019antropologia?',root=N('LE ORIGINI DELL\u2019ANTROPOLOGIA','Le origini dell\u2019antropologia.','c',ch=[
  N('le esplorazioni geografiche','Sono favorite dalle esplorazioni geografiche,','k','sono favorite da',[N('il confronto con altre culture','che stimolano il confronto con altre culture.','e','che stimolano')]),
  N('il pensiero illuminista','e dal pensiero illuminista,','k',None,[N('la relativit\u00e0 dei costumi','che mette in luce la relativit\u00e0 dei costumi.','e','che mette in luce')]),
  N('a met\u00e0 dell\u2019Ottocento','Si collocano a met\u00e0 dell\u2019Ottocento,','d','si collocano',[
     N('nascono le prime istituzioni pubbliche di antropologia','quando nascono le prime istituzioni pubbliche di antropologia','d','quando'),
     N('vengono pubblicate le prime ricerche antropologiche','e vengono pubblicate le prime ricerche antropologiche.','d',None)])]))
MAPPE['M2']=dict(arg=1,q='Quali sono le caratteristiche dell\u2019evoluzionismo in antropologia?',root=N('L\u2019EVOLUZIONISMO','L\u2019evoluzionismo','c',ch=[
  N('la realt\u00e0 naturale e sociale si sviluppa da uno stato indefinito verso forme complesse di organizzazione','afferma che la realt\u00e0 naturale e sociale si sviluppa da uno stato indefinito verso forme complesse di organizzazione,','k','afferma che'),
  N('tutte le civilt\u00e0 evolvono attraverso fasi universali di sviluppo storico-culturale','e che tutte le civilt\u00e0 evolvono attraverso fasi universali di sviluppo storico-culturale.','k',None,[
     N('per Morgan:\n\u2022 la vita selvaggia\n\u2022 la barbarie\n\u2022 la civilt\u00e0','Per Morgan: la vita selvaggia, la barbarie, la civilt\u00e0.','d','che sono'),
     N('per Tylor:\n\u2022 l\u2019animismo\n\u2022 il politeismo\n\u2022 il monoteismo','Per Tylor: l\u2019animismo, il politeismo, il monoteismo.','d',None),
     N('per Frazer:\n\u2022 la magia\n\u2022 la religione\n\u2022 la scienza','Per Frazer: la magia, la religione, la scienza.','d',None)])]))
MAPPE['M3']=dict(arg=2,q='In che cosa consiste il particolarismo culturale?',root=N('IL PARTICOLARISMO CULTURALE','Il particolarismo culturale','c',ch=[
  N('ogni cultura \u00e8 unica e deve essere studiata in relazione al contesto in cui si sviluppa','sostiene che ogni cultura \u00e8 unica e deve essere studiata in relazione al contesto in cui si sviluppa;','k','sostiene che'),
  N('relativismo culturale','si basa sul relativismo culturale','k','si basa su'),
  N('lavoro sul campo','e sul lavoro sul campo;','k',None),
  N('la scuola di \u201cCultura e personalit\u00e0\u201d','d\u00e0 origine alla scuola di \u201cCultura e personalit\u00e0\u201d.','x','d\u00e0 origine a')]))
MAPPE['M3b']=dict(arg=2,q='Che cos\u2019\u00e8 il funzionalismo antropologico?',root=N('IL FUNZIONALISMO ANTROPOLOGICO','Il funzionalismo antropologico','c',ch=[
  N('la cultura \u00e8 la risposta socialmente organizzata ai bisogni umani fondamentali','afferma che la cultura \u00e8 la risposta socialmente organizzata ai bisogni umani fondamentali,','k','afferma che'),
  N('per comprendere le manifestazioni culturali bisogna comprendere le loro funzioni','e che per comprendere le manifestazioni culturali bisogna comprendere le loro funzioni.','k',None)]))
MAPPE['M4']=dict(arg=2,q='Che cos\u2019\u00e8 l\u2019antropologia strutturale?',root=N('L\u2019ANTROPOLOGIA STRUTTURALE','L\u2019antropologia strutturale','c',ch=[
  N('le strutture ricorrenti che orientano il comportamento sociale in tutte le culture','ricerca le strutture ricorrenti che orientano il comportamento sociale in tutte le culture.','k','ricerca',[
     N('la differenza tra i modi di vivere umani e quelli animali','Esse rappresentano la differenza tra i modi di vivere umani e quelli animali.','k','le quali rappresentano'),
     N('le relazioni di parentela','Un esempio: le relazioni di parentela.','e','ad esempio')])]))
MAPPE['M5']=dict(arg=3,q='Quali sono le principali correnti dell\u2019antropologia nel secondo Novecento?',root=N('NEL SECONDO NOVECENTO','Nel secondo Novecento','c',ch=[
  N('il neoevoluzionismo','si sviluppano il neoevoluzionismo,','k','si sviluppano',[N('ricerca le linee di sviluppo comuni a tutta l\u2019umanit\u00e0','il quale ricerca le linee di sviluppo comuni a tutta l\u2019umanit\u00e0;','e','il quale')]),
  N('il materialismo culturale','il materialismo culturale,','k',None,[N('considera l\u2019essere umano come insieme di bisogni geneticamente prestabiliti','il quale considera l\u2019essere umano come insieme di bisogni geneticamente prestabiliti;','e','il quale')]),
  N('l\u2019antropologia interpretativa','l\u2019antropologia interpretativa,','k',None,[N('sostiene che ogni cultura pu\u00f2 essere interpretata dall\u2019interno','la quale sostiene che ogni cultura pu\u00f2 essere interpretata dall\u2019interno;','e','la quale')]),
  N('l\u2019antropologia postmoderna','e l\u2019antropologia postmoderna,','k',None,[N('evidenzia la soggettivit\u00e0 del ricercatore','la quale evidenzia la soggettivit\u00e0 del ricercatore.','e','la quale')])]))
MAPPE['M6']=dict(arg=3,q='Come cambia l\u2019antropologia nel nuovo millennio?',root=N('NEL NUOVO MILLENNIO L\u2019ANTROPOLOGIA','Nel nuovo millennio l\u2019antropologia','c',ch=[
  N('l\u2019insieme dei processi economici, politici e culturali che hanno ridotto le distanze tra le regioni del mondo (globalizzazione)','osserva l\u2019insieme dei processi economici, politici e culturali che hanno ridotto le distanze tra le regioni del mondo, cio\u00e8 la globalizzazione;','k','osserva'),
  N('nessuna societ\u00e0 resta immobile: realt\u00e0 globale e piccole realt\u00e0 locali si influenzano a vicenda','ed \u00e8 sempre pi\u00f9 consapevole che nessuna societ\u00e0 resta immobile: realt\u00e0 globale e piccole realt\u00e0 locali si influenzano a vicenda.','k','\u00e8 sempre pi\u00f9 consapevole del fatto che')]))
MAPPE['M6b']=dict(arg=3,q='Quali sono gli indirizzi attuali dell\u2019antropologia?',root=N('L\u2019ANTROPOLOGIA CONTEMPORANEA','L\u2019antropologia contemporanea','c',ch=[
  N('le categorie tradizionali della disciplina','mette in discussione le categorie tradizionali della disciplina','k','mette in discussione'),
  N('soggetti marginali','e d\u00e0 voce a soggetti marginali.','k','d\u00e0 voce a')]))
MAPPE['M7']=dict(arg=3,q='Che cos\u2019\u00e8 l\u2019antropologia postcoloniale?',root=N('L\u2019ANTROPOLOGIA POSTCOLONIALE','L\u2019antropologia postcoloniale','c',ch=[
  N('riscrivere la storia dal punto di vista dei popoli colonizzati','intende riscrivere la storia dal punto di vista dei popoli colonizzati,','k','intende',[
     N('denunciare discriminazioni e razzismi ancora esistenti','per denunciare discriminazioni e razzismi ancora esistenti','e','per'),
     N('riconoscere l\u2019autonomia culturale dei popoli non occidentali','e riconoscere l\u2019autonomia culturale dei popoli non occidentali.','e',None)])]))
MAPPE['M8']=dict(arg=3,q='Che cos\u2019\u00e8 l\u2019antropologia femminista?',root=N('L\u2019ANTROPOLOGIA FEMMINISTA','L\u2019antropologia femminista','c',ch=[
  N('le modalit\u00e0 con cui le societ\u00e0 definiscono mascolinit\u00e0, femminilit\u00e0 e identit\u00e0 di genere','confronta le modalit\u00e0 con cui le societ\u00e0 definiscono mascolinit\u00e0, femminilit\u00e0 e identit\u00e0 di genere;','k','confronta'),
  N('sesso','distingue tra sesso,','k','distingue tra',[N('l\u2019insieme delle caratteristiche biologiche che differenziano maschi e femmine','cio\u00e8 l\u2019insieme delle caratteristiche biologiche che differenziano maschi e femmine,','e','cio\u00e8')]),
  N('genere','e genere,','k',None,[N('l\u2019insieme dei ruoli, dei comportamenti e delle aspettative sociali che una cultura attribuisce alle persone in base al loro sesso','cio\u00e8 l\u2019insieme dei ruoli, dei comportamenti e delle aspettative sociali che una cultura attribuisce alle persone in base al loro sesso.','e','cio\u00e8')])]))
MAPPE['M9']=dict(arg=3,q='Che cos\u2019\u00e8 l\u2019antropologia della natura?',root=N('L\u2019ANTROPOLOGIA DELLA NATURA','L\u2019antropologia della natura','c',ch=[
  N('la contrapposizione tra natura e cultura','supera la contrapposizione tra natura e cultura,','k','supera'),
  N('il rapporto con l\u2019ambiente naturale non \u00e8 concepito ovunque allo stesso modo','evidenzia che il rapporto con l\u2019ambiente naturale non \u00e8 concepito ovunque allo stesso modo','k','evidenzia che'),
  N('sviluppare una visione della vita sul pianeta basata sull\u2019interdipendenza fra le specie','e invita a sviluppare una visione della vita sul pianeta basata sull\u2019interdipendenza fra le specie.','k','invita a')]))
ORDMAPPE={1:['M1','M2'],2:['M3','M3b','M4'],3:['M5','M6','M6b','M7','M8','M9']}

def testo_mappa(m):
    out=[m['q']]
    def w(n):
        out.append(n['say'])
        for c in n['ch']: w(c)
    w(m['root']); return ' '.join(out)

APPROF={
1:('Montaigne e gli illuministi','Nel millecinquecentottanta Michel de Montaigne scrive il saggio \u00abDei cannibali\u00bb. Analizza una comunit\u00e0 brasiliana senza pregiudizi: spiega la poligamia e descrive il cannibalismo non come una barbarie bestiale, ma come un rituale bellico e simbolico, che serve ad assorbire la forza del nemico abbattuto. Gli illuministi ereditano questo sguardo. Montesquieu, nelle \u00abLettere persiane\u00bb del millesettecentoventuno, immagina la Francia osservata da due nobili persiani. Diderot, nel \u00abSupplemento al viaggio di Bougainville\u00bb del millesettecentosettantadue, usa la morale libera dei tahitiani per criticare le ipocrisie dell\u2019Occidente. Nasce cos\u00ec la critica all\u2019eurocentrismo, cio\u00e8 alla tendenza a considerare la propria civilt\u00e0 come parametro assoluto e superiore.'),
2:('Potlatch e Kula','Come studia una cultura Franz Boas? Sul campo, nel suo contesto. Un esempio \u00e8 il potlatch dei nativi Kwakiutl: una cerimonia rituale di ostentazione e di distruzione di beni, che serve a ridefinire i ranghi sociali. Bronis\u0142aw Malinowski, nelle isole Trobriand, osserva invece il Kula: un circuito di doni, di collane e bracciali di conchiglie, tra isole diverse dell\u2019arcipelago. Non \u00e8 solo economia: serve a stabilire relazioni pacifiche, alleanze e reciprocit\u00e0. Tu doni qualcosa, io dono qualcosa, e mettiamo in comune, anche simbolicamente, ci\u00f2 che abbiamo.'),
3:('Tabù alimentari e non luoghi','Marvin Harris, fondatore del materialismo culturale, spiega anche le pratiche che sembrano bizzarre o religiose, come i tab\u00f9 alimentari, come risposte adattative a problemi materiali di sussistenza e di gestione delle risorse. Un gruppo poteva evitare un cibo, per esempio il maiale, perch\u00e9 causava malattie: la regola diventava dogma e confluiva nella religione. Nel nuovo millennio, invece, Marc Aug\u00e9 studia i non luoghi: aeroporti, centri commerciali, stazioni. Spazi tipici della surmodernit\u00e0, privi di identit\u00e0, di storia e di relazioni, dove possiamo essere ovunque, perch\u00e9 sono tutti piuttosto simili.')}
# titolo breve per scheda (con accenti)
APPROF[3]=('Tab\u00f9 alimentari e non luoghi',APPROF[3][1])

PILLOLE={
1:['Erodoto, Marco Polo e Ibn Battuta descrivono usanze di popoli lontani: sono i precursori.',
   'Montaigne, Montesquieu e Diderot usano lo sguardo dell\u2019altro per criticare l\u2019eurocentrismo.',
   'Relativismo culturale: nessuna cultura \u00e8 superiore, ogni pratica va compresa nel suo contesto.',
   'Etnocentrismo: giudicare le altre culture con i parametri della propria.',
   'Evoluzionismo: tutte le civilt\u00e0 evolvono per fasi universali, secondo Morgan, Tylor e Frazer.'],
2:['Boas: il particolarismo culturale. Ogni cultura \u00e8 unica e si studia sul campo.',
   'Margaret Mead: i ruoli maschili e femminili dipendono dalla cultura, non dalla biologia.',
   'Malinowski: il funzionalismo e l\u2019osservazione partecipante. Il Kula crea alleanze e reciprocit\u00e0.',
   'L\u00e9vi-Strauss: lo strutturalismo. La proibizione dell\u2019incesto segna il passaggio dalla natura alla cultura.',
   'L\u2019esogamia obbliga a stabilire legami di alleanza con altri gruppi.'],
3:['White misura lo sviluppo con l\u2019energia; Steward parla di evoluzione multilineare.',
   'Harris e il materialismo culturale: i tab\u00f9 alimentari sono risposte adattative.',
   'Geertz: la cultura \u00e8 un testo da interpretare dall\u2019interno. I postmoderni criticano l\u2019oggettivit\u00e0.',
   'Globalizzazione, ibridazione culturale e non luoghi di Marc Aug\u00e9.',
   'Nuovi indirizzi: antropologia postcoloniale, femminista e della natura.']}
# voce pillola: frasi lette una per riga; 'Tylor' ecc. restano come scritti
GLOSS=[('Antropologia','la disciplina scientifica che studia l\u2019essere umano sotto il profilo culturale e sociale.'),
('Relativismo culturale','l\u2019idea che ogni cultura e ogni pratica vadano comprese all\u2019interno del contesto storico e sociale in cui si sviluppano.'),
('Etnocentrismo','la tendenza a giudicare le altre culture secondo i parametri della propria, considerandole inferiori.'),
('Evoluzionismo','la corrente per cui l\u2019umanit\u00e0 progredisce da forme semplici a forme via via pi\u00f9 complesse.'),
('Animismo','l\u2019attribuzione di un\u2019anima a elementi naturali e a oggetti: per Tylor, la prima forma religiosa.'),
('Osservazione partecipante','vivere a lungo e direttamente tra le popolazioni studiate, come fece Malinowski.'),
('Esogamia','l\u2019obbligo di sposarsi al di fuori del proprio gruppo familiare.'),
('Non luoghi','spazi della surmodernit\u00e0, come aeroporti e centri commerciali, privi di identit\u00e0, di storia e di relazioni.')]
RIPASSO=[ 'Primo argomento. I precursori, da Erodoto a Montaigne, e gli illuministi aprono la strada al relativismo culturale. Nell\u2019Ottocento nasce l\u2019evoluzionismo, con Morgan, Tylor e Frazer.',
 'Secondo argomento. Boas fonda il particolarismo culturale. Malinowski introduce l\u2019osservazione partecipante e il funzionalismo. L\u00e9vi-Strauss cerca le strutture universali delle culture.',
 'Terzo argomento. Nel secondo Novecento troviamo neoevoluzionismo, materialismo culturale, antropologia interpretativa e postmoderna. Oggi l\u2019antropologia studia globalizzazione, non luoghi e nuovi indirizzi: postcoloniale, femminista e della natura.']
WELCOME='Benvenuti alla videolezione \u00abStoria e protagonisti dell\u2019antropologia\u00bb. Ripercorriamo la storia di questa disciplina, dai viaggiatori del passato fino alle ricerche del nuovo millennio.'
ARGOMENTI='Questi sono gli argomenti della lezione. Primo: dai precursori all\u2019evoluzionismo. Secondo: Boas, Malinowski e L\u00e9vi-Strauss. Terzo: dal secondo Novecento al nuovo millennio.'
VERIFICA='Verifica finale. Sono dieci domande: per superarla devi rispondere correttamente ad almeno otto domande su dieci, cio\u00e8 all\u2019ottanta per cento.'

QUIZ={
1:[('Quale viaggiatore veneziano soggiorn\u00f2 per venticinque anni in Cina?','Marco Polo',['Ibn Battuta','Erodoto','Michel de Montaigne'],'Marco Polo (1254-1324): viaggiatore veneziano che soggiorn\u00f2 in Cina per 25 anni.'),
   ('Che cos\u2019\u00e8 l\u2019etnocentrismo?','La tendenza a giudicare le altre culture secondo i parametri della propria, considerandole inferiori o inadeguate',['La convinzione che nessuna cultura sia superiore alle altre','Il metodo di vivere a lungo tra le popolazioni studiate','Una fase dell\u2019evoluzione delle religioni'],'Etnocentrismo: la tendenza a giudicare le altre culture secondo i parametri della propria.'),
   ('In quale saggio Montaigne descrive senza pregiudizi una comunit\u00e0 brasiliana?','Dei cannibali',['Lettere persiane','Il ramo d\u2019oro','Supplemento al viaggio di Bougainville'],'Lo scritto Dei cannibali (1580) descrive senza pregiudizi una comunit\u00e0 brasiliana.'),
   ('Quali sono le tre tappe dello schema evolutivo di Lewis Morgan?','Selvaggia, barbarie e civilt\u00e0',['Animismo, politeismo e monoteismo','Magia, religione e scienza','Nomadismo, agricoltura e industria'],'Morgan traccia uno schema evolutivo diviso in tre tappe: selvaggia, barbarie e civilt\u00e0.'),
   ('Secondo James Frazer, qual \u00e8 l\u2019ultimo stadio dell\u2019evoluzione della conoscenza?','La scienza',['La magia','La religione','L\u2019animismo'],'La scienza rappresenta l\u2019ultimo stadio, in cui l\u2019uomo impara a spiegare e governare la realt\u00e0 in modo efficace.')],
2:[('Che cosa afferma il particolarismo culturale di Franz Boas?','Ogni cultura \u00e8 unica e va studiata nel suo contesto specifico',['Tutte le civilt\u00e0 seguono le stesse fasi evolutive','La cultura dipende solo dalla biologia','Le culture si ordinano dalla pi\u00f9 semplice alla pi\u00f9 complessa'],'Boas rifiuta l\u2019idea di leggi generali evolutive e introduce il particolarismo culturale.'),
   ('Che cosa dimostr\u00f2 Margaret Mead con le sue ricerche a Samoa?','Che i comportamenti maschili o femminili non dipendono dalla biologia ma dalle aspettative culturali',['Che le culture evolvono per fasi universali','Che la magia precede la religione','Che ogni societ\u00e0 ha le stesse regole di parentela'],'I tratti considerati maschili o femminili non dipendono dalla biologia, ma dalle aspettative e dai modelli educativi della societ\u00e0.'),
   ('Quale metodo introdusse Malinowski?','L\u2019osservazione partecipante',['L\u2019osservazione a distanza','Il confronto tra testi letterari','La classificazione delle religioni'],'Malinowski \u00e8 il padre dell\u2019osservazione partecipante.'),
   ('Dove condusse le sue ricerche sul campo Malinowski?','Nelle isole Trobriand',['A Samoa','In Brasile','A Tahiti'],'Malinowski visse tra le popolazioni delle isole Trobriand.'),
   ('Quale elemento universale segna, per L\u00e9vi-Strauss, il passaggio dalla natura alla cultura?','La proibizione dell\u2019incesto',['Il Kula','Il potlatch','L\u2019osservazione partecipante'],'Il passaggio dalla natura alla cultura avviene con la proibizione dell\u2019incesto.')],
3:[('Come misura lo sviluppo culturale Leslie White?','In base alla quantit\u00e0 di energia prodotta per individuo e controllata dai sistemi tecnologici',['In base alla morale della societ\u00e0','In base al numero di abitanti','In base alla religione praticata'],'White propone di misurare lo sviluppo culturale in base alla quantit\u00e0 di energia prodotta per individuo.'),
   ('Come spiega Marvin Harris i tab\u00f9 alimentari?','Come risposte adattative a problemi materiali di sussistenza e di gestione delle risorse',['Come semplici superstizioni','Come strutture inconsce universali','Come testi da interpretare'],'I tab\u00f9 alimentari sono risposte adattative volte a risolvere problemi materiali di sussistenza.'),
   ('Per Clifford Geertz la cultura \u00e8\u2026','un sistema di simboli e di significati da decifrare e interpretare dall\u2019interno',['un apparato che soddisfa i bisogni biologici','una legge universale di sviluppo','un insieme di bisogni geneticamente prestabiliti'],'La cultura \u00e8 vista come un testo scritto, una rete di simboli che l\u2019antropologo deve decifrare dall\u2019interno.'),
   ('Che cosa sono i non luoghi studiati da Marc Aug\u00e9?','Spazi della surmodernit\u00e0 privi di identit\u00e0, di storia e di relazioni, come aeroporti e centri commerciali',['Luoghi sacri delle societ\u00e0 isolate','Villaggi tradizionali','Antichi luoghi di scambio cerimoniale'],'Non-luoghi: spazi tipici della modernit\u00e0 privi di identit\u00e0, storia e relazioni.'),
   ('Che cosa analizza l\u2019antropologia postcoloniale?','L\u2019eredit\u00e0 coloniale e le asimmetrie di potere',['Il rapporto tra natura e cultura','Le tappe dell\u2019evoluzione religiosa','I sistemi di parentela'],'L\u2019antropologia postcoloniale analizza il rapporto con i popoli ex colonizzati e le asimmetrie di potere.')]}
