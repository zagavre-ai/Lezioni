import json
V={}
V['BENVENUTO']="Benvenuti alla lezione: La stratificazione sociale e le disuguaglianze."
V['ARGOMENTI']=("Ecco gli argomenti di oggi. Primo: che cos'è la stratificazione sociale. Secondo: le teorie sulla stratificazione. "
 "Terzo: la stratificazione in epoca contemporanea. Quarto: la povertà.")
V['A1_APPROF']=("Le forme storiche della stratificazione. Immagina la società come una scala, con tanti gradini sovrapposti. "
 "Nella schiavitù gli schiavi erano privati della libertà personale e considerati proprietà altrui. Aristotele la riteneva naturale, i romani la vedevano come una punizione per i nemici catturati in guerra. "
 "Nel sistema delle caste indiano si appartiene a una casta per nascita, senza possibilità di uscita. Fuori dalle quattro caste principali ci sono i paria, gli intoccabili. "
 "Nelle società occidentali, invece, tutti sono uguali di fronte alla legge, e le differenze dipendono da status acquisiti, come l'istruzione e il ruolo professionale. "
 "Tre modi diversi di organizzare le disuguaglianze.")
V['A2_APPROF']=("Tre sguardi sulla stessa scala sociale. Per Karl Marx conta la proprietà dei mezzi di produzione: nel capitalismo i borghesi si scontrano con i proletari, lavoratori salariati sfruttati per il profitto, e la falsa coscienza impedisce loro di vedere lo sfruttamento. "
 "Max Weber aggiunge due dimensioni: lo status, cioè il prestigio, da cui nascono i ceti, e il potere, da cui nascono i partiti. "
 "Per i funzionalisti Davis e Moore la stratificazione serve a incentivare le persone più capaci ad affrontare lunghi sacrifici per i ruoli più rilevanti. "
 "Melvin Tumin obietta che le posizioni superiori difendono i propri privilegi, e che l'accesso ai ruoli prestigiosi è spesso favorito dalle risorse della famiglia d'origine.")
V['A3_APPROF']=("Come cambia la scala sociale oggi. Crescono le classi medie, la fascia intermedia tra l'alta borghesia e la classe operaia. "
 "Charles Wright Mills chiama colletti bianchi i lavoratori della burocrazia, che accettano passivamente i modelli culturali della società di massa per sentirsi superiori agli operai. "
 "Paolo Sylos Labini ne sottolinea l'ambiguità politica: sono divisi al loro interno, senza scopi comuni, con un comportamento elettorale instabile. "
 "Intanto salari più alti e mass media diffondono consumi simili a tutte le classi, come l'abbigliamento o lo smartphone. "
 "Ma le disuguaglianze restano, e incidono sulle opportunità di vita, sulla salute e sull'aspettativa di vita. "
 "La mobilità sociale è la possibilità di cambiare posizione: ascendente verso l'alto, discendente verso il basso.")
V['A4_APPROF']=("Che cosa vuol dire essere poveri? La povertà assoluta è la mancanza delle risorse minime per i bisogni fondamentali: cibo, vestiario e abitazione. "
 "La povertà relativa riguarda chi soddisfa i bisogni di base, ma non ha le risorse per raggiungere le condizioni di vita prevalenti nel proprio ambiente sociale. "
 "I nuovi poveri non possono accedere al tenore di vita medio. La povertà fluttuante è un disagio temporaneo, causato da eventi imprevisti come la perdita del lavoro o una malattia. "
 "Per misurare il benessere si usa l'ISU, cioè l'Indice di Sviluppo Umano delle Nazioni Unite, che combina tre fattori: aspettativa di vita, livello di istruzione e reddito.")
V['M1']=("Che cos'è la stratificazione sociale e come si manifesta? La stratificazione sociale è la divisione della società in diversi livelli, con differenti possibilità di accesso alle risorse. "
 "Nella storia si è fondata su tre forme. La schiavitù, cioè la condizione delle persone private della propria libertà. "
 "Le caste, cioè la suddivisione della società indiana legittimata dalla religione. "
 "Le classi e i ceti, cioè categorie basate su differenze economiche, di status e di prestigio.")
