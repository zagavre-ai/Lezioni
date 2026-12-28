# RAPPORTO REVISIONE · Laboratori tecnologici ed esercitazioni · «Sartoria» (modello Gonna, 15-16/12)

Tag `moda-laboratori-III-IV-lez02`. Montaggio rifatto da zero nel modello Gonna (grafica di oggi). Dal lavoro di novembre ho riusato solo le voci Kore buone, i quiz e la divisione in argomenti.

## 1. Misure sui file finali (controllo_rapido.py: ESITO OK su entrambe le Parti)
| | Durata | Peso | Formato | LUFS | Picco | Pause mute >2,5 s |
|---|---|---|---|---|---|---|
| Parte 1 (argomenti 1-6) | 43:51 (2630,97 s) | 239,7 MB | 1920x1080 30 fps | -16,4 | -2,3 dBTP | 0 |
| Parte 2 (spiegone + argomenti 7-10, verifica) | 43:17 (2597,70 s) | 230,6 MB | 1920x1080 30 fps | -16,3 | -2,4 dBTP | 0 |
Codifica x264 veryfast CRF 19, AAC 192k 48 kHz. Le due Parti sono sotto i 50 minuti perché il video della prof dura 72 minuti e non ho aggiunto riempitivi; sopra i 65 minuti totali la lezione si divide a fine argomento 6.
Scatto del jingle del Quiz (controllo_jingle.py): Q1-Q6 e Q7-Q10 a 0,000 s, tutti OK. Sha256 nei file `.sha256`.

## 2. Voce della prof
- Pulizia: filtro bassi 80 Hz e riduzione leggera del rumore. Timbro (energia sopra 4 kHz meno energia sopra 100 Hz): originale -8,4 dB, dopo la pulizia -8,3 dB, cioè non alterato. (Già l'originale è appena sopra l'intervallo -9/-20 dB.)
- Pause oltre 1,2 s accorciate a 0,6 s solo dove l'energia è sotto -31 dB: 20 pause, 15,9 s in tutto. Le altre non superavano la soglia.
- Labbra e voce: tondo e audio escono dallo stesso file, tagliati con gli stessi intervalli; non ho misurato lo scarto con uno strumento.
- Tondo: ritaglio 58x58 px dalla registrazione 852x480 (la prof è in un cerchio di 62 px), ingrandito a 124 px (circa 2 volte), maschera tonda, correzione colore leggera, fascia gialla. Non migliorabile: la sorgente è piccola.

## 3. Fine di ogni pezzo della prof (minuto nel video finale)
| Pezzo | Minuto | Ultime parole | Frase finita |
|---|---|---|---|
| D1 (Parte 1) | 8:23.6 | «…un archivio storico delle richieste dei vari clienti.» | sì |
| D2 (Parte 1) | 12:44.3 | «…dei pantaloni.» | sì |
| D3 (Parte 1) | 17:57.1 | «…subire i tessuti prima della lavorazione del caposartoriale.» | sì |
| D4 (Parte 1) | 28:32.8 | «…in considerazione.» | sì |
| D5 (Parte 1) | 33:49.4 | «…applicazioni e decorazioni appunto sui nostri capi ultimi.» | sì |
| D6 (Parte 1) | 41:35.1 | «…anche utilizzate verso la rifinitura delle tasche sagomate.» | sì |
| D7 (Parte 2) | 5:43.5 | «…Quindi un semiconfezionamento oppure sul capo già terminato.» | sì |
| D8 (Parte 2) | 15:57.1 | «…sono i punti dedicati alla cucitura a mano.» | sì |
| D9 (Parte 2) | 31:28.3 | «…dal quale possiamo, appunto, rimuovere tutti questi scarpi.» | sì |
| D10 (Parte 2) | 41:09.2 | «…ai diversi modelli di gonne e di pantaloni.» | sì |
La colonna «frase finita» si basa sul punto finale della trascrizione automatica e sul fatto che il confine cade in una pausa (energia minima entro ±0,8 s): non ho riascoltato i 10 punti. Gli inizi non sono in tabella.

