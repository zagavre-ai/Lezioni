# RAPPORTO DI REVISIONE · Scienze umane · «LO SGUARDO ANTROPOLOGICO SU PARENTELA, FAMIGLIA, GENERE»

Tag `scienze-umane-III-V-lez05` · una sola Parte · file `Scienze_umane_Lez5_Parte1_1080p.mp4` (a pezzi da 90 MB, sha256 nel file `.sha256`; si ricompone con `cat *.parte_* > video.mp4`).

## Misure (sul video finale)
| Controllo | Esito |
|---|---|
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 48 kHz ~189 kb/s |
| Durata / fotogrammi | 2585,13 s (43,09 min) · 77.554 fotogrammi = durata × 30 ✔ |
| Peso | 272 MB (< 400) |
| Volume | −16,1 LUFS · picco −1,4 dBTP (controllo rapido) |
| Pause mute oltre 2,5 s | nessuna (controllo rapido) |
| Schermate identiche oltre 3 min | nessuna (controllo rapido) |
| Nome del docente nel piè di pagina | nessuno; piè di pagina solo «SCIENZE UMANE» e «Pagina N» |
| Schede con fasce | nessuna |
| Titolo in copertina | 5/5 parole lette dall'OCR |
| `controllo_rapido.py` | **ESITO OK** (json e foglio dei 24 fotogrammi allegati, foglio guardato) |
| Scatto jingle quiz | +0,502 s dall'inizio della scheda per tutti e 4 i quiz (atteso +0,500; scarto 2 ms, misurato per correlazione) |
| Timbro del docente (>4 kHz rispetto a >100 Hz) | D1 −14,7 · D2 −18,9 · D3 −17,3 · D4 −18,6 dB; originale −15,4 dB. Tutti tra −9 e −20 ✔ |
| Pause del docente | nella sorgente non ce ne sono oltre 2,2 s: nessun accorciamento |

