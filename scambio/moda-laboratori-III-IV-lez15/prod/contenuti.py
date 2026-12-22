# Contenuti della lezione (tutto dal materiale della prof). Usato da voci, scene e json di consegna.
MATERIA = 'Laboratori tecnologici ed esercitazioni'
TITOLO = 'Stesura e taglio'
CORSO = 'Tecnico Sistema Moda'
ARG = [
 ('Commessa di taglio e pianificazione', 'La commessa di taglio e la pianificazione'),
 ('Stesura del materasso', 'La stesura del materasso'),
 ('Tecniche di taglio', 'Le tecniche di taglio'),
 ('Post taglio e confezionamento', 'Il post taglio e il confezionamento'),
]
# --- voci Kore (nome -> testo). Numeri in lettere.
VOCI = {
 'BENVENUTO': "Benvenuti alla lezione: Stesura e taglio. Vedremo il percorso che porta dalla commessa di taglio al pacco finale per la confezione.",
 'ARGOMENTI': "In questa lezione vedremo quattro argomenti. Primo: la commessa di taglio e la pianificazione. Secondo: la stesura del materasso. Terzo: le tecniche di taglio. Quarto: il post taglio e il confezionamento.",
 'TORNA': "Ora torniamo dalla professoressa.",
 'APPROF1': "Quanto tessuto bisogna ordinare? Si parte dal consumo netto, cioè la lunghezza netta del piazzamento. Poi si aggiungono i centimetri di sicurezza: generalmente tre centimetri all'inizio e tre alla fine del piazzamento. Infine si aggiunge una percentuale per le difettosità del tessuto, di solito tra il tre e il cinque per cento. Nel disegno, B più A più B più C è il tessuto da acquistare per ogni capo da produrre. Con un semplice calcolo che mette in relazione il numero di capi con il consumo totale previsto, l'ufficio commerciale ottiene l'esatto quantitativo di tessuto da ordinare.",
 'APPROF2': "Stesura a zig-zag oppure stesura tagliata in testata? Nella stesura a zig-zag il carrello stenditore fa un percorso ininterrotto di andata e ritorno, senza mai muoversi a vuoto: è veloce ed economica. Ma il tessuto cambia verso a ogni strato, quindi va bene solo per il verso indifferente o semiobbligato. Nella stesura tagliata in testata, a ogni strato corrisponde un taglio del tessuto. Dopo il primo strato il carrello deve tornare a vuoto al punto di partenza, quindi è più lenta. Però rispetta il verso del tessuto ed è indispensabile per i materiali a verso obbligato.",
 'APPROF3': "Come funziona il taglio automatico? Prima il materasso viene coperto da un foglio di polietilene. Poi si aspira l'aria e si crea il sottovuoto: il materiale resta stabile e il taglio diventa più preciso. Dal videoterminale collegato alla macchina si carica il piazzamento digitale, con le istruzioni di taglio, comprese le tacche e i fori di posizione. La macchina più diffusa è quella a lama alternativa, adatta a materassi fino a circa sei, sette centimetri di altezza sotto vuoto. Il suo cuore è la testa di taglio: un meccanismo molto complesso, che taglia e tiene sotto controllo tutta la lavorazione.",
 'APPROF4': "Come si prepara il pacco per la confezione? Prima si numerano i pezzi: una piccola etichetta riporta il codice del modello, il colore, lo strato di provenienza, la taglia e il cliente. Poi si prende il pezzo più ampio come base e si arrotolano sopra i pezzi più piccoli. Il pacco si chiude con la legatura manuale, che usa scarti di tessuto o cimose, cioè i bordi del tessuto, come nastri. Oppure con la reggettatrice, l'attrezzatura che avvolge il materiale con un nastro di plastica saldato a caldo. Infine, i sacchi di nylon trasparente proteggono il tagliato.",
 'GLOSSARIO': "Il glossario della lezione. Commessa di taglio: l'ordine di lavorazione, cartaceo o digitale, con i capi da tagliare per taglia e colore. Piazzamento: quello che viene collocato sul materasso per essere tagliato. Materasso: la sovrapposizione di tanti strati di tessuto, con cimose e testate allineate. Stesura: l'operazione che sovrappone gli strati di tessuto. Carrello stenditore: srotola le pezze, allinea i bordi e mantiene la tensione. Spezzonatura: la divisione preliminare del materasso in pezzi più piccoli. Sottovuoto: l'aria viene aspirata sotto un foglio di polietilene, per dare stabilità e precisione al taglio. Reggettatrice: avvolge il pacco con un nastro di plastica saldato a caldo. Capi fallati: capi con toni di colore non omogenei.",
 'RIPASSO_FIN': "Ripassiamo i quattro argomenti. Primo: la commessa di taglio è l'ordine di lavorazione, e il reparto commerciale calcola il fabbisogno di tessuto. Secondo: la stesura forma il materasso, a zig-zag oppure tagliata in testata. Terzo: il piazzamento si fissa, poi il taglio è manuale oppure automatico. Quarto: i pezzi si numerano e il pacco si chiude con la legatura manuale o con la reggettatrice.",
 'MAPPA_FIN': "La mappa della lezione. Dalla commessa di taglio e pianificazione si passa alla stesura del materasso. Poi le tecniche di taglio. Infine il post taglio e il confezionamento.",
 'VERIFICA_INTRO': "Verifica finale. Rispondi alle dodici domande: per superarla serve almeno l'ottanta per cento di risposte corrette.",
 'COMPITI': "Rispondi alle seguenti domande. Primo compito. Che cos'è la commessa di taglio e quale ruolo svolgono il reparto commerciale e l'ufficio tecnico nell'organizzazione della produzione? Spiega inoltre la differenza tra sistema libero e sistema obbligato di vendita. Secondo compito. Descrivi le diverse tipologie di piazzamento utilizzate nell'industria dell'abbigliamento: monotaglia, monotaglia in continuo, multicapo, multitaglia, multitaglia totale e multicapo-multitaglia, evidenziandone vantaggi e svantaggi. Terzo compito. Che cos'è la stesura del tessuto e quali differenze esistono tra stesura a zig-zag e stesura tagliata in testata? Indica anche le situazioni in cui ciascun sistema è maggiormente utilizzato. Quarto compito. Illustra le principali fasi che seguono la stesura del materasso fino all'invio dei pezzi alla confezione, comprendendo: fissaggio del piazzamento; taglio manuale e automatico; numerazione dei pezzi; formazione del pacco finale. Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.",
}
COMPITI = [
 "Che cos'è la commessa di taglio e quale ruolo svolgono il reparto commerciale e l'ufficio tecnico nell'organizzazione della produzione? Spiega inoltre la differenza tra sistema libero e sistema obbligato di vendita.",
 "Descrivi le diverse tipologie di piazzamento utilizzate nell'industria dell'abbigliamento (monotaglia, monotaglia in continuo, multicapo, multitaglia, multitaglia totale e multicapo-multitaglia) evidenziandone vantaggi e svantaggi.",
 "Che cos'è la stesura del tessuto e quali differenze esistono tra stesura a zig-zag e stesura tagliata in testata? Indica anche le situazioni in cui ciascun sistema è maggiormente utilizzato.",
 "Illustra le principali fasi che seguono la stesura del materasso fino all'invio dei pezzi alla confezione, comprendendo: fissaggio del piazzamento; taglio manuale e automatico; numerazione dei pezzi; formazione del pacco finale.",
]
# --- ripasso (pillole): righe = schermo; la voce legge le righe in fila
PILLOLE = [
 ["La commessa di taglio è un ordine di lavorazione, cartaceo o digitale, con i capi da tagliare per taglia e colore.",
  "Sistema libero: quantità diverse per taglia e colore. Sistema obbligato: quantità prefissate.",
  "Il reparto commerciale raccoglie le commesse e calcola il fabbisogno di tessuto.",
  "Al consumo netto si aggiungono tre centimetri all'inizio e tre alla fine, più una percentuale tra il tre e il cinque per cento per le difettosità.",
  "L'ufficio tecnico predispone l'ordine di taglio: contano il tipo di tessuto, la lunghezza dei tavoli e il sistema di taglio.",
  "I piazzamenti: monotaglia, monotaglia in continuo, multicapo, multitaglia, multitaglia totale, multicapo e multitaglia."],
 ["La stesura sovrappone tanti strati di tessuto, con cimose, cioè i bordi, e testate allineate: si forma il materasso.",
  "Scopo: tagliare insieme molti pezzi, in meno tempo e con dimensioni uniformi.",
  "Zig-zag: veloce ed economica, ma solo per verso indifferente o semiobbligato.",
  "Tagliata in testata: più lenta, ma rispetta il verso del tessuto.",
  "La carta da sottomaterasso fa attrito e rende il materasso più stabile. Le pezze si dividono per bagno di colore.",
  "La stesura può essere a mano, con carrelli stenditori o con stenditori a culla."],
 ["Il piazzamento si fissa con punti metallici o, se è su carta termoadesiva, con ferri da stiro.",
  "Taglio manuale: forbici, taglierine circolari e verticali, seghe a nastro. Spesso c'è prima la spezzonatura.",
  "Si taglia dalle sagome più esterne. Prima i pezzi più importanti: davanti, dietro e maniche. Poi colletti e tasche.",
  "Taglio automatico: lama alternativa, con il materasso sotto un foglio di polietilene e il sottovuoto.",
  "Il piazzamento digitale si carica dal videoterminale, con tacche e fori di posizione.",
  "Altezza del materasso: fino a diciotto, venti centimetri nel taglio manuale; cinque, otto centimetri sotto vuoto nel taglio automatico."],
 ["Dopo il taglio ogni pezzo riceve una piccola etichetta: codice del modello, colore, strato di provenienza, taglia e cliente.",
  "L'etichetta si applica con resine adesive, punti metallici o cucitura.",
  "La numerazione evita i capi fallati, cioè con toni di colore non omogenei.",
  "Per il pacco, il pezzo più ampio fa da base e i pezzi più piccoli si arrotolano sopra.",
  "La chiusura avviene con legatura manuale o con la reggettatrice.",
  "I sacchi di nylon trasparente proteggono il tagliato."],
]
for i, p in enumerate(PILLOLE): VOCI['RIPASSO%d' % (i + 1)] = ' '.join(p)
# --- mappe del prof: nodi (id, tipo, righe, [padre]) ; tipo: c=centrale pesca, k=chiave paglierino, e=esempi menta, s=sequenza celeste, q=conseguenze lilla
# 'v' = frase letta dalla voce Kore per quel nodo (stesse parole della mappa)
MAPPE = [
 {'domanda': "Che cos'è la commessa di taglio e come si pianifica l'ordine?", 'nodi': [
   ('C', 'c', ['Commessa di taglio e pianificazione'], None, 'Al centro: commessa di taglio e pianificazione.'),
   ('H1', 's', ['Commessa di taglio'], 'C', 'Primo ramo: commessa di taglio.'),
   ('D1', 'e', ['Ordine di lavorazione che specifica:', '• quantità', '• taglie', '• colori', 'Può essere:', '• cartaceo', '• digitale'], 'H1', "È un ordine di lavorazione che specifica quantità, taglie e colori. Può essere cartaceo o digitale."),
   ('H2', 'k', ['Sistemi di vendita'], 'C', 'Secondo ramo: sistemi di vendita.'),
   ('D2', 'e', ['Sistema libero', '• Massima flessibilità', '• Quantità variabili per taglia e colore', 'Sistema obbligato', '• Quantità prestabilite', '• Multipli o assortimenti fissi'], 'H2', 'Sistema libero: massima flessibilità, quantità variabili per taglia e colore. Sistema obbligato: quantità prestabilite, multipli o assortimenti fissi.'),
   ('H3', 'k', ['Calcolo fabbisogno tessuto'], 'C', 'Terzo ramo: calcolo fabbisogno tessuto.'),
   ('D3', 'e', ['Comprende:', '• consumo netto', '• margini di sicurezza (circa 3 cm)', '• quota per difettosità (3-5%)'], 'H3', 'Comprende: consumo netto, margini di sicurezza, circa tre centimetri, e quota per difettosità, dal tre al cinque per cento.'),
   ('H4', 'k', ['Tipologie di piazzamento'], 'C', 'Quarto ramo: tipologie di piazzamento.'),
   ('D4', 'e', ['• Monotaglia', '• Monotaglia in continuo', '• Multicapo stessa taglia', '• Multitaglia', '• Multicapo e multitaglia', 'Obiettivo:', '• ridurre sprechi e consumi'], 'H4', "Monotaglia, monotaglia in continuo, multicapo stessa taglia, multitaglia, multicapo e multitaglia. L'obiettivo è ridurre sprechi e consumi."),
   ('H5', 'k', ["Pianificazione dell'ordine"], 'C', "Quinto ramo: pianificazione dell'ordine."),
   ('D5', 'e', ['Fattori determinanti', '• tipologia di tessuto', '• verso di stesura', '• numero di strati', '• lunghezza dei tavoli', '• sistema di taglio'], 'H5', 'Fattori determinanti: tipologia di tessuto, verso di stesura, numero di strati, lunghezza dei tavoli, sistema di taglio.')]},
 {'domanda': "Che cos'è la stesura del tessuto e come si forma il materasso?", 'nodi': [
   ('C', 'c', ['Stesura del materasso'], None, 'Al centro: stesura del materasso.'),
   ('H1', 's', ['Obiettivo'], 'C', 'Primo ramo: obiettivo.'),
   ('D1', 'e', ['• Riduzione dei tempi di produzione', '• Uniformità dimensionale dei pezzi'], 'H1', 'Riduzione dei tempi di produzione e uniformità dimensionale dei pezzi.'),
   ('H2', 'k', ['Tecnologie di stesura'], 'C', 'Secondo ramo: tecnologie di stesura.'),
   ('D2', 'e', ['Manuale', '• Due operatori', '• Adatta a piccole aziende', 'Carrelli stenditori', '• Tensione costante', '• Maggiore precisione', 'Stenditori a culla', '• Per rotoli pesanti', '• Produzioni elevate'], 'H2', 'Manuale: due operatori, adatta a piccole aziende. Carrelli stenditori: tensione costante, maggiore precisione. Stenditori a culla: per rotoli pesanti, produzioni elevate.'),
   ('H3', 'k', ['Sistemi principali'], 'C', 'Terzo ramo: sistemi principali.'),
   ('D3', 'e', ['Stesura a zig-zag (faldata)', '• Rapida', '• Economica', '• Solo per tessuti a verso indifferente', 'Stesura tagliata in testata', '• Più lenta', '• Mantiene il verso del tessuto', '• Adatta a tessuti con verso obbligato'], 'H3', 'Stesura a zig-zag, o faldata: rapida, economica, solo per tessuti a verso indifferente. Stesura tagliata in testata: più lenta, mantiene il verso del tessuto, adatta a tessuti con verso obbligato.'),
   ('H4', 'q', ['Stabilità e qualità'], 'C', 'Quarto ramo: stabilità e qualità.'),
   ('D4', 'q', ['• Carta da sottomaterasso', '• Controllo del bagno di colore', '• Separazione delle pezze con tonalità differenti'], 'H4', 'Carta da sottomaterasso, controllo del bagno di colore, separazione delle pezze con tonalità differenti.')]},
 {'domanda': "Come si fissa il piazzamento e come si taglia il materasso?", 'nodi': [
   ('C', 'c', ['Tecniche di taglio'], None, 'Al centro: tecniche di taglio.'),
   ('H1', 's', ['Fissaggio del piazzamento'], 'C', 'Primo ramo: fissaggio del piazzamento.'),
   ('D1', 'e', ['• Punti metallici', '• Carta termoadesiva', "• Vuoto d'aria con fogli plastici"], 'H1', "Punti metallici, carta termoadesiva, vuoto d'aria con fogli plastici."),
   ('H2', 'k', ['Taglio manuale'], 'C', 'Secondo ramo: taglio manuale.'),
   ('D2', 'e', ['Strumenti:', '• forbici', '• taglierine circolari', '• taglierine verticali', '• sega a nastro', 'Spesso preceduto da:', '• spezzonatura'], 'H2', 'Strumenti: forbici, taglierine circolari, taglierine verticali, sega a nastro. Spesso preceduto da spezzonatura.'),
   ('H3', 'k', ['Taglio automatico'], 'C', 'Terzo ramo: taglio automatico.'),
   ('D3', 'e', ['• Lama alternativa', '• Piazzamento digitale', '• Sistema sottovuoto', '• Foglio di polietilene stabilizzante'], 'H3', 'Lama alternativa, piazzamento digitale, sistema sottovuoto, foglio di polietilene stabilizzante.'),
   ('H4', 'q', ['Prassi di taglio'], 'C', 'Quarto ramo: prassi di taglio.'),
   ('D4', 's', ['Ordine consigliato:', '1. Davanti', '2. Dietro', '3. Maniche', '4. Colletti', '5. Tasche'], 'H4', 'Ordine consigliato: primo, davanti. Secondo, dietro. Terzo, maniche. Quarto, colletti. Quinto, tasche.')]},
 {'domanda': "Che cosa si fa dopo il taglio, fino alla formazione del pacco?", 'nodi': [
   ('C', 'c', ['Post taglio e confezionamento'], None, 'Al centro: post taglio e confezionamento.'),
   ('H1', 's', ['Numerazione degli strati'], 'C', 'Primo ramo: numerazione degli strati.'),
   ('D1', 'e', ['Applicazione di etichette per identificare:', '• modello', '• taglia', '• colore', '• strato di provenienza'], 'H1', 'Applicazione di etichette per identificare modello, taglia, colore e strato di provenienza.'),
   ('H2', 'k', ['Sistemi di etichettatura'], 'C', 'Secondo ramo: sistemi di etichettatura.'),
   ('D2', 'e', ['• Resine adesive', '• Punti metallici', '• Cucitura'], 'H2', 'Resine adesive, punti metallici, cucitura.'),
   ('H3', 'k', ['Formazione del pacco'], 'C', 'Terzo ramo: formazione del pacco.'),
   ('D3', 'e', ['• I pezzi piccoli vengono arrotolati sul pezzo principale', '• Chiusura mediante:', '• legatura manuale', '• reggettatrice'], 'H3', 'I pezzi piccoli vengono arrotolati sul pezzo principale. Chiusura mediante legatura manuale o reggettatrice.'),
   ('H4', 'q', ['Protezione finale'], 'C', 'Quarto ramo: protezione finale.'),
   ('D4', 'q', ['• Sacchi di nylon trasparente', '• Protezione da sporco e smarrimento durante il trasporto'], 'H4', 'Sacchi di nylon trasparente. Protezione da sporco e smarrimento durante il trasporto.')]},
]
for i, m in enumerate(MAPPE): VOCI['MAPPA%d' % (i + 1)] = ' '.join(n[4] for n in m['nodi'])
# --- quiz per argomento (5 domande, 3 risposte; la prima è la corretta). DA APPROVARE dalla master.
QUIZ = [
 [("Che cosa specifica la commessa di taglio?", "Il quantitativo di capi da tagliare, suddiviso per taglia e colore", "Il prezzo di vendita di ogni capo", "Il tipo di macchina da cucire da usare"),
  ("Nel sistema di vendita libero, l'azienda…", "non impone condizioni al cliente, che può ordinare quantità diverse per taglia e colore", "vincola il cliente a quantità prefissate", "accetta solo ordini con lo stesso numero di capi per ogni taglia"),
  ("Quali centimetri di sicurezza si aggiungono, generalmente, al consumo netto?", "Tre all'inizio e tre alla fine del piazzamento", "Dieci all'inizio del piazzamento", "Venti alla fine del piazzamento"),
  ("Quale percentuale si aggiunge per compensare le difettosità del tessuto?", "Tra il 3% e il 5%", "Il 15%", "Il 50%"),
  ("Chi predispone l'effettivo ordine di taglio?", "L'ufficio tecnico", "Il reparto confezione", "Il cliente finale")],
 [("Che cos'è il materasso?", "Un letto di tessuto formato da tanti strati sovrapposti", "Un'imbottitura sintetica per le giacche", "Un tavolo di legno per il taglio"),
  ("Qual è lo scopo principale della stesura?", "Consentire il taglio contemporaneo di molti pezzi, riducendo i tempi", "Lavare il tessuto prima del taglio", "Stampare il piazzamento sul tessuto"),
  ("La stesura a zig-zag è adatta a tessuti con verso…", "indifferente o semiobbligato", "solo obbligato", "solo cerato o vellutato"),
  ("A che cosa serve la carta da sottomaterasso?", "A fare attrito con il tessuto e limitare gli scivolamenti", "A pulire la lama della taglierina", "A separare i colori diversi"),
  ("Per quali lavorazioni sono consigliati gli stenditori a culla?", "Per grossi quantitativi e rotoli molto pesanti", "Per i piccoli lotti con cambio frequente di pezza", "Solo per i prototipi")],
 [("Come si può fissare il piazzamento al materasso?", "Con punti metallici o, su carta termoadesiva, con ferri da stiro", "Con la colla per il legno", "Con i chiodi"),
  ("Che cos'è la spezzonatura?", "La divisione del materasso in pezzi più piccoli, più facili da lavorare", "La numerazione dei pezzi tagliati", "La chiusura del pacco"),
  ("Da quali sagome si inizia, di prassi, il taglio manuale?", "Dalle sagome più esterne", "Dalle sagome più piccole", "Da quelle al centro del materasso"),
  ("Qual è la macchina più diffusa per il taglio automatico?", "Quella a lama alternativa", "La sega a nastro", "La forbice elettrica"),
  ("A che cosa serve il sottovuoto nel taglio automatico?", "A dare stabilità al materiale e più precisione al taglio", "A scaldare il tessuto", "A leggere le etichette")],
 [("Che cosa riporta l'etichetta di numerazione?", "Codice del modello, colore, strato di provenienza, taglia e cliente", "Solo il prezzo del capo", "Il nome dell'operatore"),
  ("Che cosa sono i capi fallati?", "Capi con toni di colore non omogenei", "Capi con troppe tasche", "Capi di taglia troppo grande"),
  ("Nella formazione del pacco, che cosa si usa come base?", "Il pezzo più ampio", "Il pezzo più piccolo", "Un foglio di carta"),
  ("Con quale attrezzatura si chiude il pacco, oltre alla legatura manuale?", "Con la reggettatrice", "Con la macchina da cucire", "Con il ferro da stiro"),
  ("A che cosa servono i sacchi di nylon trasparente?", "A evitare che il tagliato si sporchi o si confonda con altri pacchi", "A stirare i pezzi", "A etichettare gli strati")],
]
QUIZ_TIT = ['Commessa di taglio e pianificazione', 'Stesura del materasso', 'Tecniche di taglio', 'Post taglio e confezionamento']
# --- immagini ad acquerello (richiesta alla master)
IMMAGINI = [
 ('IMG_COPERTINA', "una sala taglio di un'azienda di abbigliamento: un lungo tavolo con tessuto steso a più strati (il materasso) e, in primo piano, forbici da sarto e un rotolo di tessuto; atmosfera da disegno di stilista, nessuna persona in primo piano"),
 ('IMG_A1_commessa', "una scrivania con l'ordine di lavorazione cartaceo (fogli e un elenco per taglie e colori), un tablet con una tabella, rotoli di tessuto di colori diversi appoggiati vicino; composizione intera e ordinata"),
 ('IMG_A2_materasso', "un lungo tavolo da stesura con un materasso di tessuto a molti strati sovrapposti con i bordi allineati e un carrello stenditore con il rotolo di tessuto; vista laterale, tutto il tavolo intero"),
 ('IMG_A3_taglio', "una macchina da taglio automatica con la testa di taglio sopra un materasso di tessuto coperto da un foglio trasparente di polietilene (sottovuoto); macchina intera"),
 ('IMG_A4_pacco', "un pacco di pezzi di tessuto tagliati, arrotolati e legati con una striscia di tessuto, accanto a un sacco di nylon trasparente; composizione intera su fondo bianco"),
]