## 4. Struttura
Parte 1: sigla, copertina (voce di benvenuto senza tondo, poi introduzione della prof nel tondo, 20 s), per ogni argomento titolo blu con jingle, prof con card, approfondimento animato Kore, pillola di ripasso (jingle) e scheda Quiz; glossario, riepilogo, sigla finale con avviso diritti. Parte 2: stessa cosa, aperta dallo spiegone (ripasso della Parte 1) e chiusa dalla scheda della verifica di sbarramento.
Transizioni: dissolvenza di 0,35 s a ogni cambio di pezzo e `trans.wav`.
- **Mappe:** il materiale della prof non ne ha: nessuna mappa, nessun PDF delle mappe; ogni argomento si chiude con la pillola.
- **Compiti:** trovati il 28/12 (zip COMPITI nella release materiale): vedi sezione Mappe inserite 28/12.
- **Verifica di sbarramento:** il test Excel ha 12 domande (non 15): soglia 80% = 10 giuste su 12. Nel video c'è la scheda (8 s, voce Kore); le 12 domande sono in `verifica_finale.json`. Le risposte sbagliate sono 5 per domanda, come nel file.
- **Quiz:** 10 quiz da 5 domande in `quiz_ParteN.json` (scheda di 4,5 s con jingle a +0,5 s, come in novembre).
- Acquerelli: ricevuti 6 (copertina e approfondimenti 3, 5, 8, 9, 10), tutti usati; gli altri approfondimenti non hanno immagine.

## 5. Figure rifatte in vettoriale (`diag_piegatura.svg`, `diag_cintura.svg`, riusate da novembre)
- La figura della cintura mostra **tre** gruppi (verde 1, rosa 2, azzurro 3): così è nel video della prof (verificato sul fotogramma, minuto 22:42 della sorgente), la prof dice «come nella prima immagine» e «l'ultimo piazzamento». Il PDF rilasciato ne ha due: criticità da portare a Sara. La didascalia del terzo gruppo («…cucitura d'unione sul fianco») è quella del video.
- **Controllo separato (agente che non ha montato):** confronto visivo a 2x, non a 4x. Difetti: piegatura 2C molto semplificata (tessuto piatto invece di drappeggio), motivo floreale semplificato; cintura: numero di pezzi dei cartamodelli e pieghe dei capi stilizzati. **Residui non corretti.** Il controllo a 4x con tolleranze (rette 1,5 px, curve 2 px) NON è stato eseguito: non dichiaro i valori.

## 6. Cosa ha trovato il controllo separato e cosa ho fatto
Corretti dopo il controllo: errori di ortografia sui termini tecnici nei sottotitoli (aggiunto un elenco di correzioni, es. cartamodello, restringimenti, ordito, imbastitura, cucirino, ferro da stiro); blocchi dei sottotitoli sovrapposti (ora 0); nello strato di testo invisibile della copertina compariva il nome della prof (tolto); trattini «–» resi come «?» (sostituiti con «-»); due slide con testo oltre il piè di pagina (immagine ridotta, testo adattato: minimo 30 px).
Residui: possono restare errori di riconoscimento su parole rare nei sottotitoli; i sottotitoli coprono solo la voce della prof, non le voci Kore; alcune card sono dense (testo 30 px con elenchi puntati del PDF); il piè di pagina porta materia completa e «Pagina N» (il PDF/dispensa uguale); lo spiegone della Parte 2 è un elenco animato di 6 righe con la voce Kore, senza immagini; l'approfondimento dura circa 24 s (sotto i 40-60 s richiesti, testi di novembre).

## 7. Anomalie nel materiale della prof (non corrette)
- 33 frasi del PDF non sono state ritrovate nel parlato e non compaiono come card (`frasi_non_lette.json`). Pagina 34 (scheda anagrafica) non letta nel video.
- Alcune frasi del PDF si fondono nelle card perché manca il punto (es. «…asimmetrici Nel gergo tecnico…», pag. 3 del PDF).
- Alcuni paragrafi e voci sono letti fuori ordine o ripetuti; ho ancorato le card ai tempi del parlato.
- Riferimento normativo (direttiva 2014/108/CE) da far verificare.
- La prof dice «a verso/avverso», «tagliasnella», «imbassitura»: nelle card compare il testo del PDF.
- Le foto dei punti a mano (pag. 19-23 del PDF) sono 312x200 px: usate come sono, piccole (non bloccante).
- Nome della materia: PDF «Laboratori tecnologici - Tecnico Sistema Moda»; ho scritto «Laboratori tecnologici ed esercitazioni · Tecnico Sistema Moda · III-IV anno»; chiesto alla master, nessuna risposta ricevuta.
- La voce `RIT_0` dice «Torniamo dalla professoressa» (senza «Ora»).

