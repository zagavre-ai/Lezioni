# -*- coding: utf-8 -*-
# Dati della lezione: slide (card intere dal PDF del prof), tempi (secondi del video originale), quiz, mappe
MATERIA = "Psicologia"
TITOLO = "La comunicazione"
FASCIA1 = "Giorgio Mazzotti"
FASCIA2 = "Prof. di Psicologia"

ARGOMENTI = [
 "La comunicazione come trasmissione di informazioni",
 "La pragmatica della comunicazione",
 "La comunicazione come relazione",
 "I mezzi di comunicazione",
]

# id slide -> (argomento, titolo, [card html], [parole chiave])
S = {
 "A":  (1, "Introduzione alla comunicazione", [
   "<b>Etimologia</b>: deriva dal latino <i>communis</i> (“comune”) e <i>communico</i> (“metto in comune”).",
   "<b>Evoluzione del significato</b>: inizialmente legato all’idea di <b>condividere</b> esperienze e pensieri; nel tempo ha prevalso il significato di <b>trasmettere o trasferire</b> informazioni.",
   "<b>Modelli teorici</b>: per spiegarla si usano diversi schemi, come il modello di Shannon (trasferimento dati) e quello di Jakobson (trasmissione di messaggi)."],
   ["communis","communico","Shannon","Jakobson"]),
 "B1": (1, "Il modello di Shannon (anni ’40)", [
   "<b>La definizione</b>: la comunicazione è intesa come un <b>trasferimento di informazioni tramite segnali</b>, da una fonte a una meta.",
   "<b>Elementi chiave</b>: richiede un apparato di trasmissione, uno di ricezione e un sistema di collegamento (es. cavi, antenne)."],
   ["segnali","fonte","meta"]),
 "B2": (1, "Il modello di Shannon (anni ’40)", [
   "<b>Il problema principale</b>: il controllo della <b>correttezza del segnale</b>.",
   "<b>Fattori di disturbo</b>: ostacoli fisici o psicologici (rumori di fondo, immagini sgranate) che impediscono la corretta trasmissione."],
   ["correttezza del segnale","fattori di disturbo"]),
 "C1": (1, "Il modello di Jakobson e i suoi elementi", [
   "<b>mittente</b>: chi invia il messaggio",
   "<b>destinatario</b>: chi riceve il messaggio",
   "<b>messaggio</b>: l’informazione trasmessa."],
   ["6 elementi","mittente","destinatario","messaggio"]),
 "C2": (1, "Il modello di Jakobson e i suoi elementi", [
   "<b>contesto</b>: la situazione a cui si riferisce il messaggio",
   "<b>codice</b>: il sistema di segni usato (es. una lingua) che deve essere comune a mittente e destinatario",
   "<b>canale</b>: il mezzo fisico o psicologico attraverso cui viaggia il messaggio (es. voce, aria, onde radio)."],
   ["contesto","codice","canale"]),
 "D1": (1, "Le funzioni della lingua (secondo Jakobson)", [
   "<b>Funzione informativa o referenziale</b>: centrata sul contesto (es. fornire informazioni oggettive).",
   "<b>Funzione persuasiva o conativa</b>: centrata sul destinatario (es. comandi, inviti, consigli per far agire l’altro)."],
   ["informativa","persuasiva"]),
 "D2": (1, "Le funzioni della lingua (secondo Jakobson)", [
   "<b>Funzione emotiva o espressiva</b>: centrata sul mittente (es. esprimere i propri sentimenti ed emozioni).",
   "<b>Funzione metalinguistica</b>: centrata sul codice stesso (es. quando si parla o si chiede spiegazioni sulla lingua)."],
   ["emotiva","metalinguistica"]),
 "E":  (1, "Critica al modello di Jakobson", [
   "<b>Modello lineare e unidirezionale</b>: attribuisce la responsabilità del successo comunicativo quasi solo al mittente.",
   "<b>Mancanza del feedback</b>: non considera adeguatamente la <b>risposta del destinatario</b>, che trasforma il flusso in un processo bidirezionale.",
   "<b>La teoria di Palo Alto</b>: ritiene questo approccio superato perché non considera il contesto e lo sviluppo tecnologico moderno."],
   ["lineare","unidirezionale","feedback"]),
 "F1": (2, "La pragmatica e gli assiomi della comunicazione", [
   "<b>La pragmatica</b>: studia gli <b>effetti della comunicazione</b> sul comportamento delle persone.",
   "<b>1° assioma</b>: <b>è impossibile non comunicare</b>. Qualsiasi comportamento (anche il silenzio o l’indifferenza) trasmette un messaggio.",
   "<b>2° assioma</b>: ogni comunicazione ha un aspetto di <b>contenuto</b> (le informazioni) e uno di <b>relazione</b> (come deve essere inteso il messaggio)."],
   ["pragmatica","assiomi","Palo Alto"]),
 "F2": (2, "Gli assiomi della comunicazione", [
   "<b>3° assioma</b>: la natura di una relazione dipende dalla <b>punteggiatura delle sequenze</b> di comunicazione tra i partecipanti (interpretazione di causa ed effetto).",
   "<b>4° assioma</b>: gli esseri umani comunicano sia con il <b>modulo numerico</b> (digitale/verbale, es. le parole) sia con il <b>modulo analogico</b> (non verbale, es. gesti, posizioni del corpo).",
   "<b>5° assioma</b>: gli scambi comunicativi possono essere <b>simmetrici</b> (basati sull’uguaglianza dei ruoli) o <b>complementari</b> (basati sulla differenza di potere o ruolo, es. insegnante-allievo)."],
   ["punteggiatura","numerico","analogico","simmetrici","complementari"]),
 "H1": (2, "La comunicazione non verbale (CNV)", [
   "<b>Importanza</b>: negli studi di Palo Alto emerge che le parole incidono solo per il <b>10%</b> nella comprensione di un messaggio, il resto dipende dalla CNV (comunicazione non verbale).",
   "<b>prossemica</b>: gestione dello spazio e delle distanze interpersonali (intima, personale, sociale, pubblica)",
   "<b>segnali paralinguistici</b>: tono, ritmo, volume della voce e silenzi"],
   ["CNV","prossemica","paralinguistici"]),
 "H2": (2, "La comunicazione non verbale (CNV)", [
   "<b>aspetto esteriore</b>: abbigliamento, trucco e acconciatura",
   "<b>segnali cinesici e gestuali</b>: movimenti del corpo, espressioni del viso, sguardi e gesti."],
   ["aspetto esteriore","cinesici","gestuali"]),
 "I":  (3, "La psicologia sistemico-relazionale e umanistica", [
   "<b>Approccio sistemico</b>: introdotto da Gregory Bateson; analizza la comunicazione considerando le persone all’interno di un “<b>sistema</b>” di relazioni governato da regole proprie.",
   "<b>Il doppio legame</b>: comunicazione problematica con messaggi contraddittori e incompatibili tra loro.",
   "<b>Approccio umanistico</b>: elaborato da Carl Rogers; si concentra sulla <b>comunicazione autentica</b> ed empatica, fondamentale soprattutto nelle relazioni educative e di aiuto."],
   ["Bateson","sistema","doppio legame","Rogers"]),
 "J":  (4, "I mezzi di comunicazione: dalla scrittura ai mass media", [
   "<b>La rivoluzione della scrittura</b>: ha permesso di superare i limiti spazio-temporali della comunicazione orale, garantendo la registrazione e la conservazione dei messaggi.",
   "<b>I mezzi di comunicazione di massa (mass media)</b>: giornali, radio, TV e cinema, capaci di trasmettere un messaggio a un pubblico vastissimo.",
   "<b>La tesi di McLuhan</b>: <i>“il mezzo è il messaggio”</i>. I media non sono neutrali; la struttura del mezzo tecnologico influenza il pensiero e la società più del contenuto stesso trasmesso."],
   ["scrittura","mass media","McLuhan"]),
 "K":  (4, "La comunicazione digitale e i nuovi media", [
   "<b>Caratteristiche</b>: basata sulla tecnologia digitale, trasforma gli utenti da spettatori passivi a <b>protagonisti attivi</b>.",
   "<b>I Social Media</b>: reti virtuali (blog, social network, chat) che consentono di condividere contenuti e interagire istantaneamente.",
   "<b>Tratti distintivi</b>: frammentarietà, interattività, personalizzazione e multimedialità."],
   ["digitale","social media","interattività"]),
 "L":  (4, "La comunicazione pubblicitaria", [
   "<b>Funzioni</b>: oltre a informare, ha una forte <b>funzione persuasiva</b> per convincere il consumatore all’acquisto.",
   "<b>Via centrale</b>: il ricevente analizza razionalmente il contenuto informativo (utilità, affidabilità)",
   "<b>Via periferica</b>: il ricevente viene attratto da aspetti esteriori ed emotivi (musica, testimonial, ambientazione), richiedendo un basso sforzo cognitivo."],
   ["Petty e Cacioppo","via centrale","via periferica"]),
}
# nella slide L la riga «Modello di Petty e Cacioppo (le due vie)» diventa sottotitolo
SOTTO = {"L": "Modello di Petty e Cacioppo (le due vie)", "C1":"I 6 elementi fondamentali: ogni atto comunicativo richiede", "C2":"I 6 elementi fondamentali: ogni atto comunicativo richiede", "H1":"", "H2":"I segnali principali"}

