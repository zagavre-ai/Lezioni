# -*- coding: utf-8 -*-
# Specifica delle slide: (argomento, titolo slide, layout, immagine, [(tempo_sorgente, testo)], parole chiave)
MATERIA = "Scienza e cultura dell'alimentazione"
TITOLO = "Il mondo dell'alimentazione"
DOC = "Prof.ssa Piera Caputi"
ARG = {
1:("Alimentazione e nutrizione",0.0,210.5),
2:("Nutrienti e metabolismo",210.5,516.5),
3:("La storia dell'alimentazione",516.5,1096.0),
4:("Gli alimenti e le loro classificazioni",1096.0,1768.0),
5:("Fabbisogno energetico e distribuzione dei pasti",1768.0,2345.0),
6:("I LARN e le Linee guida per una sana alimentazione",2345.0,2904.0),
7:("La Dieta Mediterranea e le altre diete",2904.0,3434.0),
8:("Gli enti dell'alimentazione",3434.0,3661.3),
}
# layout: 'c' solo card; 'L' immagine a sinistra + card a destra; 'T' immagine in alto + card in riga
S = [
(1,"Alimentazione e nutrizione","c",None,[
 (63.4,"L'alimentazione è l'atto volontario e consapevole che consiste nella scelta e nell'ingestione di cibi e bevande."),
 (90.0,"L'alimentazione è influenzata da fattori biologici, psicologici e socio-culturali."),
 (143.4,"La nutrizione rappresenta i processi involontari e fisiologici con cui l'organismo digerisce, assorbe e utilizza i nutrienti.")],
 ["alimentazione","volontaria","nutrizione"]),
(1,"Alimentazione e nutrizione","c",None,[
 (171.4,"Alimentazione: atto volontario e consapevole."),
 (175.5,"Nutrizione: atto involontario e fisiologico."),
 (183.0,"Con la nutrizione il metabolismo mette in atto la digestione, l'assorbimento e l'utilizzo dei nutrienti.")],
 ["volontario","involontario","metabolismo"]),
(2,"Organismi eterotrofi e autotrofi","c",None,[
 (224.4,"Gli esseri umani sono organismi eterotrofi."),
 (232.1,"Le piante sono organismi autotrofi: producono le sostanze organiche da materie inorganiche."),
 (262.0,"L'uomo, essendo eterotrofo, ricava l'energia da altri organismi.")],
 ["eterotrofi","autotrofi"]),
(2,"Di che cosa è fatto il nostro corpo","L","img5",[
 (300.8,"Il 97% del nostro corpo è composto da quattro elementi principali."),
 (311.6,"Sono il carbonio, l'idrogeno, l'ossigeno e l'azoto."),
 (317.5,"Questi elementi ci aiutano a svolgere le nostre funzioni di base.")],
 ["97%","carbonio","idrogeno","ossigeno","azoto"]),
(2,"I nutrienti","c",None,[
 (348.8,"Il corpo mantiene l'equilibrio grazie ai nutrienti: macronutrienti e micronutrienti."),
 (359.9,"Macronutrienti: glucidi (zuccheri o carboidrati), protidi (proteine) e lipidi (grassi)."),
 (378.4,"Micronutrienti: sali minerali e vitamine.")],
 ["macronutrienti","micronutrienti"]),
(2,"Energetici e non energetici","c",None,[
 (388.3,"I macronutrienti hanno uno scopo energetico: ci danno energia."),
 (410.1,"I micronutrienti hanno una funzione non energetica: bioregolatrice e protettiva."),
 (423.0,"L'acqua è priva di calorie ed è essenziale per la sopravvivenza.")],
 ["energia","bioregolatrice","acqua"]),
(2,"Il metabolismo","L","img6",[
 (452.4,"Quando ingeriamo gli alimenti entra in atto il metabolismo."),
 (459.9,"Il metabolismo trasforma gli alimenti ingeriti con trasformazioni chimiche cellulari."),
 (483.1,"Il metabolismo non è un unico processo: si distingue tra catabolismo e anabolismo.")],
 ["metabolismo","catabolismo","anabolismo"]),
(2,"Catabolismo e anabolismo","T","img8",[
 (492.1,"Il catabolismo è l'insieme dei processi di degradazione che liberano energia."),
 (501.8,"L'anabolismo è l'insieme dei processi di biosintesi che costruiscono nuove molecole.")],
 ["catabolismo","anabolismo","energia"]),
(3,"Dalla preistoria al fuoco","T","img11",[
 (528.0,"All'inizio della sua storia l'uomo è un raccoglitore e un predatore: si nutre di frutti spontanei e della caccia."),
 (547.0,"Tra 500.000 e 400.000 anni a.C. l'uomo primitivo usa il fuoco per la cottura dei cibi."),
 (571.1,"Con l'agricoltura e l'allevamento la produzione di alimenti si intensifica: si pianta e si alleva.")],
 ["raccoglitore","fuoco","agricoltura"]),
(3,"Sumeri, Egizi e Greci","T","img11",[
 (590.3,"Con i Sumeri abbiamo la prima coltivazione di orzo, grano e farro."),
 (601.7,"Con l'antico Egitto arrivano l'invenzione della birra e del pane."),
 (608.2,"Le civiltà greca ed ebraica usano l'olio per scopi religiosi e di culto.")],
 ["Sumeri","orzo, grano, farro","pane e birra"]),
(3,"Conservare gli alimenti","T","img11",[
 (626.9,"Queste civiltà conservano gli alimenti con metodi naturali: il sale, l'affumicatura e l'essiccatura."),
 (645.2,"Nel 1000 a.C. la Cina usa il ghiaccio per conservare gli alimenti.")],
 ["sale","affumicatura","essiccatura","ghiaccio"]),
(3,"Medioevo e antica Roma","T","img13",[
 (655.0,"Nel 1400 arriva dalla Cina il riso; nel Medioevo si usano più assiduamente le spezie."),
 (672.0,"Nell'antica Roma l'alimentazione si basa su cereali e verdura."),
 (681.2,"A Roma si usano le salse, il pane e la pasta, e arrivano i primi dolci.")],
 ["riso","spezie","salse","dolci"]),
(3,"La scoperta dell'America","T","img13",[
 (743.7,"Con la scoperta dell'America l'alimentazione si arricchisce: mais, pomodori, patate, fagioli e tacchini."),
 (763.7,"Nel 1679 nasce la prima pentola a pressione, grazie a Denis Papin."),
 (778.4,"Tra il 1680 e il 1800 nascono i primi caffè e i primi ristoranti.")],
 ["mais","pomodoro","pentola a pressione","ristoranti"]),
(3,"Dall'Ottocento: conservazione e tecnologia","T","img16",[
 (809.0,"Nel 1747 il chimico tedesco Marggraf estrae lo zucchero dalla barbabietola."),
 (823.0,"Verso la metà dell'Ottocento arrivano i primi alimenti in scatola e il forno a gas."),
 (842.0,"Nel 1859 arriva il frigorifero.")],
 ["zucchero","scatola","frigorifero"]),
(3,"Pastorizzazione e surgelazione","T","img16",[
 (852.3,"Nel 1862 Louis Pasteur inventa la pastorizzazione: temperature più elevate per igienizzare gli alimenti."),
 (869.5,"Nel 1920 arrivano i surgelati e nel 1960 la liofilizzazione."),
 (893.4,"La liofilizzazione non nasce in ambito alimentare ma in ambito medico.")],
 ["pastorizzazione","surgelati","liofilizzazione"]),
(3,"La cucina diventa tecnologia","T","img16",[
 (903.9,"Intorno al 1960 nascono i primi forni a microonde."),
 (913.0,"Nel 1970 nasce l'alimento sottovuoto."),
 (916.0,"Negli anni Ottanta arrivano le prime piastre a induzione.")],
 ["microonde","sottovuoto","induzione"]),
(3,"Le tappe più importanti","c",None,[
 (924.6,"Oggi l'alimentazione è gestita anche dalla tecnologia, con uno scambio più assiduo di novità alimentari."),
 (979.0,"L'uomo ha inventato la conservazione alimentare: prima sotto sale e sott'olio, e ancora oggi con questi metodi naturali."),
 (1001.9,"Sotto sale, sott'olio e sott'aceto sono conservazioni naturali che garantiscono un lungo mantenimento dell'alimento.")],
 ["tecnologia","conservazione"]),
(3,"Gli OGM","c",None,[
 (1023.0,"Con la pastorizzazione e la liofilizzazione le tecnologie entrano nell'alimentazione."),
 (1050.3,"Nel 2000 arrivano gli OGM, cioè gli organismi geneticamente modificati."),
 (1066.0,"È importante tenere a mente queste tappe per capire l'evoluzione dell'alimentazione.")],
 ["OGM","evoluzione"]),
(4,"Che cos'è un alimento","c",None,[
 (1106.0,"Per essere considerato alimento deve rispondere a quattro requisiti fondamentali."),
 (1114.0,"Deve contenere almeno un principio nutritivo."),
 (1143.9,"Deve essere ingerito e quindi commestibile, da crudo o cotto.")],
 ["quattro requisiti","principio nutritivo","commestibile"]),
(4,"Che cos'è un alimento","c",None,[
 (1151.0,"Deve avere caratteristiche organolettiche accettabili: l'aspetto, per esempio di una mela."),
 (1195.5,"Non deve contenere sostanze tossiche o velenose."),
 (1204.0,"I funghi velenosi non sono alimenti, anche se contengono proteine e vitamine.")],
 ["organolettiche","tossiche"]),
(4,"La classificazione merceologica","c",None,[
 (1260.9,"Nella classificazione merceologica seguiamo l'origine dell'alimento: minerale, vegetale, fungina o animale."),
 (1287.4,"Origine minerale: il sale da cucina e l'acqua."),
 (1299.0,"Origine vegetale: ortaggi, frutta, oli, bevande, cereali e derivati dei cereali.")],
 ["merceologica","origine"]),
(4,"Origine e aspetto produttivo","c",None,[
 (1312.0,"Origine fungina: i funghi e i tartufi."),
 (1318.9,"Origine animale: le carni, il latte, le uova e i derivati del latte."),
 (1332.7,"Secondo l'aspetto produttivo: alimenti freschi o simili freschi, conservati e trasformati.")],
 ["fungina","animale","produttivo"]),
(4,"Freschi, conservati, trasformati","c",None,[
 (1342.0,"Alimenti freschi: la carne, le uova, le verdure di stagione e la frutta."),
 (1359.0,"Alimenti conservati: il prodotto in scatola, il surgelato e l'alimento sottovuoto."),
 (1380.1,"Alimenti trasformati: l'industria alimentare li modifica con la tecnologia, come yogurt, formaggi, birra, vino e salumi.")],
 ["freschi","conservati","trasformati"]),
(4,"La classificazione per funzione","c",None,[
 (1411.0,"Un'altra classificazione si basa sulle funzioni dei nutrienti: alimenti energetici, plastici, regolativi e protettivi."),
 (1435.0,"Alimenti energetici: ci danno energia, con glucidi e lipidi."),
 (1458.0,"Alimenti plastici: ricchi di proteine, ci aiutano a formare e rigenerare i tessuti.")],
 ["energetici","plastici","regolativi"]),
(4,"I gruppi alimentari","c",None,[
 (1504.0,"Alimenti regolativi e protettivi: ricchi di vitamine, fitocomposti e sali minerali, come la frutta."),
 (1540.0,"Nel 2003 l'INRAN (Istituto Nazionale di Ricerca per gli Alimenti e la Nutrizione) e il MiPAAF hanno proposto cinque gruppi di alimenti."),
 (1589.0,"Gli alimenti primari sono essenziali per la vita; quelli accessori sono superflui.")],
 ["INRAN","cinque gruppi","primari","accessori"]),
(4,"Il primo gruppo","T","img25",[
 (1648.0,"Il primo gruppo comprende cereali, derivati e tuberi."),
 (1650.5,"Apportano carboidrati, proteine, vitamine e fibra alimentare.")],
 ["cereali","tuberi","fibra"]),
(4,"Gruppi II e III","T","img27",[
 (1663.0,"Gruppo II: frutta e ortaggi, ricchi di fitocomposti e vitamine."),
 (1681.0,"Gruppo III: latte e derivati, con proteine ad alto valore biologico, sali minerali, vitamine e grassi.")],
 ["frutta e ortaggi","latte e derivati"]),
(4,"Gruppi IV e V","T","img27",[
 (1694.0,"Gruppo IV: carne, pesci, uova e legumi, con proteine ad alto valore biologico e vitamine."),
 (1709.0,"Gruppo V: grassi e oli da condimento, come olio d'oliva, olio di semi e margarina."),
 (1733.0,"È importante limitare i grassi: un consumo eccessivo ha conseguenze negative.")],
 ["carne, pesci, uova","legumi","oli da condimento"]),
(5,"Misurare il corpo e il fabbisogno","c",None,[
 (1789.0,"La scienza alimentare riguarda anche la massa corporea e il fabbisogno energetico."),
 (1803.7,"Non siamo tutti uguali: cambiamo corporatura, altezza, lavoro e attività fisica."),
 (1868.6,"La dieta non è una restrizione per dimagrire, ma un buon stile di vita.")],
 ["massa corporea","fabbisogno energetico"]),
(5,"FE e IMC","c",None,[
 (1897.0,"Il fabbisogno energetico, cioè FE, serve per ottenere un buon stato di salute."),
 (1924.0,"Il FE (fabbisogno energetico) è il prodotto tra il MB (metabolismo basale) e il LAF (livello di attività fisica)."),
 (1958.6,"L'IMC (indice di massa corporea) è il rapporto tra il peso espresso in kg e l'altezza in metri al quadrato.")],
 ["FE","MB","LAF","IMC"]),
(5,"L'indice di massa corporea","L","img29",[
 (1979.0,"Con l'IMC capiamo se un individuo è in sottopeso, normopeso, sovrappeso o obeso."),
 (1992.0,"Il sottopeso comprende anche la grave magrezza."),
 (1999.0,"Il sovrappeso arriva all'obesità lieve, moderata e grave: più alto il livello, più alti i rischi di malattie.")],
 ["sottopeso","normopeso","sovrappeso","obesità"]),
(5,"I livelli dell'IMC","T","img31",[
 (2029.0,"Questi livelli si capiscono grazie all'indice di massa corporea (IMC)."),
 (2061.0,"I LARN sono livelli di riferimento che specialisti e nutrizionisti usano per capire in che intervallo si trova una persona.")],
 ["IMC","LARN"]),
(5,"Le tabelle dei LARN","T","img33",[
 (2083.8,"Le tabelle di riferimento ci dicono se i valori dell'individuo sono nella norma o devono essere modificati."),
 (2110.0,"Le tabelle dei LARN considerano l'età di riferimento e il sesso.")],
 ["tabelle","età","sesso"]),
(5,"Quante chilocalorie ci servono","T","img35",[
 (2125.0,"A seconda dell'età e del sesso consumiamo chilocalorie (kcal) diverse."),
 (2144.0,"Un bambino ha bisogno di 2000 kcal, una bambina di 1800 kcal."),
 (2157.4,"Con un lavoro pesante una donna ha bisogno di 4300 kcal.")],
 ["kcal","età","sesso"]),
(5,"Quante chilocalorie ci servono","T","img35",[
 (2168.0,"Una donna in gravidanza ha bisogno di 2200 kcal."),
 (2177.7,"Una donna con un lavoro sedentario ha bisogno di 2000 kcal; un uomo, di 2500 kcal."),
 (2196.0,"Per questo si fa riferimento a età, sesso, corporatura e altezza dell'individuo.")],
 ["gravidanza","sedentario"]),
(5,"Come distribuire le calorie","L","img37",[
 (2211.0,"È importante distribuire l'alimentazione in cinque pasti diversi."),
 (2228.8,"Colazione: almeno il 20% delle calorie totali giornaliere; spuntino 5%; pranzo 40%."),
 (2246.0,"Merenda 5% e cena 30% delle calorie totali giornaliere.")],
 ["20%","40%","30%","5%"]),
(5,"La ripartizione dei nutrienti","c",None,[
 (2251.1,"La ripartizione dei nutrienti dipende dall'età."),
 (2258.0,"Gli adolescenti, in fase di crescita, assumono circa il 55% di glucidi, il 30% di lipidi e il 15% di protidi."),
 (2268.8,"Negli adulti, che non crescono più, i protidi scendono al 12%.")],
 ["adolescenti","adulti","protidi"]),
(5,"La ripartizione dei nutrienti","c",None,[
 (2310.0,"I glucidi salgono al 55% per gli adolescenti e al 60% per gli adulti."),
 (2338.0,"La ripartizione delle calorie resta uguale: colazione 20%, spuntini 5%, pranzo 40% e cena 30%.")],
 ["glucidi 60%","glucidi 55%"]),
(6,"I LARN","c",None,[
 (2346.9,"I LARN sono i Livelli di Assunzione di Riferimento di Nutrienti e di energia."),
 (2361.0,"Sono elaborati dalla SINU (Società Italiana di Nutrizione Umana), con una dieta dedicata agli italiani."),
 (2377.0,"Per gli adulti: proteine 0,9 g per kg di peso corporeo al giorno.")],
 ["LARN","SINU","proteine"]),
(6,"I LARN: proteine e lipidi","c",None,[
 (2393.0,"Per una persona di 55 kg: 0,9 g × 55 kg di proteine al giorno."),
 (2406.0,"Lipidi: 20-30% delle calorie totali giornaliere, fino al 35% con una dieta a basso apporto di glucidi."),
 (2437.0,"Gli acidi grassi saturi non devono superare il 10%.")],
 ["lipidi","grassi saturi"]),
(6,"I LARN: i grassi","c",None,[
 (2450.7,"Gli acidi grassi insaturi devono essere tra il 5% e il 10% dell'energia totale."),
 (2465.0,"Da evitare gli acidi grassi trans; il colesterolo deve essere inferiore a 300 mg al giorno."),
 (2479.4,"I grassi trans sono nocivi: impediscono la corretta assimilazione dei nutrienti.")],
 ["insaturi","trans","colesterolo"]),
(6,"I LARN: i glucidi","c",None,[
 (2514.6,"Glucidi: 45-60% delle calorie totali giornaliere."),
 (2530.0,"Da preferire alimenti a basso indice glicemico e ricchi di fibra."),
 (2535.8,"I glucidi semplici non devono superare il 15% dell'energia giornaliera; va limitato anche il fruttosio.")],
 ["glucidi","fibra","fruttosio"]),
(6,"Micronutrienti e Linee guida","c",None,[
 (2577.1,"I LARN indicano soprattutto i macronutrienti."),
 (2589.0,"Anche i micronutrienti hanno tabelle di riferimento: carenze o eccessi possono essere nocivi."),
 (2616.0,"Le Linee guida del CREA (Centro di Ricerca Alimenti e Nutrizione) rendono i LARN più comprensibili ai cittadini.")],
 ["micronutrienti","CREA"]),
(6,"Le Linee guida del CREA","T","img40",[
 (2636.6,"Le Linee guida sono 13 direttive, arrivate nel 2018 e divise in quattro blocchi principali."),
 (2660.2,"Blocco I, Bilancia i nutrienti e mantieni il peso: controlla il peso e mantieniti attivo."),
 (2697.9,"Blocco II, Più è meglio: più frutta e verdura, più cereali integrali e legumi, e tanta acqua.")],
 ["13 linee guida","4 blocchi"]),
(6,"Meno è meglio, varietà e sicurezza","T","img40",[
 (2717.8,"Blocco III, Meno è meglio: scegli i grassi migliori, come l'olio extravergine d'oliva, e limitane la quantità."),
 (2750.3,"Il sale deve essere poco, e si consiglia il sale iodato."),
 (2757.0,"Blocco IV, Varietà, sicurezza e sostenibilità: un'alimentazione varia.")],
 ["olio extravergine","sale iodato","varietà"]),
(6,"Varietà, sicurezza e sostenibilità","c",None,[
 (2768.0,"Con un'alimentazione varia otteniamo tutti i macronutrienti e micronutrienti utili."),
 (2818.8,"Consigli speciali: attenzione alla dieta e agli integratori senza basi scientifiche."),
 (2830.6,"Sicurezza dell'alimento: dipende anche da come lo acquistiamo, lo conserviamo e lo trattiamo.")],
 ["varietà","integratori","sicurezza"]),
(6,"Sostenibilità","c",None,[
 (2854.0,"Sostenibilità delle diete: tutti possiamo contribuire, scegliendo alimenti prodotti con minore impatto ambientale, per noi, per chi ci circonda e per l'ambiente.")],
 ["sostenibilità","ambiente"]),
(7,"La Dieta Mediterranea","L","img43",[
 (2905.9,"La dieta mediterranea è la dieta più utilizzata per il benessere."),
 (2926.0,"È stata riconosciuta dall'UNESCO patrimonio dell'umanità."),
 (2934.5,"Privilegia gli alimenti vegetali, i cereali integrali, il pesce e l'olio d'oliva.")],
 ["UNESCO","vegetali","olio d'oliva"]),
(7,"Dieta significa stile di vita","c",None,[
 (2958.4,"Con dieta intendiamo un buon stile di vita, non restrizioni."),
 (2967.3,"La dieta mediterranea previene le malattie della civilizzazione, come obesità e diabete."),
 (2998.0,"La dieta vegetariana non è una dieta specifica: è un'area vasta di diete.")],
 ["stile di vita","obesità","diabete"]),
(7,"Le diete vegetariane","c",None,[
 (3022.0,"La dieta vegetariana non ammette il consumo di carne, di animali terrestri o acquatici."),
 (3038.5,"Dieta latte ovo vegetariana: alimenti vegetali, uova, latte e derivati."),
 (3053.5,"Dieta latto vegetariana: alimenti vegetali, latte e derivati.")],
 ["vegetariana","latte","uova"]),
(7,"Altre diete vegetariane","c",None,[
 (3076.4,"Dieta ovo vegetariana: alimenti vegetali e uova."),
 (3107.5,"Dieta pesco vegetariana: include ogni tanto la carne del pesce, con restrizioni minori."),
 (3125.2,"Dieta vegana o vegetaliana: solo alimenti del regno vegetale, senza animali né derivati.")],
 ["ovo","pesco","vegana"]),
(7,"Le diete più restrittive","c",None,[
 (3150.0,"Dieta crudista: alimenti praticamente crudi o non trattati termicamente."),
 (3163.2,"Dieta fruttariana: solo frutta fresca e secca."),
 (3174.0,"Queste diete non forniscono tutti i nutrienti: serve uno specialista per evitare carenze di vitamine e protidi.")],
 ["crudista","fruttariana","specialista"]),
(7,"La dieta ipocalorica","c",None,[
 (3215.0,"Il programma dietetico ipocalorico serve per la cura dell'obesità ed è seguito da un dietologo."),
 (3251.8,"Deve equilibrare il fabbisogno giornaliero e favorire un sano stile di vita."),
 (3273.4,"Vanno evitate le diete drastiche: il calo di peso è rapido, ma poi arriva l'effetto yo-yo.")],
 ["ipocalorico","dietologo","diete drastiche"]),
(7,"Alimentazione sostenibile","c",None,[
 (3306.0,"Effetto yo-yo: la tendenza a ingrassare subito dopo essere dimagriti, anche mangiando in modo normale."),
 (3366.0,"Una dieta equilibrata considera l'impronta ecologica, l'impronta di carbonio e l'impronta idrica."),
 (3382.0,"Si privilegiano alimenti a basso impatto ambientale: un chilo di patate ha un'impronta idrica molto più bassa di un chilo di carne di maiale.")],
 ["yo-yo","impronta idrica","impronta di carbonio"]),
(8,"Gli enti italiani","c",None,[
 (3435.0,"Si occupano degli alimenti e dei processi nutrizionali il CREA e la SINU (Società Italiana di Nutrizione Umana)."),
 (3450.7,"Il Ministero dell'Agricoltura e della Sovranità alimentare (MASAF, ex MIPAAF)."),
 (3466.9,"Il Ministero dell'Istruzione e del Merito (MIM) e il Ministero dell'Università e della Ricerca (MUR).")],
 ["CREA","SINU","MASAF"]),
(8,"Ministeri e sostenibilità","c",None,[
 (3477.2,"Il Ministero delle Imprese e del Made in Italy (MIMIT, ex MISE)."),
 (3506.6,"La Carta di Milano, dell'Expo Milano 2015, indica direttive per una alimentazione sostenibile."),
 (3547.7,"L'Agenda 2030 riguarda lo sviluppo sostenibile.")],
 ["MIMIT","Carta di Milano","Agenda 2030"]),
(8,"Gli enti europei e internazionali","c",None,[
 (3555.0,"EFSA (European Food Safety Authority): Autorità Europea per la Sicurezza Alimentare, con sede a Parma."),
 (3566.3,"OMS (Organizzazione Mondiale della Sanità) e FAO (Food and Agriculture Organization), con sede a Roma."),
 (3586.4,"FDA (Food and Drug Administration), negli Stati Uniti; UNICEF, Fondo delle Nazioni Unite per l'Infanzia.")],
 ["EFSA","OMS","FAO","FDA","UNICEF"]),
(8,"Verso le prossime lezioni","c",None,[
 (3611.2,"Abbiamo visto i punti fondamentali per iniziare con l'alimentazione e la nutrizione dell'uomo."),
 (3632.1,"Il primo passo sarà analizzare alimento per alimento: i cereali, gli ortaggi, i funghi, i legumi."),
 (3648.0,"Capiremo come avvengono i processi con cui l'organismo li assimila.")],
 ["alimento per alimento"]),
]
IMG = {"img5":"i-005.jpg","img6":"i-006.jpg","img8":"i-008.jpg","img11":"i-011.jpg","img13":"i-013.jpg","img16":"i-016.jpg",
 "img25":"i-025.jpg","img27":"i-027.jpg","img29":"i-029.jpg","img31":"i-031.jpg","img33":"i-033.jpg","img35":"i-035.jpg",
 "img37":"i-037.jpg","img40":"i-040.jpg","img43":"i-043.jpg"}
