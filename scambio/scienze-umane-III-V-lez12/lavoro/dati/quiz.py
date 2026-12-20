import json,random
Q={
1:[("Che cosa sono le norme sociali?","Regole, scritte e non scritte, che stabiliscono come devono comportarsi individui e gruppi","Soltanto le leggi emanate dallo Stato","Usanze valide solo in alcune famiglie","Regole valide solo nelle scuole"),
("Quale sociologo ha classificato le norme in stateways, mores e folkways?","William Sumner","Max Weber","Robert Merton","Erving Goffman"),
("Che cosa sono i mores?","Norme legate alla tradizione, tramandate oralmente, con un forte valore morale","Norme giuridiche scritte emanate dallo Stato","Usanze quotidiane prive di valore etico","Regolamenti interni di un'istituzione"),
("Che cosa sono i folkways?","Usanze e consuetudini quotidiane, orali e prive di un vero valore etico","Leggi pubblicate nella Gazzetta Ufficiale","Norme con un forte valore morale","Sanzioni stabilite da un tribunale"),
("Come vengono rese note alla cittadinanza le norme esplicite in Italia?","Con la pubblicazione nella Gazzetta Ufficiale","Con la trasmissione orale","Con la consuetudine","Con un avviso inviato a ogni famiglia")],
2:[("Che cos'è un'istituzione in sociologia?","Un insieme di norme tra loro coordinate che regolamentano un ambito di vita e di azione","Un edificio pubblico","Un gruppo di persone con lo stesso lavoro","Una singola legge dello Stato"),
("Che cos'è lo status?","La posizione ricoperta da un individuo all'interno di un'istituzione","L'insieme dei comportamenti attesi dalla società","Il conflitto tra due ruoli","La finalità dichiarata di un'istituzione"),
("Quale tra questi è uno status acquisito?","Diventare insegnante","L'età","Il genere","Essere figlio di un certo genitore"),
("Che cos'è il conflitto inter-ruolo?","Un conflitto tra due o più ruoli diversi svolti dalla stessa persona","Una difficoltà interna a un singolo ruolo","Un conflitto tra due istituzioni","Un contrasto tra due status ascritti"),
("Secondo Merton, che cosa sono le funzioni latenti?","Gli scopi non dichiarati di un'istituzione","Le finalità esplicite e dichiarate","Le funzioni che l'istituzione ha perso","Le funzioni stabilite dalla legge")],
3:[("Che cosa sono le organizzazioni?","Strutture ampie e complesse che coordinano risorse umane e materiali per perseguire fini collettivi","Gruppi spontanei senza regole","Insiemi di usanze quotidiane","Norme scritte di uno Stato"),
("Chi ha teorizzato il modello della burocrazia?","Max Weber","William Sumner","Howard Becker","Edwin Sutherland"),
("Da che cosa dipendono i compensi del personale in una burocrazia?","Dall'incarico ricoperto e non dai risultati","Dai risultati ottenuti","Dall'anzianità familiare","Dalla scelta dell'utente"),
("Che cos'è la trasposizione delle mète?","Il rispetto delle regole diventa il fine principale dell'agire del burocrate","Il passaggio del burocrate a un altro ufficio","La sostituzione dei dirigenti","Il cambiamento degli obiettivi voluto dai cittadini"),
("Che effetto ha la burocrazia sull'utente, secondo Merton?","Il cittadino è ridotto a un numero anonimo e prova frustrazione e sfiducia","Il cittadino si sente sempre al centro","Il cittadino ottiene risposte personalizzate","Il cittadino diventa un burocrate")],
4:[("Che cos'è la devianza?","Un comportamento che si allontana dalle norme e dalle leggi di una società","Un comportamento sempre punito dalla legge","Una malattia mentale","Un comportamento tipico solo delle classi povere"),
("Perché la devianza è un concetto relativo?","Perché nessun comportamento è deviante in sé, ma solo in un dato contesto","Perché riguarda poche persone","Perché cambia ogni giorno","Perché dipende solo dalla legge"),
("Quale esempio di relatività della devianza è citato?","Il proibizionismo degli anni venti negli Stati Uniti","L'abolizione della scuola","Il divieto di guidare","La nascita del carcere"),
("Che cosa sono i reati dei colletti bianchi?","Reati commessi dalle classi elevate, come evasione fiscale e corruzione","Reati commessi solo dai giovani","Reati informatici","Reati contro il patrimonio dei più poveri"),
("Che cos'è il femminicidio?","L'uccisione di una donna in quanto donna, nelle dinamiche di dominio maschile","Qualunque omicidio","Un reato informatico","Un reato dei colletti bianchi")],
5:[("Secondo Merton, che cosa genera la devianza?","Lo scarto tra i fini sociali proposti e i mezzi legali disponibili","L'etichetta imposta dalla società","Una subcultura","La mancanza di norme"),
("Quale tra queste NON è una risposta alla devianza secondo Merton?","Stigmatizzazione","Conformismo","Ritualismo","Ribellione"),
("Che cos'è il ritualismo?","Conformarsi alle condotte normali pur non credendo più ai valori di fondo","Rifiutare fini e mezzi","Accettare i fini sociali anche se difficili","Proporre nuovi valori"),
("Secondo la teoria dell'etichettamento, la devianza è...","Il risultato di un processo di interazione e definizione sociale","Una qualità intrinseca dell'azione","Una subcultura","Una disfunzione burocratica"),
("Che cos'è la devianza secondaria?","Quella che si attiva dopo che la società ha etichettato l'individuo come deviante","L'iniziale violazione di una norma","Un reato dei colletti bianchi","Una bravata adolescenziale")],
6:[("Che cos'è il controllo sociale?","Il complesso di meccanismi che una società attiva per indurre le persone a rispettare le regole","L'insieme delle leggi penali","Un tipo di istituzione totale","Il lavoro dei tribunali")
,("Che cos'è il controllo informale?","Una sanzione spontanea, non stabilita in precedenza, legata all'emarginazione o al pettegolezzo","Una sanzione stabilita da un tribunale","Una sanzione scritta in un codice","Una sanzione decisa dall'autorità scolastica"),
("Che cosa sono gli strumenti interiori del controllo sociale?","Meccanismi che promuovono l'interiorizzazione delle norme","Le multe e le sanzioni","Il carcere","Le leggi scritte"),
("Quali strutture Goffman chiama istituzioni totali?","Ospizi, caserme, carceri","Scuole e università","Famiglie e gruppi di amici","Aziende private"),
("Che cosa era la punizione principale fino alla metà del Settecento?","Il supplizio, cioè la sofferenza fisica pubblica","Il carcere","La rieducazione","La multa")]}
out={}
random.seed(12)
for a,qs in Q.items():
    L=[]
    for d,*r in qs:
        c=r[0]; o=r[:]; random.shuffle(o)
        L.append({"domanda":d,"risposte":o,"corretta":o.index(c)})
    out[str(a)]=L
json.dump(out,open('/home/user/w/dati/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in out.items()})
