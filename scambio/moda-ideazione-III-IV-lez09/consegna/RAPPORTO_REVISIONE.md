# RAPPORTO DI REVISIONE · Il costume alto medievale (Ideazione, progettazione e industrializzazione dei prodotti di moda)

Tag: `moda-ideazione-III-IV-lez09` · Prof.ssa Piera Caputi · una sola Parte, 54 min 25 s (3264,5 s).
File: `Ideazione_Lez09_Parte1_1080p.mp4` (1920×1080, 30 fps, 97 935 fotogrammi = durata × 30, x264 veryfast CRF 19, AAC 192k 48 kHz, 215 MB, una sola codifica del video).

## Esito dei controlli
- `controllo_rapido.py`: **ESITO OK** (LUFS −16,8; picco −2,9 dBTP; nessuna pausa muta oltre 2,5 s; nessun nome del docente nel piè di pagina; nessuna scheda con fasce; nessuna schermata ferma oltre 3 min; titolo in copertina 3/3). Json e foglio dei fotogrammi sono in consegna; il foglio è stato guardato.
- Scatto del jingle `quiz.wav` (controllo_jingle): Q1–Q6 scarto **+0,005 s** (OK, entro 0,05 s).
- Timbro (acuti sopra 4 kHz meno volume sopra 100 Hz, sulle parti della prof): originale −9,6 dB, finale **−11,2 dB** (limite −9…−20: OK).
- Sincronia labbra/voce: i pezzi sono tagliati dallo stesso originale per audio e video; lo scarto misurato sull'inviluppo dell'audio contro l'originale è **0,03 s** in tutti i 9 pezzi (risoluzione della misura 0,01 s; include il ritardo del codificatore AAC). Il movimento delle labbra non è stato misurato su immagini.
- Nessun fermo immagine della prof: il tondo è sempre video continuo.

## Tagli dei pezzi della prof (tabella richiesta dal §2.2)
Tagli solo in pause tra due frasi, 0,15 s prima della frase che segue; pause della prof oltre 1,2 s portate a 0,6 s (solo tra due frasi), oltre 2,5 s a 1,0 s. Nessun taglio proposto oltre le pause: **non ho tagliato parti del docente** (le proposte di taglio sono 0, decide Sara).

| Pezzo | Minuto nel video | Originale (s) | Prime parole | Ultime parole | Frase finita |
|---|---|---|---|---|---|
| DI (introduzione sulla copertina) | 0:32 | 0.9-14.4 | In questa lezione andremo a parlare della storia del costume | …e quella che è la dinastia ottoniana. | sì |
| D1 | 0:50 | 14.5-236.4 | Partiamo con quelle che erano le | …vanno a testimoniare proprio l'evoluzione del popolo longobardo. | sì |
| D2a | 6:06 | 236.4-636.1 | L'abbigliamento richiede una notevole praticità, ma | …quella che doveva essere la cavalcata. | sì |
| D2b | 13:29 | 636.5-721.6 | In realtà diciamo che la situazione | …trattata con quello che è il metallo stesso. | sì |
| D3a | 16:36 | 721.5-1056.8 | Per quanto riguarda i Carolingi, invece, | …aveva bisogno di dar modo allo sfarzo nobile. | sì |
| D3b | 23:04 | 1056.9-1312.2 | Per quanto riguarda la popolazione franca | …per impreziosi appunto il tessuto stesso. | sì |
| D4 | 29:01 | 1312.2-1593.3 | Per quanto riguarda invece il soldato | …l'abbigliamento tipico appunto dell'epoca. | sì |
| D5a | 36:02 | 1595.2-1879.2 | Per quanto riguarda il momento in | …essere riservate solo ed esclusivamente alla Corte bizantina. | sì |
| D5b | 41:32 | 1879.4-2073.1 | Per quanto riguarda invece la nostra | …dove abbiamo parlato di vesti molto più ricche. | sì |
| D6 | 46:32 | 2073.2-2186.0 | Queste influenze possiamo riscontrarle innanzitutto analizzando | …vita a un nuovo mondo del fashion design. | sì |

