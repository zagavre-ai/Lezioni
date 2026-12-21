import json
def it(p,a,w,ref): return dict(p=p,a=a,w=w,ref=ref)
Q={
"Q1":{"title":"Quiz 1 · Banfield e il familismo amorale","items":[
 it("Dove si svolge la ricerca etnografica di Banfield?","A Chiaromonte, in Basilicata, chiamata Montegrano nel libro",["A Napoli, nel quartiere del porto","A Torino, tra gli operai di una fabbrica","In un villaggio del Nord Europa"],"Una ricerca condotta tra il 1954 e il 1955 sulla popolazione di Chiaromonte in Basilicata, ribattezzata con uno pseudonimo."),
 it("Che cosa indica il «familismo amorale»?","La chiusura del gruppo familiare in sé stesso, a discapito dell'impegno civico",["La solidarietà tra tutte le famiglie del paese","La fiducia nelle istituzioni dello Stato","L'altruismo tipico della famiglia estesa"],"Definisce la chiusura del gruppo familiare in sé stesso, che va a discapito dell'impegno civico e della solidarietà sociale."),
 it("Qual è la regola di condotta degli abitanti di Montegrano?","Massimizzare i vantaggi immediati della propria famiglia nucleare, presumendo che anche gli altri facciano lo stesso",["Aiutare per primi i vicini più poveri","Rispettare le decisioni del consiglio del paese","Investire i risparmi in opere per la comunità"],"Massimizzare i vantaggi materiali immediati della propria famiglia nucleare, presumendo che anche gli altri facciano lo stesso."),
 it("Con quale famiglia si associa il familismo secondo Banfield?","Con la famiglia nucleare, piccola e diffidente",["Con la famiglia patriarcale estesa del Sud","Con la famiglia estesa, che favorisce la collaborazione","Con le famiglie dei grandi proprietari terrieri"],"Il familismo si associa a una famiglia nucleare piccola e diffidente; la famiglia estesa favorirebbe l'altruismo e la collaborazione."),
 it("Quale fraintendimento ha accompagnato il successo del saggio?","Si è pensato che il familismo derivasse dalla famiglia patriarcale del Sud, l'esatto opposto della tesi dell'autore",["Si è creduto che la ricerca fosse stata svolta in Sicilia","Si è pensato che il saggio parlasse di musicisti","Si è creduto che gli aiuti dello Stato fossero sempre utili"],"Il successo pubblico è legato all'idea errata che il familismo derivi dalla famiglia patriarcale del Sud."),
]},
"Q2":{"title":"Quiz 2 · Becker e i musicisti da ballo","items":[
 it("Quale metodo applica Becker?","L'osservazione partecipante, in incognito nelle orchestre",["Il questionario anonimo a domande chiuse","L'esperimento con gruppo di controllo","L'intervista strutturata ai politici"],"Becker applicò il metodo dell'osservazione partecipante, inserendosi in incognito nelle orchestre."),
 it("In quale periodo si svolge l'osservazione di Becker?","Tra il 1948 e il 1949",["Tra il 1954 e il 1955","Negli anni Sessanta","Nel 1958"],"Un'osservazione partecipante condotta tra il 1948 e il 1949 in diversi locali."),
 it("Come definiscono il pubblico i musicisti da ballo?","«Squares», cioè antiquati",["«Outsiders», cioè stranieri","«Professionals», cioè esperti","«Fans», cioè ammiratori"],"Gli spettatori sono definiti «squares» (antiquati), ritenuti privi di sensibilità musicale."),
 it("Qual è la situazione conflittuale dei musicisti?","Si sentono superiori al pubblico, ma ne dipendono economicamente",["Dipendono dalle case discografiche ma non dal pubblico","Sono apprezzati dal pubblico ma non vogliono suonare","Guadagnano molto e non devono seguire gusti commerciali"],"Il musicista si sente superiore al pubblico ma è costretto a dipenderne economicamente, dovendo assecondare gusti commerciali."),
 it("Che cosa alimenta il circolo vizioso della devianza?","Le difficoltà di rapporto aumentano la condizione di «deviante», etichetta amplificata dalla società",["L'accettazione sociale dei musicisti","Il rispetto delle istituzioni come il matrimonio","La fine della dipendenza economica dal pubblico"],"Le difficoltà di rapporto aumentano la condizione di deviante, etichetta che viene ulteriormente amplificata dalla società."),
]},
"Q3":{"title":"Quiz 3 · Rosenthal e Jacobson","items":[
 it("Dove si svolge l'esperimento di Rosenthal e Jacobson?","Alla Oak School, scuola primaria di San Francisco, negli anni Sessanta",["A Montegrano, in Basilicata","In un'orchestra da ballo di Chicago","In un'università degli anni Cinquanta"],"La scuola primaria Oak School di San Francisco negli anni Sessanta."),
 it("Che cos'è la «profezia che si autoadempie»?","La previsione di un evento fa verificare l'evento stesso per il solo fatto di essere stata creduta vera",["Una previsione sempre sbagliata","Un test che misura l'intelligenza","Una regola di condotta delle famiglie"],"La previsione di un evento fa verificare l'evento stesso per il solo fatto di essere stata creduta vera."),
 it("Perché si creano negli insegnanti solo aspettative positive?","Per superare gli ostacoli etici ed evitare aspettative negative che danneggino i bambini",["Perché i bambini erano tutti molto bravi","Perché i docenti lo avevano chiesto","Perché il test misurava il talento musicale"],"Per non condizionare i risultati in negativo, si decide di creare negli insegnanti solo aspettative positive."),
 it("Come vengono scelti i nomi degli alunni «promettenti»?","A sorte, dopo un finto test d'intelligenza",["In base ai migliori voti dell'anno","Su indicazione dei genitori","In base ai risultati reali del test"],"Il test è ordinario, spacciato per predittivo; i nomi sono selezionati puramente a sorte."),
 it("Che cosa afferma l'«effetto Pigmalione»?","Gli insegnanti plasmano il percorso e la fiducia degli allievi in funzione delle proprie aspettative",["Gli alunni imparano meglio con le interrogazioni","I test d'intelligenza sono sempre affidabili","Le famiglie influenzano i voti dei figli"],"La tendenza degli insegnanti a plasmare il percorso e la fiducia degli allievi in funzione delle proprie aspettative."),
]},
"Q4":{"title":"Quiz 4 · Interdisciplinarità e proposte di ricerca","items":[
 it("Qual è la differenza tra multidisciplinarità e interdisciplinarità?","La prima affianca più materie che non interagiscono; la seconda richiede un vero dialogo cooperativo",["La prima richiede dialogo, la seconda no","Sono due nomi per la stessa cosa","La prima riguarda solo le scienze naturali"],"La multidisciplinarità vede più materie con un interesse comune che non interagiscono; l'interdisciplinarità richiede un vero dialogo cooperativo."),
 it("Quali sono i quattro ambiti di applicazione secondo Yves Lenoir?","La ricerca, la pratica, l'organizzazione e l'insegnamento",["La ricerca, la politica, l'economia e la religione","La pratica, la teoria, il diritto e l'arte","L'insegnamento, la cura, il mercato e i media"],"I quattro ambiti di applicazione secondo Yves Lenoir: la ricerca, la pratica, l'organizzazione e l'insegnamento."),
 it("Quali discipline servono per spiegare l'eruzione del Vesuvio?","Scienza, archeologia e letteratura",["Solo la geologia","Solo la letteratura","Solo l'archeologia"],"L'eruzione del Vesuvio richiede l'apporto di scienza, archeologia e letteratura."),
 it("Nella «questione del genere», quale scienza studia i ruoli, l'identità di genere e l'orientamento sessuale?","La Psicologia",["La Biologia","La Sociologia","L'Antropologia"],"La Psicologia studia l'assegnazione dei ruoli, l'identità di genere e l'orientamento sessuale."),
 it("Come si raccolgono i dati nella ricerca in un centro commerciale (opzione 2)?","Con l'osservazione partecipante, mescolandosi alla folla e dialogando in incognito",["Con un questionario anonimo a domande chiuse","Con un esperimento con gruppo di controllo","Con interviste strutturate ai direttori"],"Condurre un'osservazione partecipante in un luogo comune mescolandosi alla folla e dialogando in incognito."),
]},
}
if __name__=='__main__':
    json.dump(Q,open('quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
    import openpyxl
    ws=openpyxl.load_workbook('/home/user/work/mat/f/DOMANDE LEZIONE 23.xlsx').active
    items=[]
    for r in ws.iter_rows(min_row=2,values_only=True):
        if r[0]: items.append(dict(p=r[0],a=r[1],w=[x for x in r[2:] if x]))
    json.dump(dict(titolo="Verifica finale · "+"Ricerche classiche e proposte operative",soglia=0.8,items=items),open('verifica_finale.json','w'),ensure_ascii=False,indent=1)
    c=dict(titolo="Compiti",esercizi=[])
    print(len(items))
