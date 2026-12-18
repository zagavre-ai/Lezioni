# -*- coding: utf-8 -*-
# Dati della lezione (testi voci, schede, quiz) - tutto dal materiale del prof (video, slide, mappe, domande, compiti)
TAG = 'psicologia-I-II-lez05'
TITOLO = "Il pensiero e l'intelligenza"
MATERIA = 'Psicologia'
DOCENTE = 'Giorgio Mazzotti'
FASCIA = 'PROF. DI PSICOLOGIA'

ARGOMENTI = [
 dict(n=1, titolo="Il pensiero: concetti e ragionamenti", breve="Il pensiero"),
 dict(n=2, titolo="Problem solving, creatività e pensiero critico", breve="Problem solving e creatività"),
 dict(n=3, titolo="I test di intelligenza e il quoziente intellettivo", breve="I test di intelligenza"),
 dict(n=4, titolo="Le intelligenze: differenze, teorie e life skills", breve="Le teorie dell'intelligenza"),
]

V = {}  # nome voce -> lista di frasi (la voce è la loro concatenazione)
V['BENVENUTO'] = ["Benvenuti alla lezione: Il pensiero e l'intelligenza.",
  "Oggi scopriamo come funziona la nostra mente e quanti modi diversi di essere intelligenti esistono."]
V['ARGOMENTI'] = ["Oggi vedremo quattro argomenti.",
  "Primo: il pensiero, con i concetti e i ragionamenti.",
  "Secondo: il problem solving, la creatività e il pensiero critico.",
  "Terzo: i test di intelligenza e il quoziente intellettivo.",
  "Quarto: le teorie sull'intelligenza, da Thurstone a Goleman, e le life skills."]

V['A1'] = ["Il pensiero è l'attività cognitiva di livello più elevato.",
 "E non si ferma mai: anche nei momenti di ozio mentale le connessioni cerebrali restano attive, come un motore acceso al minimo.",
 "I concetti sono rappresentazioni mentali che si riferiscono a una classe di oggetti, come cane o albero.",
 "L'estensione dice quanti elementi rientrano nel concetto. L'intensione dice quanto è preciso, cioè quali caratteristiche specifiche hanno i suoi elementi.",
 "Collegando i concetti con passaggi logici nascono i ragionamenti.",
 "Il ragionamento induttivo va dal particolare al generale: vedo delle pozzanghere e un cielo nuvoloso, e concludo che ha piovuto.",
 "Il ragionamento deduttivo va dal generale al particolare: se le premesse sono vere e i passaggi logici sono corretti, la conclusione è necessariamente vera."]
V['A2'] = ["Il problem solving è la capacità di trovare la strada corretta per superare un ostacolo o risolvere un quesito.",
 "Gli psicologi della Gestalt hanno dimostrato che i problemi non si risolvono solo per tentativi ed errori.",
 "A volte avviene una ristrutturazione del campo percettivo, chiamata insight, cioè intuizione improvvisa.",
 "Il pensiero produttivo cerca una soluzione nuova e creativa. Il pensiero riproduttivo applica schemi già appresi: come quando libero un insetto con un bicchiere e un foglio, perché l'ho già fatto tante volte.",
 "Il pensiero divergente, di Guilford, va oltre le soluzioni tradizionali: esercita fluidità, flessibilità e originalità di idee.",
 "Il pensiero convergente, invece, è logico, lineare e rigido, e cerca l'unica risposta corretta.",
 "Infine il pensiero critico: analizza le informazioni in modo riflessivo e oggettivo, verifica le fonti e ascolta gli altri con empatia e rispetto."]
V['A3'] = ["Nel millenovecentoquattro, in Francia, Alfred Binet crea i primi test per individuare gli alunni con ritardo mentale e aiutarli.",
 "Binet confronta l'età cronologica, cioè quella anagrafica, con l'età mentale, cioè il livello di abilità realmente dimostrate.",
 "Lewis Terman adatta i test agli adulti e formalizza il quoziente intellettivo: età mentale diviso età cronologica, per cento.",
 "Quando le due età coincidono, il valore è cento, che è il riferimento medio.",
 "Nel millenovecentotrentanove David Wechsler propone una nuova scala, che misura quattro abilità: comprensione verbale, ragionamento visuo-percettivo, memoria di lavoro e velocità di elaborazione.",
 "I test sono stati criticati perché usati in modo discriminatorio. Oggi, in Italia, servono per diagnosticare i disturbi specifici dell'apprendimento, cioè i DSA, e per costruire piani educativi personalizzati."]
