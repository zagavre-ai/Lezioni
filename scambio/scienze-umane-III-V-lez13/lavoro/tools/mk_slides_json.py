import json
K=lambda n,t:"%02d · %s"%(n,t)
A1="Che cos'è la stratificazione sociale";A2="Le teorie sulla stratificazione";A3="La stratificazione in epoca contemporanea";A4="La povertà"
S={}
def add(i,k,t,cards,kw): S[i]=dict(kick=k,titolo=t,cards=cards,kw=kw)
add('S1',K(1,A1),"Introduzione alla stratificazione sociale",[
 "Definizione: è la divisione della società in diversi livelli o “strati” sovrapposti.",
 "L'esperienza delle differenze: fin dall'inizio, l'esperienza sociale mostra che le persone sono collocate su una scala sociale in base al gruppo di appartenenza.",
 "Le risorse sociali: i livelli si distinguono per il possesso di risorse come mezzi economici, cultura, potere e prestigio, che determinano l'accesso alle opportunità."],
 ["stratificazione sociale","livelli o strati","scala sociale","risorse"])
add('S2a',K(1,A1),"La forma storica della schiavitù (1/2)",[
 "Natura del fenomeno: gli schiavi erano individui privati della libertà personale e considerati proprietà altrui per svolgere i lavori più faticosi.",
 "Giustificazioni nel passato: Aristotele la riteneva “naturale” per un'anima incompleta; i romani la consideravano una punizione per i nemici catturati in guerra."],
 ["schiavitù","libertà personale","Aristotele"])
add('S2b',K(1,A1),"La forma storica della schiavitù (2/2)",[
 "Evoluzione storica: l'età moderna ha visto il dramma della “tratta dei neri” verso le Americhe; l'abolizione ufficiale è iniziata nell'Ottocento.",
 "Schiavitù moderna: persiste ancora oggi sotto forma di sfruttamento e lavoro forzato, specialmente ai danni di donne e minori."],
 ["tratta dei neri","abolizione","schiavitù moderna"])
add('S3a',K(1,A1),"Il sistema delle caste (1/2)",[
 "Il sistema delle caste indiano: è una divisione rigida su base religiosa, istituzionalizzata nei millenni, dove l'appartenenza si determina per nascita e non può essere cambiata.",
 "I paria: sono i cosiddetti “intoccabili”, considerati reietti al di fuori delle quattro caste principali."],
 ["caste","nascita","paria","intoccabili"])
add('S3b',K(1,A1),"Le società occidentali (2/2)",[
 "Caratteristiche delle società occidentali: si fondano sul principio dell'uguaglianza giuridica e morale di fronte alla legge.",
 "Status acquisiti: la stratificazione non è legata a basi filosofiche o religiose, ma a fattori come l'istruzione e il ruolo professionale."],
 ["uguaglianza giuridica","status acquisiti","istruzione","ruolo professionale"])
add('MxA',K(2,A2),"Le teorie classiche: Karl Marx (1/2)",[
 "La prospettiva economica: la stratificazione è determinata dal rapporto degli individui con la proprietà dei mezzi di produzione.",
 "Le classi nel capitalismo: la società è divisa tra borghesi (capitalisti e proprietari dei mezzi) e proletari (lavoratori salariati sfruttati per il profitto)."],
 ["mezzi di produzione","borghesi","proletari"])
add('MxB',K(2,A2),"Le teorie classiche: Karl Marx (2/2)",[
 "Conflitto insolubile: tra le classi esiste un conflitto perenne causato dalla lotta per l'appropriazione delle risorse vitali.",
 "Falsa coscienza: le classi dominanti impongono le proprie idee tramite l'istruzione e i media, impedendo ai lavoratori di percepire lo sfruttamento subìto."],
 ["conflitto","falsa coscienza","media"])
add('WbA',K(2,A2),"Le teorie classiche: Max Weber (1/2)",[
 "Multidimensionalità: la nozione di classe basata solo sull'economia è parziale; occorre considerare anche lo status e il potere.",
 "Lo status e i ceti: lo status definisce il livello di prestigio sociale, indipendente dalla ricchezza; l'insieme di persone con stile di vita e istruzione simili forma un “ceto”."],
 ["classe","status","ceto","prestigio"])