Nota sul taglio D5b/D6 (minuto 41:56 circa): tra le due frasi la pausa originale è di circa 0,5 s; il taglio cade in mezzo alla pausa; nella finestra del taglio il segnale è a circa −12 dB sotto la voce (coda/respiro), non silenzio assoluto. Entrambe le frasi sono intere.

## Struttura (una sola Parte, 54 min)
Sigla · copertina con voce Kore (senza riquadro della prof) · introduzione della prof sulla copertina (13,5 s) · sei argomenti (titolo con jingle → prof con slide → approfondimento animato Kore → mappa → pillola → quiz da 5 domande) · glossario (12 termini) · ripasso finale · mappa finale · scheda della verifica di sbarramento · sigla finale con avviso dei diritti · intro «Compiti» · compiti letti dalla voce Kore.
- Argomento 1 (I Longobardi in Italia): la prof non ha fatto una mappa → si chiude con la pillola (regola §6).
- Cinque mappe (argomenti 2–6) più la mappa finale della lezione.
- Quiz e verifica di sbarramento sono interattivi in piattaforma: json `quiz_argomenti.json` (6×5 domande) e `verifica_sbarramento.json` (7 domande dal file Excel della prof, soglia 80%). Nel video la scheda Quiz dura 3,6 s con lo scatto a +0,5 s; la scheda della verifica è breve. Le domande dei quiz non sono lette a voce.
- `compiti.json`: le 5 domande del file «Lezione 9_ …pdf» (solo quel file; il .bak ignorato).
- Dispensa A4 orizzontale (`Dispensa_Il_costume_alto_medievale.pdf`, copertina + 70 pagine = le pagine del video, numerate come nel video) e PDF delle mappe a parte (`Mappe_…pdf`, copertina con «MAPPE» + 6 mappe). Strato di testo invisibile ottenuto con riconoscimento ottico (OCR) dei fotogrammi: può contenere piccoli errori di lettura; l'aspetto non cambia.
- Sottotitoli `.vtt` (844 cue, dall'inizio ai compiti) costruiti sul video finale: parole della prof dalla trascrizione, con i termini corretti (Alboino, exercitalis, scramasax, tibialia, brunìa, Rabanne, pallio, clamide, glizina, Carolingia, Roccum, Istria…) e voci Kore dal loro testo.

## Sicurezza dell'audio e della voce Kore
- Voci Kore: tutte trascritte e confrontate parola per parola con il testo (numeri e date in lettere); bordi finali sotto 0,03 (tutte a 0,000); dissolvenze di 20–40 ms nel montaggio.
- **R2 e IN4 avevano all'inizio una frase di istruzione letta per errore** («BES e di sa. Dizione italiana cristallina, timbro luminoso…» in R2; «Vestita la corte BES ed ISA» in IN4). Ho tolto con un taglio nel silenzio la parte letta per errore: in R2 resta il titolo detto la seconda volta e il testo; in IN4 resta da «Com'era vestita la corte carolingia?». Le parole del testo approvato ci sono tutte (confronto rifatto dopo il taglio). Se la master preferisce rigenerarle, basta sostituire `vox/R2.wav` e `vox/IN4.wav`.
- **Non verificato ascoltando** (la trascrizione automatica non lo dice): pronuncia di exercitalis, scramasax, tibialia, subucula, hosis, tubrugos, glizzum, brunìa, Langobardia, Paco Rabanne, penulae; in IN1 la trascrizione automatica ha sentito «Romagna e da qui deriva Romagna» al posto di «Romania e da qui deriva Romagna»: da ascoltare. La master li ascolta (§7).
- Audio finale: filtro dei bassi 90 Hz, riduzione leggera del rumore, −16 LUFS; limitatore sul mix (limite 0,5) per tenere il picco sotto −1 dBTP dopo la codifica AAC.

## Anomalie e refusi (da portare a Sara)
Nel materiale della prof (riportato come lo dice lei, senza calcoli):
1. A voce dice «Leone II», il PDF dice «Leone III».
2. A voce «fine del II secolo», il PDF dice «IX secolo».
3. A voce «X e l'IV secolo», il PDF dice «X e XI secolo».
4. Nel file Excel: «nel 800» (corretto nelle nostre schede in «nell'800»).
5. Nella mappa 2 della prof compare «Spada e speroni» tra gli elementi del guerriero exercitalis, che nel PDF non c'è; l'ho ripreso come nella sua mappa.
6. Frasi del PDF che la prof non legge a voce e quindi senza card: Romilda, Eginardo, aneddoto della caccia, statuina, stampe 1681–1690 (l'approfondimento Kore sulla corte cita solo «le stampe di fine Seicento», come il PDF).
7. Refusi corretti nelle nostre grafiche: maiuscole dei nomi propri (Bibbia di Noailles, Evangeliario di Ottone, Vangeli di Ottone III, San Martino), accenti e nomi latini (exercitalis, scramasax, tibialia, subucula, brunìa).
8. Un pezzo (A2b) è una sola card per circa 85 s: la frase di Paco Rabanne è lunga; è sotto il limite dei 90 s ma vicino.

## Cose dichiarate (decise da me)
- **Titoli delle mappe scritti da me** con le parole della prof (le sue mappe non avevano la domanda come titolo): «Come si vestivano i Longobardi?», «Com'era il costume dei Carolingi?», «Com'erano la corte carolingia e i costumi di rappresentanza?», «Com'era il costume della dinastia ottoniana nel X secolo?», «Che influenza ha il Medioevo sulla moda di oggi?».
- **Mappa finale della lezione**: radice «Il costume alto medievale» con i cinque titoli delle mappe della prof; non è una mappa del docente, ma la sintesi delle sue cinque.
- Immagini piccole del file della prof (pptx: image3, 4, 5, … 16, anche 330×305) ingrandite con ingrandimento di qualità Lanczos e nitidezza leggera, senza cambiare i tratti; le grandi (image2, 10, 11, 17, 19) restano originali.
- Nessuna immagine da Wikimedia Commons o da altri archivi: solo le immagini del docente e i 7 acquerelli generati dalla master (copertina, oro longobardo, exercitalis, Carlo Magno, corte, seta, figurino moderno).
- La scheda del titolo dura 2,8 s (il jingle `titolo.wav` ha 1,4 s di suono: con 4,7 s la scheda restava muta oltre 2,5 s). Nelle mappe lo schermo con la mappa intera resta fermo 4 s con il jingle `repaso.wav` a +0,8 s per non avere pausa muta oltre 2,5 s.
- Copertina: la figura è stata ridotta (prima copriva il titolo).
- Dispensa e PDF mappe: ogni pagina è un fotogramma del video preso in fondo alla slide (card tutte visibili). Per glossario, ripasso finale e compiti il fotogramma mostra solo l'ultimo stato dell'animazione.
- Sigle: nella lezione compaiono solo numeri romani di secoli, che la voce e le card dicono per esteso («decimo secolo»).

## Non verificato / limiti
- Pronuncia delle voci (sopra): serve l'ascolto della master.
- Controllo del montaggio da parte di un agente separato: vedi in fondo.
- Pausa del glossario: i termini si accendono con la voce; le ancore di tre voci (GL «brunìa», IN5 «porpora», M5 «come») non si sono trovate nella trascrizione e hanno tempi stimati in proporzione (la sincronia di quelle tre voci è approssimata, entro circa 1 s).
- Nessuna misura della sincronia sull'immagine delle labbra, solo sull'audio.
- Il codificatore AAC ha fatto una sola codifica dell'audio a partire da PCM esatto (nessuna doppia compressione).

- Il foglio dei fotogrammi (24 fotogrammi dal minuto 1:08) non mostra sigla iniziale, copertina, sigla finale, intro «Compiti» e scheda della verifica: queste le ho guardate sui fotogrammi del video (copertina, intro, mappe), ma sigla finale con avviso dei diritti, intro «Compiti» e scheda della verifica non sono state guardate a occhio; sono verificate solo dal controllo rapido (ESITO OK).
- Controllo dell'agente separato (solo foglio, json e file di consegna): ha trovato sottotitoli senza le voci Kore e senza la parte finale, e il titolo troncato nello strato di testo della copertina dei PDF; corretti (844 cue, strato di testo rifatto).