V['A4'] = ["Per superare l'idea di un'unica intelligenza, Thurstone propone una teoria multifattoriale: sette abilità mentali primarie e indipendenti.",
 "Gardner descrive le intelligenze multiple: linguistica, logico-matematica, spaziale, corporeo-cinestetica, musicale, interpersonale, intrapersonale, naturalistica e spirituale.",
 "Sternberg individua tre forme di intelligenza: critico-analitica, creativo-sintetica e pratico-contestuale.",
 "Goleman parla di intelligenza emotiva, cioè la capacità di monitorare, comprendere e gestire le proprie emozioni, e di intelligenza sociale, fatta di empatia e di abilità nelle relazioni.",
 "Queste competenze rientrano nelle life skills, definite dall'Organizzazione Mondiale della Sanità nel millenovecentonovantadue: dieci competenze, divise in tre aree, emotiva, relazionale e cognitiva.",
 "Si coltivano meglio con la didattica attiva, i lavori di gruppo e i giochi di ruolo."]

# Ripassi (pillole): le righe sullo schermo = le frasi della voce
V['R1'] = ["Il pensiero è l'attività cognitiva di livello più elevato.",
 "Il cervello non si ferma mai, nemmeno nell'ozio mentale.",
 "I concetti sono rappresentazioni mentali, con estensione e intensione.",
 "I concetti sono ordinati dal più generico al più specifico.",
 "I ragionamenti sono induttivi, dal particolare al generale, oppure deduttivi, dal generale al particolare."]
V['R2'] = ["Il problem solving è trovare la strada per superare un ostacolo.",
 "Il pensiero produttivo cerca soluzioni nuove con l'insight; il riproduttivo applica schemi già appresi.",
 "Il pensiero divergente di Guilford è fluido, flessibile e originale.",
 "Il pensiero convergente è logico, lineare e rigido.",
 "Il pensiero critico si fonda su prove affidabili, ascolta gli altri ed è empatico."]
V['R3'] = ["Nel millenovecentoquattro Binet crea i primi test di intelligenza.",
 "Binet confronta l'età cronologica con l'età mentale.",
 "Terman calcola il quoziente intellettivo: età mentale diviso età cronologica, per cento.",
 "Il valore medio del quoziente intellettivo è cento.",
 "La scala Wechsler, del millenovecentotrentanove, misura quattro abilità.",
 "Oggi in Italia i test aiutano a diagnosticare i DSA, cioè i disturbi specifici dell'apprendimento."]
V['R4'] = ["Thurstone: sette abilità mentali primarie e indipendenti.",
 "Gardner: nove intelligenze multiple.",
 "Sternberg: tre intelligenze, critico-analitica, creativo-sintetica e pratico-contestuale.",
 "Goleman: intelligenza emotiva e intelligenza sociale.",
 "Le life skills sono dieci competenze, in tre aree: emotiva, relazionale e cognitiva."]

# Mappe: ogni frase della voce accende uno o più riquadri (ids definiti in mappe.py)
V['M1'] = ["Che cos'è il pensiero e quali sono i suoi elementi di base?",
 "Il pensiero",
 "è l'attività cognitiva più importante,",
 "e si basa sui concetti e sui ragionamenti.",
 "I concetti sono rappresentazioni mentali riferite a una classe di oggetti,",
 "dotate di estensione, cioè ampiezza, e di intensione, cioè precisione.",
 "I ragionamenti sono operazioni mentali che partono da determinate premesse per arrivare a una conclusione,",
 "e possono essere induttivi, dal particolare al generale, oppure deduttivi, dal generale al particolare."]
V['M2'] = ["In che modo risolviamo i problemi?",
 "Il problem solving,",
 "cioè la ricerca della strategia migliore per risolvere un problema.",
 "Secondo Wertheimer comporta pensiero produttivo e pensiero riproduttivo.",
 "Secondo Guilford comporta pensiero divergente e pensiero convergente.",
 "Può essere favorito dal pensiero critico."]
V['M3'] = ["Come si misura l'intelligenza?",
 "Binet propone il confronto tra l'età cronologica e l'età mentale del bambino: è il primo test d'intelligenza.",
 "Terman propone la valutazione del quoziente intellettivo degli adulti: è la scala Stanford-Binet.",
 "Wechsler propone la somministrazione agli adulti di prove su quattro abilità: è la scala Wechsler-Bellevue."]
V['M4'] = ["Quali sono le teorie sull'intelligenza?",
 "Thurstone teorizza l'intelligenza multifattoriale: l'intelligenza è determinata da sette fattori corrispondenti a sette abilità.",
 "Gardner teorizza le intelligenze multiple: ogni essere umano ha nove tipologie di intelligenza.",
 "Sternberg teorizza l'intelligenza tripolare: esistono tre tipi di intelligenza.",
 "Goleman teorizza l'intelligenza emotiva, che si basa sull'equilibrio tra razionalità e sensibilità,",
 "e l'intelligenza sociale, che è la capacità di costruire buone relazioni."]