V['M2']=("Quali sono le principali teorie sulla stratificazione sociale? Karl Marx sostiene che le divisioni sociali dipendono da differenze di tipo economico, le quali sono generate dalla proprietà dei mezzi di produzione, che determina la classe sociale di appartenenza. "
 "Max Weber afferma che lo status e il potere determinano le differenze sociali accanto alla componente economica. Infatti lo status, cioè il livello di prestigio sociale, genera la suddivisione in ceti. Il potere, cioè il grado di influenza politica, dà origine ai partiti. "
 "Il funzionalismo sostiene che la stratificazione ha lo scopo di collocare adeguatamente le persone nella struttura sociale, anche se i critici sostengono che l'esistenza di posizioni sociali più rilevanti dipende proprio dalla stratificazione.")
V['M3']=("Quali sono le caratteristiche della stratificazione in epoca contemporanea? La stratificazione in epoca contemporanea è caratterizzata da sviluppo delle classi medie, omogeneizzazione degli stili di vita e mobilità sociale. "
 "Le classi medie sono fasce di popolazione in una posizione intermedia tra la borghesia e il proletariato. "
 "La mobilità sociale è la possibilità di passare da una classe sociale all'altra.")
V['M4']=("Che cos'è la povertà? La povertà può essere assoluta, relativa o fluttuante. "
 "Assoluta, quando è caratterizzata dalla difficoltà di ottenere i beni e i servizi necessari per sopravvivere. "
 "Relativa, quando riguarda chi vive in condizioni dignitose, ma sotto il livello medio. "
 "Fluttuante, quando si verificano condizioni di disagio economico temporaneo.")
V['P1']=("La stratificazione sociale è la divisione della società in diversi livelli sovrapposti. "
 "I livelli si distinguono per il possesso di risorse: mezzi economici, cultura, potere e prestigio. "
 "La schiavitù privava le persone della libertà personale. "
 "Il sistema delle caste indiano si fonda sulla nascita, e fuori dalle caste ci sono i paria. "
 "Nelle società occidentali contano l'uguaglianza di fronte alla legge e gli status acquisiti, come l'istruzione e il ruolo professionale.")
V['P2']=("Per Karl Marx le classi dipendono dalla proprietà dei mezzi di produzione: borghesi contro proletari. "
 "La falsa coscienza impedisce ai lavoratori di percepire lo sfruttamento. "
 "Per Max Weber contano anche lo status, da cui nascono i ceti, e il potere, da cui nascono i partiti. "
 "Per Davis e Moore la stratificazione incentiva le persone più capaci. "
 "Melvin Tumin risponde che le posizioni superiori difendono i propri privilegi.")
V['P3']=("Le classi medie sono la fascia intermedia tra l'alta borghesia e la classe operaia. "
 "Wright Mills parla di colletti bianchi, lavoratori della burocrazia. "
 "Sylos Labini ne sottolinea l'ambiguità politica. "
 "Salari più alti e mass media rendono simili i consumi, ma le disuguaglianze restano. "
 "La mobilità sociale può essere ascendente o discendente, assoluta o relativa.")
V['P4']=("La povertà assoluta è la mancanza delle risorse minime per i bisogni fondamentali. "
 "La povertà relativa riguarda chi non raggiunge le condizioni di vita prevalenti nel proprio ambiente sociale. "
 "I nuovi poveri non possono accedere al tenore di vita medio. "
 "La povertà fluttuante è un disagio temporaneo, causato da eventi imprevisti. "
 "L'ISU, cioè l'Indice di Sviluppo Umano, combina aspettativa di vita, istruzione e reddito.")