# Pezzi del docente. Ogni pezzo: (inizio_sorgente, fine_sorgente, [(slide, [tempo_accensione card ...]) ...] come lista di eventi)
# eventi: (tempo_sorgente, slide, indice_card_accesa o None)
D = {
 0: dict(a=0.70, b=141.40, ev=[]),   # introduzione sulla copertina
 1: dict(a=143.30, b=587.30, ev=[
   (143.3,"B1",None),(151.5,"B1",0),(160.3,"B1",1),(172.5,"B2",0),(181.0,"B2",1),
   (196.8,"A",0),(214.3,"A",1),(228.0,"A",2),
   (237.2,"B1",0),(253.4,"B1",1),(271.9,"B2",0),(275.8,"B2",1),
   (285.2,"C1",None),(318.5,"C1",0),(321.6,"C1",1),(324.6,"C1",2),(327.6,"C2",0),(332.9,"C2",1),(341.0,"C2",2),
   (352.4,"D1",None),(361.1,"D1",0),(371.6,"D1",1),(384.7,"D2",0),(391.3,"D2",1),
   (415.6,"E",0),(436.8,"E",1),
   (451.6,"C1",None),(455.6,"C1",0),(461.8,"C1",1),(464.9,"C1",2),(468.8,"C2",0),(475.3,"C2",1),(488.5,"C2",2),
   (495.6,"D1",None),(498.3,"D1",0),(514.5,"D1",1),(528.2,"D2",0),(546.4,"D2",1),
   (559.1,"E",None),(563.8,"E",0),(571.4,"E",1),(582.8,"E",2)]),
 2: dict(a=587.80, b=1039.30, ev=[
   (587.8,"F1",None),(614.7,"F1",1),(630.4,"F1",2),(646.4,"F2",0),(673.6,"F2",1),(689.7,"F2",2),
   (775.1,"F1",None),(780.8,"F1",0),(786.1,"F1",1),(796.5,"F1",2),(804.6,"F2",0),(815.4,"F2",1),(827.2,"F2",2),
   (887.2,"H1",None),(893.9,"H1",0),(910.0,"H1",2),(922.2,"H2",0),(925.6,"H2",1),(931.5,"H1",1),(979.4,"H2",1),
   (997.5,"H1",0),(1011.4,"H1",1),(1022.1,"H1",2),(1027.1,"H2",0),(1034.2,"H2",1)]),
 3: dict(a=1040.90, b=1098.70, ev=[(1040.9,"I",None),(1056.1,"I",0),(1066.6,"I",1),(1089.6,"I",2)]),
 4: dict(a=1100.10, b=1371.10, ev=[
   (1100.1,"J",None),(1115.1,"J",0),(1140.5,"J",1),(1158.9,"J",2),
   (1186.2,"K",None),(1192.7,"K",0),
   (1231.8,"L",0),(1261.5,"L",1),(1280.0,"L",2),
   (1291.3,"K",None),(1293.9,"K",0),(1305.8,"K",1),(1315.3,"K",2),
   (1328.7,"L",None),(1333.3,"L",0),(1341.1,"L",1),(1354.4,"L",2)]),
 5: dict(a=1373.00, b=1387.60, ev=[]),   # saluto finale
}

# Mappe: nodi (id, x, y, w, testo, colore), archi (da, a, etichetta); ordine di costruzione = ordine nei nodi
# colori BES: pesca centrale, celeste date/sequenze, paglierino parole chiave, menta esempi/opere, lilla conseguenze
MAPPE = {
 1: dict(titolo="Che cos’è la comunicazione come trasmissione di informazioni?", nodi=[
   ("c",960,260,620,"LA COMUNICAZIONE","pesca"),
   ("a",500,520,560,"un trasferimento di dati","giallo"),
   ("b",1420,520,640,"una trasmissione di messaggi","giallo"),
   ("a2",500,800,520,"modello di Shannon","menta"),
   ("b2",1420,800,640,"6 elementi di base della comunicazione","giallo"),
   ("b3",1760,1010,0,"","")],
   archi=[("c","a","è"),("c","b",""),("a","a2",""),("b","b2","basata su")],
   extra=[("b2","b3")]),
}
