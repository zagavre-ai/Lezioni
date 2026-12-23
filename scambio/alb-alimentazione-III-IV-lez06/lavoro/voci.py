import json
V = {}
V['A0_BENVENUTO'] = "Benvenuti alla lezione «I derivati». Oggi parliamo dei derivati di origine animale: le uova, il latte, lo yogurt e i formaggi."
V['A0_ARGOMENTI'] = "Ecco gli argomenti della lezione. Primo: le uova e gli ovoprodotti. Secondo: il latte. Terzo: lo yogurt. Quarto: i formaggi, con la ricotta e il mascarpone."
V['AP1_FRESCHEZZA'] = ("Sai come si riconosce un uovo fresco? Con il passare dei giorni l'uovo perde acqua, che evapora attraverso la porosità del guscio, e la camera d'aria diventa più grande. "
 "Per questo si usa la speratura: si osserva l'uovo in controluce davanti a una sorgente luminosa intensa. Nell'uovo fresco la camera d'aria non supera i quattro, cinque millimetri e il tuorlo sta al centro. "
 "Un altro metodo è la soluzione salina: si immerge l'uovo crudo in acqua con una concentrazione di sale al dieci per cento. "
 "Infine, se l'uovo è sgusciato, il tuorlo fresco è convesso e sollevato e l'albume resta compatto intorno al tuorlo. Nell'uovo vecchio, invece, il tuorlo è piatto e l'albume si spande, fluido e acquoso.")
V['AP1B_UOVOSODO'] = ("Hai mai visto una patina verdastra intorno al tuorlo di un uovo sodo? Succede con una cottura prolungata. Gli ioni di zolfo dell'albume si legano agli ioni di ferro del tuorlo e formano il solfuro ferroso. "
 "Questo composto crea la patina verde, dà un odore meno gradevole e rende l'alimento più pesante per lo stomaco: per questo la cottura prolungata diminuisce la digeribilità dell'uovo.")
V['AP2_OMOGENEIZZAZIONE'] = ("Perché in certi latti il grasso non sale in superficie? Nel latte a riposo i grassi tendono ad affiorare e formano il velo di panna. "
 "Nell'omogeneizzazione, invece, il latte passa attraverso fori piccolissimi ad alta pressione. I globuli di grasso originali, di circa quaranta micron, si rompono in particelle molto più minute, da due a quattro micron. "
 "Così il grasso non affiora più: il latte diventa più uniforme, di colore più bianco e maggiormente digeribile.")
V['AP2B_TRATTAMENTI'] = ("Tre trattamenti termici a confronto. La pastorizzazione H T S T, cioè alta temperatura per breve tempo, scalda il latte a una temperatura tra i settantacinque e gli ottanta gradi per quindici secondi, sotto il punto di ebollizione. "
 "Il trattamento U H T, cioè ultra alta temperatura, arriva tra i centoquaranta e i centocinquanta gradi per circa tre secondi, con confezionamento asettico. "
 "La sterilizzazione classica usa centoventi gradi in autoclave e distrugge ogni forma microbica, comprese le spore.")
V['AP3_YOGURT'] = ("Da dove viene la parola yogurt? Deriva da una parola turca che significa latte denso. Ma che cosa succede al latte? Dopo la pastorizzazione viene raffreddato a una temperatura tra i quarantadue e i quarantacinque gradi, "
 "e vengono aggiunti gli starter, cioè le colture dei batteri selezionati: lo Streptococcus thermophilus e il Lactobacillus bulgaricus. "
 "I batteri lattici usano l'enzima lattasi per scindere il lattosio in glucosio e galattosio, e poi trasformano gli zuccheri in acido lattico. "
 "Perché il prodotto si chiami yogurt, questi fermenti devono restare vivi e vitali fino al momento del consumo.")
