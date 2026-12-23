# Testi per le voci Kore (numeri e anni in lettere; nomi latini come sono; mai il nome della prof)
import json
V={}
V['INTRO1']=["Benvenuti alla lezione di Ideazione, progettazione e industrializzazione dei prodotti di moda.",
 "Oggi parliamo del costume romano.",
 "Vedremo la civiltà e la società dell'antica Roma, l'evoluzione dei costumi, l'abbigliamento civile e militare, le calzature e la cura della bellezza.",
 "Gli argomenti sono sei: la civiltà romana e le fibre dei vestiti; l'abbigliamento maschile; l'abbigliamento femminile e la cosmesi; il costume nelle opere d'arte; il costume nei dettagli; il togato di età repubblicana."]
V['B1']=["Torniamo dalla professoressa."]
V['SP1']=["Ripassiamo insieme quello che abbiamo visto nella Parte precedente."]
V['A1']=["Come si faceva il bagno nell'antica Roma?",
 "Le terme erano grandi complessi aperti a tutta la popolazione. Le celebri terme di Caracalla potevano ospitare fino a duemilatrecento persone contemporaneamente.",
 "Il percorso cominciava dallo spogliatoio, detto apodyterium. Poi si passava alle sale per i massaggi con unguenti e profumi, alle vasche d'acqua a temperature differenziate e alle palestre.",
 "E per togliere dalla pelle il sudore e gli oli? Si usava lo strigile, cioè uno strumento metallico ricurvo."]
V['A2']=["Quanto valeva la seta nell'antica Roma?",
 "La seta era un prezioso materiale importato dalla Cina a partire dal primo secolo dopo Cristo.",
 "La seta grezza costava così tanto che il filato di seta pura veniva scambiato per un valore corrispondente a un chilogrammo di oro. E la seta tinta di porpora triplicava questa cifra: diventava un privilegio esclusivo dell'imperatore.",
 "I romani erano anche maestri nella tintura. Preferivano le tonalità calde, come gialli, aranciati, rossi e viola, specialmente nel guardaroba femminile."]
V['A3']=["La toga: il vero costume nazionale del cittadino libero.",
 "Nel periodo più antico la parola toga indicava ogni mantello avvolgente, usato da uomini e donne. Durante l'impero diventa il simbolo formale del cittadino libero: serve per accedere al Foro, parlare con i magistrati e partecipare ai riti religiosi.",
 "La forma cambia nel tempo: da un quadrato di centocinquanta per centocinquanta centimetri, o un rettangolo di duecento per centocinquanta, fino a un'ellisse gigante di seicento per duecentotrenta centimetri.",
 "Indossarla è così laborioso che serve l'aiuto di uno schiavo specializzato, chiamato vestipicium."]
V['A4']=["Lo sapevi? La parola incinta nasce dall'assenza del cingulum, la cintura posta sotto il seno, durante la gravidanza.",
 "E quanto tempo richiedeva la cura della bellezza? Moltissimo. Serviva una vasta gamma di strumenti, custoditi in scatole chiamate capsae.",
 "Questo insieme di cosmetici e accessori per la toeletta si chiama Mundus Muliebris: ampolle per profumi, vasetti per creme, specchi, pinzette, tinture, capelli posticci e il calamistrum per arricciare i capelli.",
 "I poeti ne ridevano. Marziale prende in giro una donna di nome Galla, e dice che la sua faccia sta in un centinaio di scatole e non dorme con lei."]
V['A5']=["Un'armatura che racconta una storia.",
 "Nella scultura di Prima Porta, degli anni tra il dodici e l'otto avanti Cristo, l'imperatore è in piedi, a capo scoperto, con il braccio destro alzato nell'atto di arringare le truppe.",
 "La statua riprende l'armonia del Doriforo greco e l'impostazione dell'Arringatore etrusco, ma con una regalità idealizzata, priva di segni d'età.",
 "La lorica è una corazza in bronzo dorato che aderisce perfettamente al torace. I bassorilievi narrano la restituzione delle insegne strappate a Crasso dai Parti. Sopra, il paludamentum: il mantello rosso porpora degli alti ufficiali, avvolto intorno ai fianchi."]