add('WbB',K(2,A2),"Le teorie classiche: Max Weber (2/2)",[
 "Il potere e i partiti: le posizioni politiche sono diseguali; la lotta per il potere dà origine ai partiti, uniti da interessi e obiettivi comuni.",
 "La conflittualità: esiste una tensione ineliminabile tra i diversi soggetti, dove chi gode di certe risorse tende a escludere gli altri."],
 ["potere","partiti","conflittualità"])
add('Fn',K(2,A2),"La prospettiva funzionalista e le obiezioni",[
 "La visione funzionalista (Davis e Moore): la stratificazione è necessaria per incentivare le persone più capaci ad affrontare lunghi sacrifici per ricoprire i ruoli sociali più rilevanti.",
 "Obiezione di Tumin sull'autoriproduzione: le posizioni superiori tendono a difendere i propri privilegi indipendentemente dall'utilità sociale, auto-riproducendo le disuguaglianze.",
 "Obiezione sulla selezione: la scelta dei ruoli prestigiosi non è sempre adeguata; l'accesso è spesso favorito dai vantaggi e dalle risorse della famiglia d'origine."],
 ["funzionalismo","Davis e Moore","Tumin","privilegi"])
add('CmA',K(3,A3),"L'espansione e la natura delle classi medie (1/2)",[
 "Definizione ed espansione: nei paesi occidentali si è registrato un forte aumento numerico delle “classi medie”, una fascia intermedia tra alta borghesia e classe operaia.",
 "Composizione variegata: comprende la piccola borghesia autonoma (commercianti, artigiani) e quella impiegatizia (tecnici, insegnanti, impiegati pubblici e privati)."],
 ["classi medie","piccola borghesia","impiegati"])
add('CmB',K(3,A3),"L'espansione e la natura delle classi medie (2/2)",[
 "I “colletti bianchi” (Wright Mills): lavoratori della burocrazia che tendono ad accettare passivamente i modelli culturali imposti dalla società di massa per sentirsi superiori alla classe operaia.",
 "Ambiguità politica (Sylos Labini): la frammentazione interna provoca una mancanza di scopi comuni e un comportamento elettorale instabile, privo di un reale progetto politico."],
 ["colletti bianchi","Wright Mills","Sylos Labini"])
add('UnA',K(3,A3),"L'uniformazione degli stili di vita e la mobilità sociale (1/2)",[
 "Omogeneizzazione: nel XX secolo l'aumento dei salari e i mass media hanno diffuso consumi e comportamenti trasversali a tutte le classi (es. abbigliamento, smartphone).",
 "La mobilità sociale: consiste nella possibilità per gli individui di mutare la propria posizione sociale."],
 ["omogeneizzazione","mass media","mobilità sociale"])
add('UnB',K(3,A3),"L'uniformazione degli stili di vita e la mobilità sociale (2/2)",[
 "Tipologie di mobilità: può essere discendente (verso il basso) o ascendente (verso l'alto); si distingue inoltre in assoluta (numero totale di spostamenti) e relativa (grado di uguaglianza nelle opportunità di spostamento).",
 "Persistenza delle differenze: le disuguaglianze incidono ancora pesantemente sulle opportunità di vita e persino sulla salute e sull'aspettativa di vita delle persone."],
 ["ascendente","discendente","assoluta","relativa"])
add('PvA',K(4,A4),"Le dimensioni della povertà (1/2)",[
 "Povertà assoluta: mancanza delle risorse minime necessarie per soddisfare i bisogni fondamentali come cibo, vestiario e abitazione.",
 "Povertà relativa: condizione di chi, pur soddisfacendo i bisogni di base, non ha le risorse per raggiungere le condizioni di vita prevalenti nel proprio ambiente sociale."],
 ["povertà assoluta","povertà relativa","bisogni fondamentali"])
add('PvB',K(4,A4),"Le dimensioni della povertà (2/2)",[
 "Nuovi poveri e povertà fluttuante: i primi sono individui che non possono accedere al tenore di vita medio; la seconda è un disagio temporaneo causato da eventi imprevisti come la perdita del lavoro o malattie.",
 "L'Indice di Sviluppo Umano (ISU): parametro delle Nazioni Unite che misura il benessere combinando tre fattori: aspettativa di vita, livello di istruzione e reddito."],
 ["nuovi poveri","povertà fluttuante","ISU, cioè Indice di Sviluppo Umano"])
for n,(k,v) in enumerate(S.items()): v['pag']=n+3
json.dump({'slides':S},open('slides.json','w'),ensure_ascii=False,indent=1)