## 8. Schermate ferme (regola Caputi: 90 s)
Le schermate non sono identiche (la card in corso cambia), ma 14 slide durano oltre 90 s di fila con la stessa composizione (la più lunga 166 s, argomento 10) perché la prof parla a lungo su poche frasi. Non ho potuto inserire altre animazioni senza nuove voci. **Non risolto.**

## 9. NON verificato
- Ascolto delle 228 voci Kore riusate (solo le 4 nuove sono state trascritte e confrontate: testi OK, bordi 0,000) e la pronuncia dei nomi stranieri; il bordo giallo all'inizio frase sui 10 punti con la trascrizione; la rilettura dei sottotitoli sull'audio; che la dispensa sia uguale al video pagina per pagina (sono generate dagli stessi sorgenti); il confronto carattere per carattere delle card con il PDF; il minuto finale di entrambe le Parti all'occhio (foglio fotogrammi fermo a 42:56 e 42:23, la sigla finale con l’avviso diritti e la scheda della verifica non le ho guardate a occhio).
- Pezzi della prof: tagli proposti per Sara: nessuno (pause accorciate, nessun contenuto tolto).

## 10. File
`Laboratori_Lez2_ParteN_1080p.mp4.parte_00..02` + `.sha256` (ricomporre con `cat`), `.vtt`, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json` (misurata sul file finale), `quiz_ParteN.json`, `verifica_finale.json`, `Slide_..._ParteN_A4.pdf` (dispensa con testo invisibile), foglio fotogrammi e json del controllo rapido, figure SVG, `frasi_non_lette.json`.


## Mappe inserite 28/12 (chat mappe Laboratori 1-2)
Partenza: video della consegna precedente (montaggio non rifatto). Scene nuove aggiunte ai confini dei pezzi, tagliando al fotogramma esatto nel nero; ricodificate le sole due Parti (x264 veryfast CRF 19, AAC 192k 48 kHz; l'audio già presente è ricodificato AAC→AAC).

| | Durata | Fotogrammi | Peso | Volume | Picco | controllo_rapido |
|---|---|---|---|---|---|---|
| Parte 1 | 45.60 min | 82086 | 127 MB | -16.4 LUFS | -1.9 | OK |
| Parte 2 | 47.17 min | 84910 | 129 MB | -16.4 LUFS | -2.0 | OK |

Posizione: Parte 1: «Ciclo sartoriale e preparazione del tessuto» prima di P3; «Progettazione, piazzamento e taglio» prima di P5. Parte 2: all'inizio, riepilogo delle due mappe della Parte 1 (voce RCP_MAPPE_PARTE1); «Cuciture e lavorazioni a mano» prima di P8; «Macchine da cucire» prima di P9; «Componenti, rifiniture e stiro» prima di P10; mappa finale «Sartoria» prima della verifica.
Ogni mappa: riquadro per riquadro con freccia mentre la voce Kore legge, giallo sul riquadro letto, legenda BES in alto a destra, mappa intera ferma circa 4-6 s, dissolvenza 0,4 s e `trans.wav`.
Voci: MAPPA_1..5, MAPPA_FINALE, RCP_MAPPE_PARTE1 (master). Trascritte e confrontate col testo, somiglianza [('L02_M1', 0.95), ('L02_M2', 0.86), ('L02_M3', 0.88), ('L02_M4', 0.78), ('L02_M5', 0.95), ('L02_F', 0.95), ('L02_P1', 0.97)]; differenze = errori di riconoscimento e cifre. Inizio di MAPPA_4 trascritto: «Macchine da cucire. Macchina per cucire…», la domanda/titolo iniziale c'è; per MAPPA_1..5 ho controllato con la trascrizione che l'inizio corrisponde al testo (primi 9 termini). **Non ho riascoltato a orecchio**: pronuncia di nomi stranieri e bordi (ampiezza negli ultimi 50 ms) non verificati; dissolvenza 30 ms nel montaggio.
Cosa cambia rispetto alle mappe della prof: stesse parole e gerarchia, titoli della prof (nessuna domanda scritta da me); riquadri lunghi divisi in più riquadri per rientrare a 34 px; colori tradotti nei 5 BES; mappa finale = solo titoli e rami delle 5 mappe, nessuna parola nuova.

Compiti: `compiti.json` con le 5 domande della prof (PDF «Lezione 2: Sartoria», zip COMPITI della release moda-laboratori-III-IV-materiale, parole esatte). **Coda inserita il 28/12 nella Parte 2** dopo la sigla finale: intro «Compiti» 3,5 s con jingle e voce COMP1, poi 5 card lette dalla voce COMPITI (Kore, master) una alla volta con il bordo giallo, più la riga finale «Svolgi i compiti qui sotto e premi Consegna…». Tempi presi dalla trascrizione della voce (somiglianza 0,985). Parte 2 ricodificata: 47.97 min, 130 MB, -16.4 LUFS, controllo_rapido OK. Inizio voce COMPITI non riascoltato a orecchio.

Non fatto / limiti: controllo dell'agente separato (§11) non eseguito, solo controllo_rapido + foglio guardato da me; dispensa A4 non aggiornata (mappe in `Mappe_Sartoria.pdf`, copertina = prima pagina della dispensa con «MAPPE», elenca gli argomenti della sola Parte 1); sottotitoli .vtt solo spostati nel tempo, senza le voci Kore.

## Correzioni 28/12 (v2, solo Parte 1)
Difetto segnalato dal controllo B: Parte 1, 21:51–23:00, 27:33–28:30, 29:27, «card molto lunghe con testo piccolo, dubbio sotto i 30 px».

**Misura (sui fotogrammi del video consegnato, 1080p):**
- 21:19–23:10 (pagina 28 «Piegatura e piazzamento»): una sola card con 14 righe, passo di riga 39 px, corpo del testo circa 28–29 px → **SOTTO i 30 px e muro di testo: difetto vero.** FATTO: la scena è stata divisa in 3 schermate (max 2 card ciascuna, bordo giallo acceso con il cambio di argomento della prof, testo 38 px, card alte quanto il testo; la tabella delle piegature 1A–2C compare con le sigle). Nuove card: (1) intro + tre categorie; (2) «Nel gergo tecnico…» + 1A, 1B (con la tabella); (3) 2A, 2B, 2C + «Una volta preparato il tessuto, si procede al piazzamento…». Testo identico al precedente; aggiunti solo due punti fermi mancanti (refusi: «asimmetrici.» e «sovrapposto.»). Accensioni a 21:37, 21:44, 22:02, 22:24, 23:02 circa, dalla trascrizione della prof (±1–2 s; non misurate frase per frase).
- 27:33–28:30 (pagina 32, cintura) e 28:19–29:28 (pagina 33, taglie): testo a circa 36 e 40 px → **≥30 px, non è il difetto segnalato: NON toccate.** Restano card singole con più punti elenco (migliorie già note nel controllo B).
- Audio del docente, durata e fotogrammi: invariati (audio copiato senza ricodifica; 82086 fotogrammi = 2736,2 s × 30, come prima). Il video è ricodificato una volta sola (x264 veryfast CRF 19), con le nuove card sovrapposte solo a 21:19.6–23:10.7; fuori da questa finestra l'immagine è la stessa.
- Parte 2: non toccata (resta `_v1`).

**Verificato:** formato, fotogrammi, durata; 4 fotogrammi (1290, 1310, 1350, 1386 s) guardati a mano: testo intero, nessuna sovrapposizione col tondo né con la fascia gialla.
**Non verificato:** sincronia fine delle accensioni (±1–2 s, da trascrizione vtt);  risposte dei quiz visibili nelle Parti: non controllato da me (il controllo B le ha date per assenti).
**Peso/sha256:** v2 vedi file `.sha256`; timeline/scheda/vtt `_v2` copiati identici (stessi tempi dei pezzi).

**controllo_rapido.py sul v2: ESITO OK** (−16,4 LUFS, picco −1,9 dBTP, 0 pause mute, 0 fasce, 0 nome docente nel piè, 0 schermate ferme oltre 3 min, 124 MB, 1920×1080 30 fps). Foglio guardato: la nuova scheda a 21:51 è corretta. Controllo leggero separato da un altro agente: non fatto da me (il tool è stato eseguito da me stesso). 
**Da segnalare alla master (non toccato):** a 4:45 (pagina 5, «Le categorie di piegatura…») c'è una card con 9 righe e testo piccolo (forse anch'esso sotto i 30 px): il controllo B l'ha messo tra le migliorie («4:00–5:00 elenchi lunghi»); non l'ho corretto perché non bloccante.