V['A6']=["Dalla lunghezza della tunica si capisce il ruolo.",
 "Per i soldati la tunica arriva fino al ginocchio, per facilitare i movimenti. Per gli attori e i mimi si ferma a metà coscia. Per i cittadini romani comuni arriva fino al polpaccio. Per i sacerdoti e i magistrati l'orlo si estende fino alla caviglia.",
 "Anche le toghe parlano. La toga virilis, in lana naturale, si indossa a diciassette anni, per entrare nella vita pubblica. La toga praetexta, bianca con un bordo purpureo, è per i magistrati, i sacerdoti e i ragazzi liberi fino a quattordici anni. La toga candida, resa bianchissima con zolfo e calce, è di chi concorre alle cariche pubbliche. La toga purpurea è dell'imperatore, emblema di potere assoluto."]
V['A7']=["Come si difendeva il legionario?",
 "Sopra la tunica interna indossava la lorica. La segmentata era fatta di bande orizzontali sovrapposte di metallo o cuoio. La squamata, di piccole lamelle metalliche cucite come le squame dei pesci. La lorica intera aveva spallacci incernierati e pendagli protettivi in cuoio con borchie di bronzo. La lorica da parata era in bronzo o ottone sbalzato, riservata alle massime autorità come Giulio Cesare.",
 "In testa, la galea: un elmo di ferro con un cimiero piumato. In vita, il cingulum militiae sostiene il gladio, la spada corta. Per difendersi, uno scudo; per combattere, il giavellotto detto pilo. Ai piedi, le caligae."]
V['A8']=["I gioielli raccontavano la ricchezza e il rango.",
 "L'anello, all'inizio in ferro e poi in oro, era usato come sigillo dai senatori. La collana era fatta di maglie d'oro intrecciate, con smeraldi e perle, oppure di sottili foglie d'edera unite da piccoli anelli d'oro.",
 "L'armilla era un bracciale d'oro a forma di serpente, con testa e coda cesellate. I crotalia erano orecchini con perle libere che tintinnavano a ogni movimento. La lunula, a mezzaluna, era un amuleto protettivo. La bulla, una sfera d'oro o di cuoio con talismani sacri, proteggeva i bambini maschi durante la crescita.",
 "Tutti questi ornamenti, insieme ai trucchi e agli specchi, erano conservati nelle capsae."]
V['A9']=["Come si indossava la toga sinus?",
 "Il tessuto è tagliato in forma ellittica e ripiegato a un terzo dell'asse longitudinale, per essere avvolto due volte intorno al corpo.",
 "Il telo di lana viene sollevato e adagiato sulla spalla sinistra, poi fatto passare sotto il braccio destro, dove crea un profondo drappeggio chiamato sinus, e infine ricade all'indietro.",
 "Vestirla è un vero rituale sociale: esprime il rango del cittadino e la sua adesione ai valori della Repubblica."]
V['M1']=["Che cosa sappiamo della civiltà romana e del suo costume?",
 "Al centro: civiltà romana e costume.",
 "Storia e società: fondazione di Roma nel settecentocinquantatré avanti Cristo; età regia; età repubblicana; età imperiale; distinzione tra patrizi e plebe.",
 "Infrastrutture e benessere: strade; acquedotti; terme; uso dello strigile per l'igiene.",
 "Fibre e colori: lana; lino; cotone; bisso marino; seta.",
 "Classificazione delle vesti: indumenta, capi infilati dalla testa; amictus, mantelli drappeggiati attorno al corpo."]
V['M2']=["Come si vestivano gli uomini romani?",
 "Al centro: abbigliamento maschile.",
 "Intimo e tuniche: subucula, la camicia; subligaculum, il perizoma; fasce protettive; colobium da lavoro; tuniche con clavi purpurei.",
 "La toga: simbolo del cittadino romano. Tipologie: virilis; praetexta; pulla; sordida; candida; purpurea; picta; contabulata.",
 "Mantelli da esterno: pallium; clamide; paenula; lacerna; laena; birro; abolla."]
V['M3']=["Come si vestivano le donne romane e come si truccavano?",
 "Al centro: abbigliamento femminile e cosmesi.",
 "Intimo: strophium; mammillare; subucula.",
 "Abito principale: la stola, una veste lunga, stretta sotto il seno con il cingulum.",
 "Mantello: la palla, un grande mantello drappeggiato.",
 "Occasioni particolari: tunica recta, l'abito nuziale; flammeus, il velo rosso o giallo della sposa; supparus, la tunica leggera.",
 "Ornamenti e cosmesi: rica; tutulus; vittae; focale; flabellum; ombrello; sudarium; calamistrum per arricciare i capelli."]
