# -*- coding: utf-8 -*-
MATERIA='Psicologia'
TITOLO='Il metodo di studio'
BAND1='Giorgio Mazzotti'; BAND2='Prof. di Psicologia'
ARG=[ # n, titolo argomento, parole chiave
 (1,'Il metodo di studio e la metacognizione',['Metodo di studio','Metacognizione','Cartesio','Jerome Bruner','Rappresentazione']),
 (2,'Lo stile cognitivo',['Stile cognitivo','Dipendente / indipendente','Globale / analitico','Visuale / verbale','Convergente / divergente']),
 (3,'Organizzare il tempo e facilitare lo studio',['Apprendimento distribuito','Obiettivi','Monitoraggio','Appunti','Mappe concettuali']),
 (4,'Il supporto della tecnologia e della rete',['Risorse digitali','Motori di ricerca','Fake news','Fonti','Errori']),
]
# schermate: id -> (argomento, titolo slide, lead, [(etichetta, testo)])
SCR={
 'cover':(0,'IL METODO DI STUDIO',None,[]),
 's2a':(1,'Introduzione al metodo di studio',None,[
   ('Definizione','saper applicare strategie mirate per ottenere un apprendimento efficace e duraturo.'),
   ('Origine del termine','dal greco <i>méthodos</i>, indica "la strada migliore" o il percorso per svolgere un\'attività e ottimizzare l\'apprendimento.'),
   ('Il pensiero di Cartesio','il metodo è la capacità di guidare correttamente l\'intelligenza per distinguere il vero dal falso.')]),
 's2b':(1,'Introduzione al metodo di studio',None,[
   ('Metacognizione','essere consapevoli delle proprie operazioni mentali durante lo studio per scegliere il metodo più adatto alle proprie inclinazioni.'),
   ('Origine del termine','dal greco <i>méthodos</i>, indica "la strada migliore" o il percorso per svolgere un\'attività e ottimizzare l\'apprendimento.'),
   ('Il pensiero di Cartesio','il metodo è la capacità di guidare correttamente l\'intelligenza per distinguere il vero dal falso.')]),
 's3a':(1,'Le principali teorie – Jerome Bruner','<b>Rappresentazione dei concetti</b>: secondo Bruner, la mente umana rappresenta i concetti attraverso tre diverse modalità che si sviluppano nel tempo:',[
   ('Rappresentazione operativa','tipica dei bambini piccoli, legata all\'azione e alla manipolazione concreta (es. sbucciare la frutta).'),
   ('Rappresentazione iconica','legata alle immagini, alla percezione visiva e ai disegni.'),
   ('Rappresentazione simbolica','basata sul linguaggio, sui simboli astratti e sulle parole.')]),
 's4':(2,'Lo stile cognitivo',None,[
   ('Definizione','è la tendenza costante e stabile di una persona a utilizzare una determinata tipologia di strategie per elaborare le informazioni.'),
   ('Caratteristica','fa parte della personalità dello studente e non dipende dalla natura del compito.'),
   ('Il ruolo dei docenti','gli insegnanti devono conoscere gli stili degli alunni per offrire strategie didattiche alternative e flessibili.')]),
 's5a':(2,'I diversi tipi di stile cognitivo',None,[
   ('Dipendente / Indipendente dal campo','il primo si fa influenzare dal contesto; il secondo isola i singoli elementi in modo autonomo.'),
   ('Globale / Analitico','chi ha uno stile globale si focalizza sull\'insieme; chi ha uno stile analitico si concentra sui singoli dettagli.')]),
 's5b':(2,'I diversi tipi di stile cognitivo',None,[
   ('Visuale / Verbale','preferenza per immagini e schemi oppure per le parole e la lettura.'),
   ('Impulsivo / Riflessivo','decisioni rapide ma con più errori nel primo caso; tempi più lunghi e maggiore precisione nel secondo.')]),
 's5c':(2,'I diversi tipi di stile cognitivo',None,[
   ('Sistematico / Intuitivo','esame dettagliato di una variabile alla volta contro un\'ipotesi globale da confermare o smentire.'),
   ('Convergente / Divergente','pensiero logico e lineare per trovare un\'unica soluzione o pensiero creativo per trovare risposte originali.')]),
 's6':(3,'Organizzazione del tempo e obiettivi',None,[
   ('Apprendimento distribuito','è più efficace studiare poco ogni giorno con pause frequenti (es. 15 minuti di pausa ogni ora) rispetto allo studio massivo e concentrato in un unico giorno.'),
   ('Pianificare gli obiettivi','stabilire traguardi realistici e quantificabili, procedendo per piccole tappe (es. programmare il numero di pagine da studiare).'),
   ('Monitoraggio','registrare periodicamente i progressi compiuti per verificare il raggiungimento degli obiettivi.')]),
 's7a':(3,'Tecniche per facilitare lo studio',None,[
   ('Prendere appunti','non è una ricezione passiva, ma un esercizio di riscrittura, selezione e sintesi personale dei concetti spiegati in classe.'),
   ('Organizzatori anticipati','brevi schemi o riassunti presenti all\'inizio dei capitoli nei libri di testo per stimolare la curiosità e attivare le conoscenze.')]),
 's7b':(3,'Tecniche per facilitare lo studio',None,[
   ('Riassunti','esercizi utili a migliorare la scrittura, a cercare i termini adatti e a facilitare la memorizzazione.'),
   ('Mappe concettuali','strumenti compensativi ideati da Joseph Novak per rappresentare graficamente le relazioni e i collegamenti tra i diversi concetti.')]),
 's8':(4,'Il supporto della tecnologia e della rete',None,[
   ('Risorse digitali','libri elettronici, dizionari online e piattaforme di condivisione integrano e arricchiscono lo studio.'),
   ('I motori di ricerca','funzionano in modo meccanico tramite parole chiave; è consigliabile inserire poche parole ben selezionate anziché frasi troppo lunghe.'),
   ('Attenzione alle fake news','è fondamentale valutare criticamente la qualità delle informazioni online, distinguendo i contributi validi da quelli scadenti o falsi.')]),
 's9a':(4,'Principi per una ricerca online sicura',None,[
   ('Vagliare le informazioni','considerare i dati del web con occhio critico, ricordando che la Rete non coincide necessariamente con la realtà oggettiva.'),
   ('Vagliare le fonti','affidarsi a siti istituzionali o competenti (es. corsi universitari o materiali dei docenti).')]),
 's9b':(4,'Principi per una ricerca online sicura',None,[
   ('Confrontare le fonti','verificare se più siti concordano sulla stessa notizia per assicurarne la veridicità.'),
   ('Attenzione agli errori','prestare attenzione all\'ortografia dei testi online per evitare di assimilare refusi o informazioni errate.')]),
 'r1':(0,'In sintesi',None,[('','Introduzione al metodo di studio'),('','Le principali teorie – Jerome Bruner'),('','Lo stile cognitivo')]),
 'r2':(0,'In sintesi',None,[('','I diversi tipi di stile cognitivo'),('','Organizzazione del tempo e obiettivi'),('','Tecniche per facilitare lo studio')]),
 'r3':(0,'In sintesi',None,[('','Il supporto della tecnologia e della rete')]),
}
# per ogni pezzo: lista di (schermata, [(t_orig, carta_accesa)]) ; l'ultimo valore = fino alla fine della schermata
# la schermata dura fino all'inizio della successiva (fine pezzo per l'ultima)
PEZZI={
 'intro':[('cover',[(0,-1)])],
 't1':[('s2a',[(72.08,-1),(83.9,0),(127.0,1),(151.1,2),(224.3,0)]),
       ('s2b',[(232.4,0),(241.4,1),(249.2,2),(261.2,0)]),
       ('s3a',[(354.0,-1),(404.0,0),(426.0,1),(448.0,2)]),
       ('s3a',[(484.0,0),(505.0,1),(558.0,2)])],
 't2a':[('s4',[(605.36,-1),(611.3,0)]),
        ('s5a',[(644.0,-1),(647.0,0),(676.0,1)]),
        ('s5b',[(711.0,0),(729.0,1)]),
        ('s5c',[(744.0,1)])],
 't2b':[('s4',[(835.22,-1),(837.0,0),(851.0,1),(869.0,2)]),
        ('s5a',[(880.5,0),(956.0,1)]),
        ('s5b',[(977.0,0),(1018.0,1)]),
        ('s5c',[(1044.0,0),(1083.0,1)])],
 't3a':[('s6',[(764.5,-1),(771.5,0),(816.2,1)])],
 't3b':[('s6',[(1099.18,-1),(1105.0,0),(1136.9,1),(1146.2,2)]),
        ('s7a',[(1152.0,-1),(1193.0,0),(1215.0,1)]),
        ('s7b',[(1248.5,0),(1255.0,1)])],
 't4':[('s8',[(1289.23,-1),(1292.0,0),(1305.0,1),(1318.0,2)]),
       ('s9a',[(1374.7,0),(1383.0,1)]),
       ('s9b',[(1439.5,0),(1443.0,1)])],
 'end':[('r1',[(1505.62,-1),(1510.0,0),(1514.0,1),(1518.0,2)]),
        ('r2',[(1521.0,0),(1525.0,1),(1535.3,2)]),
        ('r3',[(1562.4,0)])],
}