V['M5'] = ["Quali sono le caratteristiche del pensiero umano?",
 "Il pensiero",
 "è costituito da concetti, che sono rappresentazioni mentali basate su categorie,",
 "e da ragionamenti, che possono essere induttivi o deduttivi.",
 "Favorisce la risoluzione di problemi, anche grazie allo sviluppo del problem solving.",
 "Può essere produttivo o riproduttivo, convergente o divergente, creativo, e critico."]

GLOSSARIO = [  # (termine, definizione) - definizioni dal materiale del prof
 ("Pensiero", "L'attività cognitiva di livello più elevato: concetti, ragionamento e soluzione di problemi."),
 ("Concetto", "Rappresentazione mentale riferita a un insieme o a una classe di oggetti."),
 ("Estensione", "L'ampiezza del concetto: quanti elementi vi rientrano."),
 ("Intensione", "Il grado di precisione del concetto: le caratteristiche specifiche dei suoi elementi."),
 ("Ragionamento induttivo", "Va dal particolare al generale, con conclusioni provvisorie."),
 ("Ragionamento deduttivo", "Va dal generale al particolare: se le premesse sono vere, la conclusione è necessariamente vera."),
 ("Insight", "Intuizione improvvisa: ristrutturazione del campo percettivo."),
 ("Pensiero divergente", "Va oltre le soluzioni tradizionali, con fluidità, flessibilità e originalità."),
 ("Pensiero critico", "Analizzare in modo riflessivo e oggettivo le informazioni per decidere cosa credere o fare."),
 ("Età mentale ed età cronologica", "Il livello reale di abilità cognitive e l'età anagrafica."),
 ("Quoziente intellettivo", "Il Q.I.: età mentale diviso età cronologica, per cento. Il valore medio è cento."),
 ("Life skills", "Le competenze per mettersi in relazione efficace con gli altri e affrontare le sfide quotidiane."),
]
V['GLOSSARIO'] = ["Glossario. Ripassiamo le parole chiave della lezione."] + [f"{t}. {d}" for t, d in GLOSSARIO]
V['GLOSSARIO'] = [s.replace('Il Q.I.:', 'Il quoziente intellettivo:') for s in V['GLOSSARIO']]

V['RIEPILOGO'] = ["Riepilogo della lezione. Primo argomento: il pensiero è l'attività cognitiva di livello più elevato e si basa su concetti e ragionamenti, induttivi o deduttivi.",
 "Secondo argomento: il problem solving può essere produttivo o riproduttivo, divergente o convergente, e il pensiero critico analizza le informazioni con prove affidabili.",
 "Terzo argomento: da Binet a Terman a Wechsler, i test misurano l'intelligenza; il quoziente intellettivo medio vale cento.",
 "Quarto argomento: Thurstone, Gardner, Sternberg e Goleman superano l'idea di un'intelligenza unica, e le life skills si sviluppano con la didattica attiva."]

COMPITI = [
 "Definisci il pensiero come attività cognitiva di livello superiore, spiegando come si strutturano i concetti (estensione, intensione e ordine gerarchico) e illustrando la differenza tra ragionamento induttivo e ragionamento deduttivo.",
 "Analizza le diverse modalità di pensiero legate al problem solving e alla creatività, confrontando il pensiero produttivo (insight) con quello riproduttivo, il pensiero divergente di Guilford con quello convergente, e illustrando le caratteristiche fondamentali del pensiero critico.",
 "Ricostruisci l'evoluzione storica dei test di intelligenza, partendo dagli studi di Alfred Binet e dal calcolo del Quoziente Intellettivo di Terman fino alla Scala Wechsler, e spiega quali sono stati i rischi di abuso di questi strumenti e quale uso clinico ed educativo se ne fa oggi in Italia.",
 "Confronta le principali teorie contemporanee che superano l'idea di un'intelligenza unica (Thurstone, Gardner, Sternberg e l'intelligenza emotiva e sociale di Goleman), collegandole al concetto di life skills definito dall'OMS nel 1992 e alle modalità per svilupparle in ambito scolastico."]
# testo per la voce: numeri in lettere, sigla spiegata
_VOCE_COMPITI = [c.replace("dall'OMS nel 1992", "dall'OMS, cioè l'Organizzazione Mondiale della Sanità, nel millenovecentonovantadue") for c in COMPITI]
V['COMPITI'] = (["Primo compito.", _VOCE_COMPITI[0], "Secondo compito.", _VOCE_COMPITI[1], "Terzo compito.", _VOCE_COMPITI[2],
  "Quarto compito.", _VOCE_COMPITI[3],
  "Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."])