V['M4']=["Quali calzature, gioielli ed equipaggiamento militare usavano i romani?",
 "Al centro: calzature, gioielli e costume militare.",
 "Calzature: sculponea; soleae; socci; calcei; caligae.",
 "Copricapi: toga sul capo; petaso; pileus.",
 "Gioielli: bulla, l'amuleto infantile; collane; bracciali armille; orecchini crotalia; lunula.",
 "Equipaggiamento militare: lorica; galea; scudo; gladio; pilo; caligae militari."]
V['M5']=["Come è rappresentato il costume nelle opere d'arte?",
 "Al centro: il costume nelle opere d'arte.",
 "Augusto pontefice: tunica drappeggiata; calcei; toga sollevata sul capo; sinus e umbo.",
 "Augusto di Prima Porta: tunica al ginocchio; lorica decorata; faldine protettive; paludamentum rosso.",
 "Nobildonna di Pompei: stola in lino; fibule sulle spalle; palla porpora; sandalia in cuoio."]
V['MF']=["Ecco le cinque mappe della lezione.",
 "Prima mappa: la civiltà romana e il costume. Storia e società; infrastrutture e benessere; fibre e colori; classificazione delle vesti.",
 "Seconda mappa: l'abbigliamento maschile. Intimo e tuniche; la toga; mantelli da esterno.",
 "Terza mappa: l'abbigliamento femminile e la cosmesi. Intimo; abito principale; mantello; occasioni particolari; ornamenti e cosmesi.",
 "Quarta mappa: calzature, gioielli e costume militare. Calzature; copricapi; gioielli; equipaggiamento militare.",
 "Quinta mappa: il costume nelle opere d'arte. Augusto pontefice; Augusto di Prima Porta; nobildonna di Pompei."]
V['R1']=["Ripassiamo.","Roma nasce, secondo la tradizione, il ventuno aprile del settecentocinquantatré avanti Cristo.",
 "La sua storia ha tre periodi: l'età regia, l'età repubblicana e l'età imperiale.","La società ha due classi: i patrizi e i plebei.",
 "Le vesti si dividono in indumenta, che si infilano dalla testa, e amictus, che si avvolgono intorno al corpo.",
 "Le fibre sono lana, lino, cotone, seta e bisso.","Il filato di seta pura grezza si scambia con un chilogrammo di oro."]
V['R2']=["Ripassiamo.","La tunica è il capo di base: la indossano ricchi, poveri, cittadini e schiavi.",
 "Gli indumenti si dividono in interior ed exterior.","La toga è il simbolo del cittadino libero, e per indossarla serve il vestipicium.",
 "Gli altri mantelli sono pallium, clamide, paenula, laena, lacerna e abolla.",
 "Le calzature indicano il rango: i calcei dei senatori sono neri, quelli dei patrizi rossi."]
V['R3']=["Ripassiamo.","Il costume femminile è simile a quello maschile, ma con più colori e ornamenti.",
 "Sopra la subucula si indossa la stola, una veste lunga fino ai piedi, trattenuta dal cingulum.",
 "All'esterno la matrona si avvolge nella palla, un grande mantello rettangolare.",
 "Rica, tutulus, vittae e focale decorano il capo e il collo.",
 "Gli strumenti per la bellezza stanno nelle capsae: l'insieme si chiama Mundus Muliebris."]
V['R4']=["Ripassiamo.","Augusto, come sommo sacerdote, ha il capo velato: è il modello del togato romano.",
 "La toga sinus ha un profondo drappeggio, il sinus, e un risvolto sul davanti, l'umbo.",
 "A Prima Porta l'imperatore indossa lorica, faldine e paludamentum.",
 "La lorica racconta la restituzione delle insegne strappate a Crasso dai Parti.",
 "La nobildonna di Pompei indossa la stola, la palla e i sandalia."]