V['AP4_FORMAGGIO'] = ("Sai perché il formaggio si definisce latte diventato adulto? Perché è nato dall'esigenza dell'uomo di conservare il latte per il domani. "
 "Si ritiene che sia stato inventato dai pastori della Mesopotamia, tra l'ottomila e il seimila avanti Cristo. Oggi in Italia esistono oltre cinquecento tipologie di formaggi. "
 "Il latte si trasforma in un coagulo, la cagliata, con l'aggiunta di caglio, cioè un complesso di enzimi estratti di solito dallo stomaco di vitelli, agnelli o capretti. "
 "Poi la cagliata viene rotta con strumenti come la lira o lo spino, per separare la parte solida dal siero.")
# mappe: lette nodo per nodo con le parole del docente
V['M1_UOVA'] = ("Com'è strutturato l'uovo e quali proprietà tecnologiche ha? "
 "Struttura e composizione. Albume, sessanta per cento: acqua, ottantotto per cento; proteine, dodici per cento, ovoalbumina; lisozima, antibatterico; avidina, indigeribile se cruda. "
 "Tuorlo, trenta per cento: lipidi, trigliceridi, lecitina; proteine, fosvitina; vitamine A, D, B; antiossidanti, luteina. Camera d'aria: indica freschezza. "
 "Classificazione e rintracciabilità. Codice sul guscio: metodo di allevamento, Stato, comune, provincia. "
 "Metodi di allevamento: zero, biologico; uno, all'aperto; due, a terra; tre, in gabbia. "
 "Qualità commerciale: categoria A, fresche; categoria B, industria; extra, freschissime fino al nono giorno. "
 "Peso: S, cioè piccole, meno di cinquantatré grammi; M, cioè medie, da cinquantatré a sessantatré grammi; L, cioè grandi, da sessantatré a settantatré grammi; XL, cioè grandissime, settantatré grammi o più. "
 "Proprietà tecnologiche. Potere schiumogeno: albume, meringhe. Potere emulsionante: tuorlo, maionese. Potere coagulante e colorante: creme, pasta, sformati.")
V['M2_LATTE'] = ("Com'è fatto il latte, come viene trattato e come viene prodotto? "
 "Struttura e composizione. Acqua, da ottantasette a ottantotto per cento. Proteine, da tre a tre virgola cinque per cento: caseina, settantotto per cento; sieroproteine. Lipidi, tre virgola cinque per cento, grassi saturi. Lattosio, da quattro virgola cinque a cinque per cento, fermentabile. "
 "Classificazione commerciale. Intero: almeno tre virgola due per cento di grasso. Parzialmente scremato: da uno virgola cinque a uno virgola otto per cento. Scremato: al massimo zero virgola cinque per cento. Speciali: H D, cioè alta digeribilità, delattosato; bio; E S L, cioè lunga conservazione; polvere. "
 "Processo di produzione. Mungitura, filtrazione, refrigerazione, pulitura, degasatura, standardizzazione del grasso, omogeneizzazione. "
 "Trattamenti termici. Pastorizzazione H T S T, cioè alta temperatura per breve tempo: da settantacinque a ottanta gradi per quindici secondi. Sterilizzazione e U H T, cioè ultra alta temperatura: da centoventi a centocinquanta gradi. Lunga conservazione. Possibile reazione di Maillard.")
V['M3_YOGURT'] = ("Come si produce lo yogurt e quali tipi esistono? "
 "Produzione. Fermentazione del latte tramite Streptococcus thermophilus e Lactobacillus bulgaricus. "
 "Metodi. A coagulo intero, nei vasetti. A coagulo omogeneo, nei serbatoi. "
 "Varietà. Probiotico: ceppi vitali. Prebiotico: fibre, inulina. Simbiotico: probiotico più prebiotico.")