# Quiz da 5 domande per argomento (testo + 4 risposte, la prima è la corretta): da approvare dalla master
QUIZ = {
 1: [("Che cosa indica l'estensione di un concetto?", ["L'ampiezza del concetto, cioè quanti elementi vi rientrano", "Il grado di precisione del concetto", "Il passaggio dal particolare al generale", "L'ordine dal più specifico al più generico"]),
     ("Che cosa mostra la ricerca neurofisiologica sul cervello?", ["Resta attivo anche nei momenti di riposo o di ozio mentale", "Si spegne del tutto quando non si fa nulla", "Si attiva solo per calcolare formule", "Dorme completamente durante la notte"]),
     ("Come procede il ragionamento induttivo?", ["Dal particolare al generale, con conclusioni provvisorie", "Dal generale al particolare, con conclusioni certe", "Solo per tentativi ed errori", "Senza partire da nessuna esperienza"]),
     ("Quando la conclusione di un ragionamento deduttivo è necessariamente vera?", ["Se le premesse sono vere e i passaggi logici sono corretti", "Sempre, anche con premesse false", "Solo se è già stata verificata dall'esperienza", "Quando è probabile"]),
     ("Come sono organizzati i concetti?", ["In ordine gerarchico, dal più generico al più specifico", "In ordine casuale", "Dal più specifico al più generico", "Senza alcun ordine, uno per volta"])],
 2: [("Che cos'è il problem solving?", ["La capacità di trovare la strada corretta per superare un ostacolo o risolvere un quesito", "L'applicazione meccanica di schemi appresi", "Un test per misurare il quoziente intellettivo", "Un tipo di memoria di lavoro"]),
     ("Che cos'è l'insight?", ["Un'intuizione improvvisa, cioè una ristrutturazione del campo percettivo", "Una soluzione trovata solo per tentativi ed errori", "Un errore di ragionamento", "Una regola della logica deduttiva"]),
     ("Che cosa fa il pensiero riproduttivo?", ["Applica schemi d'azione già appresi in passato", "Inventa soluzioni sempre nuove", "Mette in discussione ogni informazione", "Produce molte idee originali"]),
     ("Quali caratteristiche ha il pensiero divergente di Guilford?", ["Fluidità, flessibilità e originalità di idee", "Logica rigida e lineare", "Cerca una sola risposta corretta", "È tipico solo degli artisti"]),
     ("Che cosa fa chi pensa criticamente?", ["Fonda le affermazioni su prove affidabili e ascolta le opinioni altrui", "Accetta le informazioni senza verificarle", "Assume posizioni egocentriche", "Decide solo d'istinto"])],
 3: [("Chi creò in Francia i primi test di intelligenza, nel millenovecentoquattro?".replace('millenovecentoquattro','1904'), ["Alfred Binet", "Lewis Terman", "David Wechsler", "Howard Gardner"]),
     ("Quali due età confronta Binet?", ["L'età cronologica e l'età mentale", "L'età scolastica e l'età fisica", "L'età dei genitori e quella del figlio", "L'età biologica e l'età sociale"]),
     ("Come si calcola il quoziente intellettivo (Q.I.) secondo Terman?", ["Età mentale diviso età cronologica, per cento", "Età cronologica diviso età mentale, per dieci", "Età mentale più età cronologica", "Età mentale per età cronologica"]),
     ("Quale valore del Q.I. è il riferimento medio?", ["Cento", "Cinquanta", "Centocinquanta", "Dieci"]),
     ("A che cosa servono oggi in Italia i test di intelligenza?", ["A diagnosticare i DSA, cioè i disturbi specifici dell'apprendimento, e a costruire piani personalizzati", "A selezionare gli alunni migliori", "A stabilire chi può smettere di studiare", "A dividere le classi per bravura"])],
 4: [("Quanti fattori individua Thurstone nella sua teoria multifattoriale?", ["Sette abilità mentali primarie e indipendenti", "Tre abilità", "Nove abilità", "Un solo fattore generale"]),
     ("Quante tipologie di intelligenza individua Gardner nelle intelligenze multiple?", ["Nove", "Sette", "Tre", "Dieci"]),
     ("Quali sono le tre intelligenze di Sternberg?", ["Critico-analitica, creativo-sintetica e pratico-contestuale", "Verbale, numerica e spaziale", "Emotiva, sociale e musicale", "Logica, corporea e naturalistica"]),
     ("Che cos'è l'intelligenza emotiva secondo Goleman?", ["La capacità di monitorare, comprendere e gestire le proprie emozioni", "La capacità di fare calcoli", "Una predisposizione solo maschile", "La memoria di lavoro"]),
     ("Come si coltivano preferibilmente le life skills a scuola?", ["Con didattica attiva, lavori di gruppo e giochi di ruolo", "Solo con lezioni frontali", "Con test e gerarchie", "Non si possono sviluppare"])],
}