V['R5']=["Ripassiamo.","La lunghezza della tunica indica il ruolo: al ginocchio per i soldati, al polpaccio per i cittadini, alla caviglia per sacerdoti e magistrati.",
 "Le toghe indicano età, carica e condizione: virilis, praetexta, pulla, sordida, candida, purpurea, picta e contabulata.",
 "Il legionario porta lorica, galea, gladio, scudo e pilo.","I giovani patrizi portano la bulla, un ciondolo con amuleti protettivi.",
 "I gioielli sono anello, collana, armilla, crotalia, lunula e bulla, e si conservano nelle capsae."]
V['R6']=["Ripassiamo.","Catone il Censore incarna l'austerità dell'uomo di Stato romano.",
 "La toga virilis è ripiegata in senso orizzontale e forma l'umbo.",
 "La toga sinus è tagliata in forma ellittica e ripiegata a un terzo dell'asse.",
 "Si avvolge due volte intorno al corpo e crea il sinus sotto il braccio destro.",
 "Indossarla è un rituale sociale che esprime il rango del cittadino."]
V['GL1']=["Ripassiamo le parole chiave della lezione. Ascolta ogni parola e la sua definizione.",
 "Indumenta: i capi di vestiario che si infilano dalla testa, come le tuniche.",
 "Amictus: i capi che si avvolgono liberamente intorno al corpo, come i mantelli.",
 "Toga: il mantello avvolgente che è il vero costume nazionale del cittadino libero.",
 "Clavi: le strisce verticali color porpora sulle tuniche.",
 "Vestipicium: lo schiavo specializzato che aiuta a indossare la toga.",
 "Lorica: la corazza protettiva in cuoio o metallo.",
 "Galea: l'elmo metallico del legionario.",
 "Gladio: la spada corta.",
 "Strigile: lo strumento metallico ricurvo per togliere dalla pelle il sudore e gli oli.",
 "Apodyterium: lo spogliatoio delle terme.",
 "Stola: la veste lunga fino ai piedi, trattenuta dal cingulum.",
 "Cingulum: la cintura posta sotto il seno.",
 "Palla: il grande mantello rettangolare della matrona.",
 "Capsae: le scatole dove si conservano cosmetici e accessori della toeletta.",
 "Mundus Muliebris: l'insieme di cosmetici e accessori per la toeletta.",
 "Bulla: il ciondolo sferico con amuleti protettivi.",
 "Sinus: il profondo drappeggio della toga sotto il braccio destro.",
 "Umbo: il risvolto della toga al centro del busto."]
V['RF1']=["Ripasso finale.",
 "Primo argomento: Roma, le sue tre età, i patrizi e i plebei, e le fibre dei vestiti.",
 "Secondo: l'abbigliamento maschile, con tunica, toga e mantelli.",
 "Terzo: l'abbigliamento femminile, con stola, palla e Mundus Muliebris.",
 "Quarto: Augusto e la nobildonna di Pompei, cioè il costume nelle opere d'arte.",
 "Quinto: la lunghezza della tunica, le toghe, la lorica e i gioielli.",
 "Sesto: la toga sinus e il rituale della vestizione."]
V['VER1']=["Verifica finale. Rispondi alle sette domande: per superarla serve almeno l'ottanta per cento."]
V['FIN1']=["Fine della lezione. Grazie per l'attenzione, e buono studio."]
V['CMP']=["Compiti. Rispondi alle seguenti domande.",
 "Come si suddivideva l'abbigliamento romano tra le categorie di indumenta e amictus, e quali erano i principali tessuti utilizzati, con particolare riferimento al valore della seta?",
 "Quali erano le principali tipologie di tunica maschile e come la lunghezza di questo capo distingueva i ruoli sociali: soldati, attori, cittadini e magistrati?",
 "Che cos'è la toga, qual è il suo significato sociale e politico, e quali varianti principali, come la toga virilis, la praetexta o la picta, venivano indossate in base all'età o al rango?",
 "Quali erano le componenti principali dell'equipaggiamento protettivo e militare del legionario romano, inclusi i vari tipi di lorica e il calzare caliga?",
 "Come si componeva l'abbigliamento femminile romano, con particolare riferimento alla stola e alla palla, e quali accessori o strumenti formavano il cosiddetto Mundus Muliebris?",
 "Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."]
json.dump(V,open('testi_voci.json','w'),ensure_ascii=False,indent=1)
n=sum(len(' '.join(v).split()) for v in V.values()); print(len(V),'voci',n,'parole ≈',round(n/2.6/60,1),'min')