V['GLOSSARIO']=("Glossario. "
 "Stratificazione sociale: la divisione della società in diversi livelli o strati sovrapposti. "
 "Schiavitù: la condizione di chi è privato della libertà personale e considerato proprietà altrui. "
 "Caste: una divisione rigida su base religiosa, in cui si appartiene per nascita e non si può cambiare. "
 "Falsa coscienza: per Karl Marx, l'idea imposta dalle classi dominanti che impedisce ai lavoratori di percepire lo sfruttamento. "
 "Ceto: l'insieme di persone con stile di vita e istruzione simili. "
 "Partito: un gruppo unito da interessi e obiettivi comuni, che nasce dalla lotta per il potere. "
 "Classi medie: la fascia intermedia tra l'alta borghesia e la classe operaia. "
 "Colletti bianchi: i lavoratori della burocrazia. "
 "Mobilità sociale: la possibilità di mutare la propria posizione sociale. "
 "Povertà assoluta: la mancanza delle risorse minime per i bisogni fondamentali. "
 "Povertà relativa: la condizione di chi non raggiunge le condizioni di vita prevalenti nel proprio ambiente sociale. "
 "Povertà fluttuante: un disagio economico temporaneo, causato da eventi imprevisti. "
 "ISU, cioè Indice di Sviluppo Umano: misura il benessere con aspettativa di vita, livello di istruzione e reddito.")
V['RIPASSO_FINALE']=("Ripasso finale. Primo argomento: che cos'è la stratificazione sociale. È la divisione della società in livelli, e nella storia si è fondata su schiavitù, caste, classi e ceti. "
 "Secondo argomento: le teorie. Karl Marx guarda alla proprietà dei mezzi di produzione, Max Weber aggiunge status e potere, i funzionalisti la ritengono utile, e Melvin Tumin li contesta. "
 "Terzo argomento: l'epoca contemporanea. Crescono le classi medie, gli stili di vita si omogeneizzano e la mobilità sociale può essere ascendente o discendente, assoluta o relativa. "
 "Quarto argomento: la povertà. Può essere assoluta, relativa o fluttuante, e il benessere si misura anche con l'ISU, cioè l'Indice di Sviluppo Umano.")
V['MAPPA_FINALE']=("Mappa finale della lezione. La stratificazione sociale è la divisione della società in diversi livelli. "
 "Nella storia si è fondata su schiavitù, caste, classi e ceti. "
 "Le principali teorie sono quelle di Karl Marx, di Max Weber e del funzionalismo. "
 "In epoca contemporanea è caratterizzata da sviluppo delle classi medie, omogeneizzazione degli stili di vita e mobilità sociale. "
 "Infine la povertà può essere assoluta, relativa o fluttuante.")
C=["Compiti. Compito uno. Che cosa si intende per stratificazione sociale e in che modo la schiavitù, il sistema delle caste indiano e la stratificazione basata sugli status acquisiti nelle società occidentali rappresentano diverse forme storiche e culturali di organizzazione delle disuguaglianze?",
"Compito due. Quali sono le principali differenze tra l'analisi economica della stratificazione di Karl Marx, con particolare riferimento a classi, conflitto e falsa coscienza, la visione multidimensionale di Max Weber, classi, ceti e partiti, e la teoria funzionalista di Davis e Moore con le relative obiezioni mosse da Tumin?",
"Compito tre. Come sono composte le classi medie nelle società occidentali e quali caratteristiche culturali e comportamentali evidenziano le analisi di Wright Mills sui colletti bianchi e di Sylos Labini sulla loro ambiguità politica?",
"Compito quattro. Che cosa si intende per mobilità sociale, distinguendo tra ascendente, discendente, assoluta e relativa, e come vengono definite le diverse dimensioni della povertà, assoluta, relativa, nuovi poveri e povertà fluttuante, insieme ai fattori misurati dall'Indice di Sviluppo Umano?",
"Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."]
V['COMPITI']=" ".join(C)
json.dump([{"nome":k,"testo":v} for k,v in V.items()],open('/home/user/lav/voci/testi_voci.json','w'),ensure_ascii=False,indent=1)
print(len(V),sum(len(v.split()) for v in V.values()),'parole')
for k,v in V.items(): print(k,len(v.split()))