## Tagli del docente (nessuno a metà frase)
Tabella in `tabella_tagli.md` (fine di ogni pezzo, ultime parole, frase finita). Ogni pezzo ha 0,55 s prima e 0,45 s dopo la voce; ho controllato l'energia dell'audio sulle fini: la voce è finita prima del taglio. Ultima frase del video del docente: «…per comprendere come l'umanità si differenzi sul pianeta Terra».
- **Taglio proposto, decide Sara:** tolta una sola frase, dal minuto 20,9 al 31,3 della registrazione («Adesso io passo alle slide generali e mi sposto un po' più a destra… Dunque,»), perché parla di sé e della webcam. Le parole del docente non sono state toccate altrove.
- Introduzione del docente sopra la copertina: 19 s (limite 3 min).

## Struttura
Sigla (15 s) → copertina con voce di benvenuto (nessun riquadro del docente) → introduzione → 4 argomenti, ciascuno con titolo + jingle, docente con slide, approfondimento animato, mappe, pillola, quiz da 5 domande → glossario → ripasso finale → mappa finale → verifica di sbarramento (10 domande dal test Excel del docente, soglia 80%) → sigla finale con avviso diritti → intro «Compiti» → compiti letti dalla voce Kore.
Argomenti: 1 La parentela (mappe 1 e 2) · 2 Le forme della discendenza (**nessuna mappa del docente: chiude con la pillola**) · 3 Il matrimonio (mappa 3) · 4 Il genere (mappa 4).

## Scelte da far ricontrollare alla master
1. **Colori BES delle mappe** (scelta mia): pesca = concetto centrale; celeste = definizioni; paglierino = parole chiave; lilla = scopi e conseguenze; menta = sottotipi. Legenda in alto a destra in ogni mappa.
2. **Mappa finale**: il docente non ne ha fatta una unica; è composta con i titoli (domande) delle sue quattro mappe.
3. **I 20 quiz di argomento** (5 per argomento) sono scritti da me dal solo materiale del docente: da approvare (`quiz_argomenti.json`).
4. **Verifica di sbarramento**: 10 domande dall'xlsx del docente (`verifica_finale.json`). Refuso corretto: «Como un'istituzione» → «Come un'istituzione».
5. **Compiti**: il punto 4 del PDF del docente è troncato («…e analizza infine l'evoluzione storica»). Riportato com'è, senza completarlo.
6. **Dispensa A4** (16 pagine, testo invisibile) e **PDF mappe** (6 pagine, copertina con «MAPPE»): la copertina della dispensa ha, oltre a materia e titolo, l'elenco degli argomenti. I fotogrammi del docente nelle pagine sono presi a tempi approssimati.

## Anomalie nel materiale del docente
- Nomi propri che la trascrizione automatica del suo parlato scrive male (corretti nelle nostre slide e nei sottotitoli): Yakö, Kalahari, Arapesh, Mundugumor, Ciambuli, Trobriand, Nuer, hijra, Lévi-Strauss, Bronisław Malinowski.
- Nel materiale compare «Claude Lewishaus» senza altra attribuzione: nelle nostre slide e nei sottotitoli è scritto «Claude Lévi-Strauss»; da ricontrollare.
- I Nuer sono collocati «del Sudan» nel materiale: riportato come lo dice il docente.
- Sorgente video piccola (webcam 246×138): il riquadro 4:3 è un po' morbido.

## Voci Kore (18)
Controllate dalla master (`controllo_voci.json`) e da me con trascrizione automatica: somiglianza 0,95–1,0 con i testi. **Non le ho ascoltate.** Da far ascoltare: nomi stranieri (Yakö, Kalahari, Bronisław Malinowski, Trobriand, Nuer, hijra, Mundugumor, Arapesh, Lévi-Strauss) e le frasi che la trascrizione non ha trovato (AP3 «secondo la teoria», AP4 «i tratti», COMPITI «tre» e «patrilinea/matrilinea»). VERIFICA a 0,81 solo perché la trascrizione scrive «10» e «80» in cifre.

## Immagini
Nessuna immagine esterna usata: solo grafiche vettoriali nostre e fotogrammi del docente. Nessuna fonte da citare.

## Sottotitoli `.vtt`
Fatti sul video finale con trascrizione automatica, poi corretti a mano sui termini. Restano possibili errori di ASR su frasi correnti (parole del docente non perfette): **non rivisti riga per riga**. Spenti all'avvio.

## Difetti trovati e corretti prima di consegnare
- Le slide del docente non avanzavano (restavano sulla prima): ricostruiti INTRO e A1–A4.
- Mappe senza voce: audio collegato, più un jingle nella pausa finale (niente pause mute oltre 2,5 s).
- Schede quiz accorciate da 5,6 a 4,6 s (pausa muta di 2,9 s).
- Picco audio −0,8 dBTP → −1,4 dBTP.

## NON verificato
- Voci Kore non ascoltate; sottotitoli non riletti per intero.
- Sincronia labbra-voce misurata solo per costruzione (stesso audio e video sorgente tagliati insieme, nessuno scarto introdotto); non ho rifatto la misura con strumento.
- Controllo di somiglianza dei bordi (ultimi 50 ms) fatto dalla master sulle voci, non da me sul mix.
- Sullo stato «già visto» e sull'ortografia di tutte le slide: controllo visivo sul solo foglio dei 24 fotogrammi.
- Il controllo del §11 da parte di un agente separato è indicato qui sotto.

## Controllo separato (§11, agente leggero su foglio, json e file)
Controllato: sha256 dei pezzi (OK), json di controllo, foglio dei 24 fotogrammi, timeline, scheda, quiz (4×5), verifica (10), compiti, VTT (valido, termini stranieri), copertine e piè di pagina dei due PDF, nessun nome del docente nelle voci.
Difetti segnalati e cosa ne ho fatto:
- VTT: «tabo»→«tabù», «Su lo sguardo»→«Lo sguardo», «il ru il gruppo» corretti. Altri errori di trascrizione possono restare.
- Tabella tagli: refusi tolti.
- «E il matrimonio…» a 8:04: è una congiunzione, nel testo della voce; non è un refuso. Lasciato.
- Compito 4 troncato nel PDF del docente: dichiarato sopra, decide la master.
- Copertina dispensa e PDF mappe con elenco argomenti: deviazione dichiarata da §9; la master decide se toglierlo.
- Numeri di pagina della dispensa: sono quelli delle slide del docente, quindi nel video non sono sempre crescenti (le slide tornano indietro).
- Scena «Il matrimonio come scambio» a 29:37: campionata a inizio animazione.
Non visti dall'agente: mappe nel video, glossario, verifica, sigla finale, intro Compiti, audio. Li ho guardati io solo sul foglio di anteprima prima del montaggio; testo dei compiti a 42:11 non misurato in pixel.