V['M4_FORMAGGI'] = ("Come si producono i formaggi e come si classificano? "
 "Processo di produzione. Coagulazione della caseina, cagliata, rottura, sgrondo, formatura, salatura, maturazione. "
 "Tipi di coagulazione. Presamica: caglio, enzimi. Acida: batteri o acidi. "
 "Classificazione. Per latte: vaccino, pecorino, caprino. Per grasso: grassi, semigrassi, magri. Per pasta: molle, dura. Per maturazione: fresca, media, lunga. "
 "Tutela. D O P, cioè Denominazione d'Origine Protetta: cinquantatré formaggi italiani. S T G, cioè Specialità Tradizionale Garantita: mozzarella. Presìdi Slow Food. "
 "Latticini particolari. Ricotta: dal siero, coagulazione delle sieroproteine a una temperatura di ottantacinque, novanta gradi. Mascarpone: dalla panna, coagulazione acido-termica a ottanta, novanta gradi.")
V['M5_SINTESI'] = ("Derivati: sintesi generale. "
 "Uova. Struttura: albume e tuorlo. Proprietà tecnologiche: schiuma, emulsione, coagulazione. Rintracciabilità: codice sul guscio. "
 "Latte. Composizione: acqua, caseina, grassi, lattosio. Trattamenti: pastorizzazione, U H T, cioè ultra alta temperatura. Classificazione: intero, parzialmente scremato, scremato. "
 "Yogurt. Fermentazione lattica. Probiotico, prebiotico, simbiotico. "
 "Formaggi. Coagulazione: presamica o acida. Classificazioni: latte, grasso, pasta, maturazione. Prodotti speciali: ricotta, mascarpone.")
V['P1_UOVA'] = ("L'albume è circa il sessanta per cento dell'uovo e il tuorlo circa il trenta per cento. "
 "L'avidina dell'albume lega la biotina, cioè la vitamina H, ma la cottura la inattiva. "
 "Il primo numero del codice sul guscio indica l'allevamento: zero biologico, uno all'aperto, due a terra, tre in gabbia. "
 "Le uova di categoria A sono fresche, quelle di categoria B vanno all'industria; S, M, L e XL indicano il peso. "
 "L'albume è schiumogeno, il tuorlo è emulsionante, e il calore coagula le proteine.")
V['P2_LATTE'] = ("Il latte contiene circa l'ottantasette, ottantotto per cento di acqua, e le proteine sono il tre, tre virgola cinque per cento. "
 "La caseina è la proteina principale: con il caglio precipita e permette di fare i formaggi. "
 "L'omogeneizzazione rompe i globuli di grasso, così il grasso non affiora. "
 "La pastorizzazione H T S T scalda il latte da settantacinque a ottanta gradi per quindici secondi; l'U H T, cioè ultra alta temperatura, da centoquaranta a centocinquanta gradi per circa tre secondi. "
 "Il latte intero ha almeno tre virgola due per cento di grasso; lo scremato, al massimo zero virgola cinque.")
V['P3_YOGURT'] = ("Lo yogurt si ottiene dalla fermentazione del latte con Streptococcus thermophilus e Lactobacillus bulgaricus. "
 "I fermenti devono restare vivi e vitali fino al consumo. "
 "Con il coagulo intero si fermenta nei vasetti; con il coagulo omogeneo, in grandi serbatoi. "
 "Lo yogurt può essere probiotico, prebiotico o simbiotico. "
 "Le linee guida raccomandano tre porzioni al giorno di latte o yogurt da centoventicinque millilitri ciascuna.")
V['P4_FORMAGGI'] = ("Il formaggio si ottiene dal latte con un processo di coagulazione: presamica, con il caglio, oppure acida. "
 "Le fasi sono: coagulazione, rottura della cagliata, sgrondo del siero, formatura, salatura e maturazione. "
 "I formaggi si classificano per latte, contenuto di grasso, consistenza della pasta, temperatura di cottura e tempo di maturazione. "
 "D O P, cioè Denominazione d'Origine Protetta, in Italia riguarda cinquantatré formaggi; l'unica S T G, cioè Specialità Tradizionale Garantita, è la mozzarella vaccina. "
 "Ricotta e mascarpone non sono formaggi: la ricotta nasce dal siero, il mascarpone dalla panna.")
