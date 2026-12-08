# Piano della lezione: argomenti, slide-card, pezzi del docente (tempi sulla registrazione originale)
TITOLO="L'UMANESIMO E IL RINASCIMENTO"
ARG=[(1,"Una nuova visione del mondo"),(2,"L'Umanesimo: l'uomo al centro e la filologia"),
     (3,"Il Rinascimento: arte, scienza e politica"),(4,"La diffusione della cultura: la stampa e le donne")]
# testo delle card = testo delle slide del docente (refusi: «es.» sciolto in «ad esempio»)
C={
'crisi':"<b>Superare la crisi:</b> alla fine del XIV secolo l'Italia supera le pestilenze e le carestie medievali, avviando una rinascita culturale basata sulla fiducia nelle capacità umane.",
'tradiz':"<b>Oltre la tradizione:</b> si supera il sapere tradizionale delle istituzioni ecclesiastiche, riscoprendo gli splendori dell'antichità classica.",
'medioevo':"<b>Il termine «Medioevo»:</b> gli intellettuali dell'epoca coniano l'espressione «età di mezzo» per definire negativamente i secoli bui che li separavano dal mondo antico.",
'orizz':"<b>Nuovi orizzonti:</b> inizia un'epoca di grandi viaggi ed esplorazioni geografiche verso territori sconosciuti.",
'laica':"<b>La cultura laica:</b> il fenomeno parte dall'Italia del Quattrocento, dove lo sviluppo di una borghesia mercantile e l'accumulo di capitali favoriscono lo studio e l'indipendenza dalla Chiesa.",
'lodi':"<b>La pace di Lodi (1454):</b> garantisce cinquant'anni di stabilità politica nella penisola italiana, favorendo la fioritura artistica.",
'mecen':"<b>Il mecenatismo:</b> i signori delle corti finanziano letterati, scienziati e artisti per celebrare la propria grandezza e abbellire i palazzi.",
'leon':"<b>La figura di Leonardo da Vinci:</b> diventa il modello perfetto dell'intellettuale del XV secolo, essendo contemporaneamente artista, scienziato e inventore.",
'humanae':"<b>Le humanae litterae:</b> gli intellettuali si dedicano allo studio delle discipline classiche (letteratura, grammatica, retorica, storia, filosofia) incentrate sull'uomo e sulla natura.",
'pico':"<b>L'uomo al centro del mondo:</b> il filosofo Pico della Mirandola, nell'opera <i>Discorso sulla dignità dell'uomo</i>, teorizza che Dio ha dato all'essere umano il libero arbitrio per autodeterminarsi.",
'artef':"<b>«Artefice del proprio destino»:</b> l'individuo non è più schiavo del fato, ma è l'unico responsabile della propria crescita spirituale o della propria degradazione.",
'fonti':"<b>Ritorno alle fonti:</b> gli umanisti rifiutano le interpretazioni medievali dei testi antichi, spesso alterate dai copisti religiosi per conciliarle con il cristianesimo.",
'filol':"<b>Nascita della Filologia:</b> Francesco Petrarca, Coluccio Salutati e Poggio Bracciolini setacciano le biblioteche dei monasteri alla ricerca dei manoscritti originali di Cicerone, Lucrezio e Plauto.",
'valla':"<b>Lorenzo Valla:</b> applica il metodo filologico al testo della Donazione di Costantino, dimostrando che si trattava di un falso storico creato secoli dopo per giustificare il potere temporale della Chiesa.",
'rinasc':"<b>Il Rinascimento:</b> movimento del XV e XVI secolo che segna il culmine dell'Umanesimo, caratterizzato dalla laicizzazione della cultura e da un rinnovamento totale del sapere.",
'artista':"<b>Nuovo ruolo dell'artista:</b> l'artista non è più un semplice artigiano manuale, ma un intellettuale riconosciuto per il suo talento eccezionale (ad esempio Botticelli, Michelangelo, Brunelleschi).",
'prosp':"<b>La prospettiva:</b> introduzione di regole matematiche e geometriche nel disegno per rappresentare la tridimensionalità della realtà (ad esempio la <i>Scuola di Atene</i> di Raffaello).",
'citta':"<b>Le «città ideali»:</b> gli architetti riprogettano gli spazi urbani secondo criteri di ordine, simmetria e funzionalità per le attività umane (ad esempio la città di Pienza).",
'coper':"<b>La rivoluzione scientifica:</b> Niccolò Copernico scardina il modello geocentrico a favore di quello eliocentrico (la Terra ruota intorno al Sole).",
'vesal':"<b>La rivoluzione scientifica:</b> Andrea Vesalio introduce l'osservazione diretta del corpo umano attraverso la dissezione dei cadaveri per lo studio dell'anatomia.",
'machia':"<b>Niccolò Machiavelli:</b> fonda il pensiero politico moderno con l'opera <i>Il Principe</i> (1513), slegando la politica dalla morale religiosa e basandola solo sull'interesse dello Stato.",
'centri':"<b>I centri del sapere:</b> la cultura circola attraverso le università, le corti signorili (come quella di Lorenzo il Magnifico) e le neonate accademie.",
'caratt':"<b>I caratteri mobili (1455):</b> l'invenzione di Johann Gutenberg permette di stampare migliaia di copie in tempi ridotti e a costi contenuti.",
'mercato':"<b>Il mercato del libro:</b> nascono le stamperie (Venezia diventa una capitale editoriale grazie ad Aldo Manuzio) e si diffondono formati tascabili più economici, favorendo la lettura individuale.",
'donnecult':"<b>Donne e cultura:</b> nonostante i pregiudizi di genere, figure come la letterata Isotta Nogarola e la pittrice Sofonisba Anguissola riescono a ottenere un riconoscimento culturale.",
'donnepot':"<b>Donne e potere:</b> nelle Corti italiane, alcune nobildonne trovano spazi di emancipazione politica e artistica, come Isabella d'Este a Mantova.",
'inferior':"<b>Una condizione di inferiorità:</b> per la stragrande maggioranza della popolazione femminile non ricca, la realtà rimane segnata da sottomissione, assenza di diritti economici e violenze domestiche.",
}
# Slide del docente: (id, titolo, [chiavi card], [(istante_sorgente_accensione) per card], parole chiave)
# istanti = secondi sulla registrazione originale in cui il docente comincia la frase di quella card
SL={
's2a':("Una nuova visione del mondo",['crisi','tradiz'],[58.6,149.7],["crisi del Trecento","fiducia","uomo al centro"]),
's2b':("Una nuova visione del mondo",['medioevo','orizz'],[163.4,244.7],["Medioevo","età di mezzo","orizzonti"]),
's3a':("L'origine in Italia e il mecenatismo",['laica'],[257.7],["cultura laica","borghesia mercantile","Italia"]),
's4a':("L'Umanesimo e la centralità dell'uomo",['humanae','pico'],[300.6,356.9],["humanae litterae","Pico della Mirandola","libero arbitrio"]),
's3b':("L'origine in Italia e il mecenatismo",['leon','lodi'],[366.4,370.3],["Leonardo da Vinci","pace di Lodi"]),
's3c':("L'origine in Italia e il mecenatismo",['mecen'],[378.6],["mecenatismo","signorie","Firenze"]),
's4b':("L'Umanesimo e la centralità dell'uomo",['pico','artef'],[396.2,422.8],["Pico della Mirandola","artefice del proprio destino"]),
's5':("La riscoperta dei Classici e la Filologia",['fonti','filol','valla'],[485.1,559.6,634.6],["filologia","Petrarca","Lorenzo Valla"]),
's6':("Il Rinascimento artistico e culturale",['rinasc','artista','prosp'],[780.0,837.2,878.9],["Rinascimento","artista","prospettiva"]),
's7a':("Nuova urbanistica e Scienze",['citta','coper'],[901.1,988.1],["città ideali","Pienza","Copernico"]),
's7b':("Nuova urbanistica e Scienze",['vesal','machia'],[1077.8,1112.6],["Vesalio","Machiavelli","Il Principe"]),
's8':("La diffusione della cultura e la stampa",['centri','caratt','mercato'],[1161.9,1214.4,1269.0],["corti e accademie","Gutenberg","Aldo Manuzio"]),
's9':("Donne di cultura e di potere nel Rinascimento",['donnecult','donnepot','inferior'],[1368.7,1405.3,1432.7],["Isotta Nogarola","Sofonisba Anguissola","Isabella d'Este"]),
}