V['G_GLOSSARIO'] = ("Il glossario della lezione. "
 "Albume: la parte chiara e viscosa dell'uovo, che circonda il tuorlo. "
 "Tuorlo: la parte centrale e sferica dell'uovo. "
 "Camera d'aria: lo spazio all'estremità più larga dell'uovo, la cui dimensione indica la freschezza. "
 "Speratura: l'osservazione dell'uovo in controluce. "
 "Ovoprodotti: preparati ottenuti da uova sgusciate, dal solo tuorlo o dal solo albume. "
 "Caseina: la principale proteina del latte; precipita con il caglio. "
 "Omogeneizzazione: rompe i globuli di grasso del latte in particelle più minute. "
 "H T S T, cioè alta temperatura per breve tempo: la pastorizzazione del latte. "
 "U H T, cioè ultra alta temperatura: il trattamento a centoquaranta, centocinquanta gradi. "
 "Starter: le colture di batteri selezionati aggiunte al latte per fare lo yogurt. "
 "Probiotico, prebiotico, simbiotico: ceppi vitali, fibre come l'inulina, oppure entrambi. "
 "Cagliata: il coagulo che si forma dal latte. "
 "Caglio: un complesso di enzimi estratti di solito dallo stomaco di vitelli, agnelli o capretti. "
 "D O P, cioè Denominazione d'Origine Protetta, e S T G, cioè Specialità Tradizionale Garantita: i marchi europei che tutelano i formaggi.")
V['R_RIPASSO_FINALE'] = ("Ripasso finale, argomento per argomento. "
 "Uova: albume e tuorlo, codice sul guscio, categorie e pesi, poteri schiumogeno, emulsionante e coagulante. "
 "Latte: acqua, caseina, grassi e lattosio; omogeneizzazione, pastorizzazione e U H T, cioè ultra alta temperatura. "
 "Yogurt: fermentazione lattica con Streptococcus thermophilus e Lactobacillus bulgaricus; probiotico, prebiotico, simbiotico. "
 "Formaggi: coagulazione presamica o acida, fasi della lavorazione e classificazioni; ricotta e mascarpone non sono formaggi.")
V['SP_SPIEGONE'] = ("Ripassiamo quello che abbiamo visto nella parte precedente. "
 "Cominciamo dalle uova. Il guscio è di carbonato di calcio e permette gli scambi gassosi. L'albume è circa il sessanta per cento dell'uovo ed è formato da acqua per l'ottantotto per cento e da proteine per il dodici per cento: tra queste l'ovoalbumina, il lisozima, che è antibatterico, e l'avidina, che lega la biotina ed è inattivata dalla cottura. "
 "Il tuorlo è circa il trenta per cento, con lipidi, proteine come la fosvitina, ferro, fosforo, calcio e vitamine. Il codice sul guscio indica l'allevamento, con i numeri da zero a tre, lo Stato, la provincia e il comune. "
 "Le uova di categoria A sono fresche, quelle di categoria B vanno all'industria, e le taglie S, M, L e XL indicano il peso. La freschezza si controlla con la camera d'aria, con la speratura e con la soluzione salina. "
 "Poi il latte. È l'unico alimento naturale completo che sostiene la crescita dei mammiferi. Contiene acqua, proteine, soprattutto caseina, lipidi, lattosio, sali minerali e vitamine. "
 "Dopo la mungitura il latte viene filtrato, refrigerato, pulito, degasato, standardizzato nel grasso e omogeneizzato. Poi viene risanato con la pastorizzazione H T S T, la sterilizzazione o il trattamento U H T. "
 "In commercio troviamo il latte intero, parzialmente scremato e scremato, e tante tipologie speciali, come il latte biologico, il latte H D, cioè ad alta digeribilità, e il latte in polvere.")
V['CO_COMPITI'] = ("COMPITI_TESTO_DA_COMPILARE")
json.dump([{'nome': k, 'testo': v} for k, v in V.items()], open('voci_tmp.json', 'w'), ensure_ascii=False, indent=1)
print(len(V), sum(len(v.split()) for v in V.values()), 'parole')