# ---- pezzi del docente: (nome, argomento, [(slide_id, da, a)]) ; i tempi dei tagli sono in sorgente.
# Un pezzo = intervallo [a,b] della registrazione, tagliato a frase intera; i riempitivi in DROP sono tolti.
PEZZI=[
 ('P0',0,0.8,19.8,[('cover',0.8,19.8)]),
 ('P1a',1,29.1,257.1,[('s2a',29.1,163.4),('s2b',163.4,257.1)]),
 ('P1b',1,257.7,295.1,[('s3a',257.7,295.1)]),
 ('P2a',2,296.4,483.6,[('s4a',296.4,363.8),('s3b',363.8,378.6),('s3c',378.6,395.2),('s4b',395.2,483.6)]),
 ('P2b',2,485.1,771.5,[('s5',485.1,771.5)]),
 ('P3a',3,772.1,900.4,[('s6',772.1,900.4)]),
 ('P3b',3,901.1,1156.3,[('s7a',901.1,1077.8),('s7b',1077.8,1156.3)]),
 ('P4a',4,1158.0,1356.1,[('s8',1158.0,1356.1)]),
 ('P4b',4,1358.4,1525.8,[('s9',1358.4,1525.8)]),
]
# segmenti-riempitivo da togliere (inizio del segmento in trascrizione): incespicamenti, ripetizioni, rumori
DROP=[26.2,27.9,57.2,295.7,308.7,490.8,576.9,626.4,1156.8,1356.9]
