# Rapporto di revisione · Economia e marketing delle aziende della moda (Prof.ssa Piera Caputi) · «Promozione» · moda-economia-III-IV-lez07

Materiale della prof: video 37,3 min → **una sola Parte** (58 min finale). Montaggio da zero nel modello Gonna (fondo bianco, card intere, schede blu animate, prof nel tondo ripulito con fascia gialla, mappe BES ramo per ramo). Nessun lavoro precedente da riusare.

## Misure (`Economia_e_marketing_moda_Lez07_Parte1_1080p.mp4`)
| | Parte 1 |
|---|---|
| Argomenti | 1–6 |
| Durata | 57,67 min (3460,1 s) |
| Fotogrammi (durata×30) | 103803 = attesi |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica |
| Peso | 250 MB |
| Volume | −16,3 LUFS |
| Picco vero | −1,8 dBTP |
| Timbro (>4 kHz / >100 Hz) | originale −8,7 dB → finale −9,9 dB (dentro −9…−20; pezzi D0 −9,1, D1 −8,0 [originale già sopra −9], D4 −10,9, D5 −10,8; lontano da −25) |
| `controllo_rapido.py` | **ESITO OK** (foglio dei fotogrammi aperto e guardato) |
| Jingle quiz (scarto) | +0,005 s (Q1–Q6), `controllo_jingle.txt` |

## Struttura
Sigla (15 s) → copertina con voce di benvenuto (senza riquadro della prof) → introduzione della prof (45 s) sopra la copertina → scheda degli argomenti (Kore) → per argomento: titolo con jingle, prof con slide e card intere (max 3), approfondimento animato (Kore + acquerello), mappa del docente (BES, ramo per ramo, mappa intera ferma 4 s), pillola con jingle `repaso`, quiz da 5 domande (scheda 4,2 s, scatto a +0,5 s) → glossario (14 termini, 2 pagine) → ripasso finale → mappa finale → verifica di sbarramento (scheda + jingle; 6 domande in `verifica_finale.json`, soglia 80%) → sigla finale con avviso dei diritti → intro «Compiti» (3,5 s, jingle) → compiti letti da Kore (voce `COMPITI`, 6 compiti, uno alla volta col bordo giallo) con la riga finale «Svolgi i compiti qui sotto e premi Consegna…». Transizioni: dissolvenza 0,5 s + `trans.wav` a ogni cambio di pezzo.
Argomenti: 1 La promozione e il mix promozionale · 2 Gli strumenti del mix promozionale (due pezzi della prof, due approfondimenti) · 3 La campagna pubblicitaria e la sua pianificazione (mappe 4 e 3) · 4 La comunicazione nel settore moda · 5 L'evoluzione digitale e i vantaggi del web marketing · 6 Il web marketing e il web marketing mix.

## Tagli della prof: tabella (inizio/fine di ogni pezzo)
Pezzi tagliati nelle pause tra frasi (1/30 s), audio e video tagliati identici. Pause > 1,2 s accorciate a 0,6 s; quasi nessuna da accorciare (parlato molto continuo). Minuti = nel video finale.
| Pezzo | Inizio nel video | Fine nel video | Prime parole | Ultime 8 parole | Frase finita |
|---|---|---|---|---|---|
| D0 | 0:28.7 | 1:13.9 | Dopo aver trattato quindi tutti i | …soprattutto anche nella prima lezione, il mix promozionale. | sì |
| D1 | 1:49.9 | 5:22.5 | In questo caso abbiamo a che | …la vendita e la fidelizzazione del cliente stesso. | sì |
| D2 | 7:31.2 | 13:13.5 | Innanzitutto abbiamo già detto che un | …posto in questa promozione ovviamente non sarà esaurito. | sì |
| D2b | 14:06.5 | 20:51.1 | Per quanto riguarda una situazione promozionale | …è per lo più visibile ma anche costosa. | sì |
| D3 | 23:35.5 | 27:48.0 | La definizione, in questo caso, possiede | …caso subentra un'analisi dell'eventuale aumento delle vendite stesse. | sì |
| D4 | 30:30.5 | 33:42.1 | Per quanto riguarda i livelli di | …possa effettivamente riuscire a comunicare dei valori intangibili. | sì |
| D5 | 35:52.1 | 42:20.9 | L'evoluzione della tecnologia, però, ci ha | …possibile acquirente può conoscere appunto il nostro. prodotto. | sì |
| D6 | 44:24.7 | 50:56.1 | Quindi come possiamo andare a suddividere | …e ovviamente anche la fidelizzazione stessa del cliente. | sì |
(Parole come le trascrive il riconoscimento vocale; l'audio non è modificato.)

## Proposte di taglio (decide Sara, NON eseguite)
Nessun taglio oltre alle pause. La prof usa spesso «diciamo», «quindi», ripetizioni: si potrebbe accorciare, ma la lezione è già sotto i 60 min.

## Cose da sapere / NON conformi (dichiarate)
1. **Voce `APPROF3` (approfondimento arg. 3)**: la voce arrivata dalla master il 17/12 conteneva, all'inizio, la frase di stile letta ad alta voce («Come si costruisce una campagna BES e DSA? Dizione italiana cristallina…», 15,8 s) seguita dal testo giusto. Ho tolto **solo la parte iniziale** con un taglio nel silenzio (voce ancora della master, nessuna parola del testo toccata). **La master deve rigenerarla (`_R2`) e dirmelo: rifarò solo quel pezzo.** Resta da riascoltare «linguaggio» (la trascrizione sente «linguagem»).
2. **Pronuncia nomi stranieri non verificata ascoltando**: «Black Friday», «Cyber Monday», «Tod's» (trascritto «Toz»), «Mass Customization» in `APPROF6` (la trascrizione sente «Mars Customization»), «Copy Strategy», «Web Marketing Mix», «digital divide». `ARGOMENTI`: la trascrizione sente «settore morale» invece di «settore moda». Va riascoltato dalla master.
3. **Mappe: le domande-titolo sono nostre**, perché le mappe della prof non hanno la domanda: M1 «Che cos'è la promozione…», M2 «Quali strumenti compongono il mix promozionale?», M3 «Come si scelgono i mezzi di una campagna pubblicitaria e come se ne misurano i risultati?», M4 «In che cosa consiste il modello delle 6M e quali differenze esistono tra pubblicità informativa, persuasiva e ricordo?», M7 «Come cambia il marketing con la rete e quali sono i vantaggi e gli strumenti del web marketing?». M5 e M6 usano le domande dei compiti 5 e 6 (parole della prof).
4. **Mappa 2** (strumenti del mix) molto fitta: nella mappa intera le scritte sono più piccole di 34 px (circa 30 px); durante la costruzione si usa lo zoom sul ramo. Anche la mappa finale (7 mappe in una) ha scritte più piccole. Da decidere alla master/Sara.
5. **Quiz scritti da me** (30 domande, `quiz_argomenti_Parte1.json`) dal materiale della prof: **vanno approvati dalla master**. Nel video il quiz è una scheda da 4,2 s (quiz sulla piattaforma).
6. **Pezzi lunghi di prof senza animazioni**: D2 (5,7 min), D2b (6,7), D5 (6,5), D6 (6,5). Le card cambiano di continuo (nessuna schermata uguale oltre 90 s), ma non ci sono inserti Kore a metà pezzo: i tagli per inserirli li decide Sara (sono nelle pause tra frasi, es. a metà di D2b, D5, D6).
7. **Sincronia labbra/voce**: garantita dal taglio identico di video e audio, non misurata con strumento. **10 punti card/trascrizione**: allineamento automatico con ancore, non campionati a mano.
8. **Tondo della prof**: 280 px da una sorgente di 62 px (circa 4,5×): qualità limitata dall'origine. Il video originale ha picco vero +3,6 dBTP (già clippato): limitatore a 192 kHz.
9. **Verifica di sbarramento**: nel video solo scheda introduttiva con jingle; le 6 domande sono in `verifica_finale.json` (test Excel della prof usato tale e quale; risposte sbagliate aggiuntive `w_extra`).
10. **Titoli dei pezzi**: titolo esatto della lezione «Promozione» (dal PDF e dal video della prof).
11. **Sottotitoli** `.vtt` fatti sul video finale (Parakeet), spenti all'avvio; corretto «advertensing» → «advertising». Possibili residui di riconoscimento sui nomi.
12. Schermo senza voce: nessuna pausa muta oltre 2,5 s (controllo rapido OK dopo aver accorciato schede titolo e quiz).
13. Il file ha «Lez07» nel nome (come da regola dei file); nessun numero di lezione nel video, nelle dispense o nelle mappe.

## Refusi e anomalie del materiale della prof
- **Ferragamo / Tod's**: nel PDF «Ferragamo → dimore del XII secolo; Tod's → Colosseo»; la prof dice «Ferragamo… Colosseo». Le card seguono il PDF; la voce Kore segue il testo inviato. Da portare a Sara.
- PDF: «modificale» → «modifica le»; mappa 6: «EMaggiore» → «Maggiore»; mappa 2: «Black Friday Obiettivo:» senza a capo (a capo aggiunto).
- La prof dice «Londra, Parigi, Milano e New York», il PDF ha un ordine diverso: card come il PDF.
- Spiegazioni di sigle e parole aggiunte per il disciplinare BES: «e-commerce, cioè commercio online», «sms, cioè messaggi di testo», «digital divide (cioè la divisione dal mondo digitale)», «logfiles, cioè le registrazioni delle attività online», «UNFPA» espanso come «Fondo delle Nazioni Unite per la popolazione» (aggiunta mia: **la master deve verificarla**).
- Numeri e misure riportati come li dice la prof, senza calcoli (es. 5 milioni di euro, 25 milioni di euro, azienda nata nel 1994 su web dal 2009 con cinque punti vendita).
- Immagini: 8 acquerelli generati dalla master (`IMG_*`), nessuna immagine dal web, nessuna foto di persone.

## File consegnati
Video a pezzi da 90 MB con sha256, `.vtt`, `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json`, `quiz_argomenti_Parte1.json`, `verifica_finale.json`, `compiti.json`, foglio dei fotogrammi e `controllo_rapido_*.json`, `controllo_jingle.txt`, `tagli.md`, dispensa A4 (`…_dispensa_A4.pdf`, 87 pagine, testo invisibile selezionabile, copertina con solo materia e titolo, piè di pagina materia + pagina) e PDF delle mappe (`…_mappe_A4.pdf`, 9 pagine, copertina con «MAPPE»).


## Controllo separato (agente che non ha montato)
Foglio, json, timeline, tagli, json di consegna e PDF controllati: nessun difetto bloccante. Non controllati dall'agente: audio, sincronia, timbro, pronuncia, sigla finale e intro «Compiti» a occhio (solo in timeline; sul foglio l'ultimo fotogramma è a 56:28). Il fotogramma della mappa 5 a 34:50 è in costruzione; a mappa finita le scritte sono leggibili (pagina 52 della dispensa).


## Correzioni 28/12 (v2)
**Difetto BLOCCANTE (controllo B2): ripasso finale «Argomento per argomento», 55:00–56:20 — solo 5 argomenti su 6, la quinta card sul piè di pagina, la sesta mai visibile.**
- Verificato sul video v1: la voce Kore legge tutti e sei gli argomenti (l'ultimo, «Sesto argomento. Il web marketing strategico…», dal minuto 55:43,8 circa) ma sullo schermo la sesta card non c'era e la quinta usciva sul piè di pagina. Confermato.
- Corretto: la scena è divisa in **due schermate da 3 card**, con il testo a 44 px (come prima, ≥ 30 px). Schermata 1: argomenti 1–3 (fotogrammi originali, invariati, fino a 55:29,7); dissolvenza di 0,3 s nel silenzio tra la fine del terzo e l’inizio del quarto argomento (55:29,7–55:30,0); schermata 2: argomenti 4, 5, 6, con il bordo giallo acceso quando la voce comincia ciascuna frase (55:30,3 / 55:36,3 / 55:43,95, ±0,2 s). Le card non toccano il piè di pagina (ultima card termina a y=728 su 1080). Voce Kore **non toccata**: la traccia audio è la stessa del v1, copiata senza ricodifica (nessuna nuova voce). Parole delle card = testo della voce e della dispensa.
- Rimontaggio: ricodificati solo ~33 s (da 55:24,2 a 55:57,5); il resto del video è copiato a flusso senza ricodifica. Durata 3460,1 s e 103803 fotogrammi identici al v1; timeline invariata (stessi inizi/fine di ogni scena, la scena RIE resta una sola voce nella timeline), quindi le soste dei quiz non cambiano. Sfondo della schermata 2: fotogrammi di sfondo animato della stessa scena (titolo senza card, andata e ritorno): è un'approssimazione grafica del fondo, non la stessa animazione.
- **Dispensa**: la pagina 83 aveva la stessa scheda difettosa. Ora sono due pagine (83 e 84, stesse schermate del video, testo invisibile per la sintesi vocale). Il file ha 88 pagine; **i numeri «Pagina N» scritti sulle pagine seguenti (mappa finale, verifica, compiti) non sono stati rinumerati** (sono dentro le immagini, identici al video) e quindi dalla 85 in poi sono sfasati di 1; la seconda schermata del ripasso porta anch'essa «Pagina 83». Da decidere alla master se si vuole rinumerare (richiede di rifare anche le scene finali del video).
- Nessun jingle `trans.wav` sul cambio tra le due schermate (sarebbe caduto sulla voce); c'è la dissolvenza nel silenzio.

**Non toccate (MIGLIORIA, non bloccanti):** pillole a 5 card al bordo (23:00, 44:00, 53:10), scritte delle mappe intere sotto 34 px (22:40, 56:25), mappe ingrandite tagliate in costruzione (22:20, 56:06). Il piè di pagina della scena ripasso non è toccato dalla correzione.

**Verificato su v2:** 103803 fotogrammi, durata 3460,1 s, audio identico (copia), fotogrammi del ripasso e delle due dissolvenze guardati; `controllo_rapido.py` sul v2: **ESITO OK** (LUFS −16,3, picco −1,8 dBTP, nessuna pausa mute, 251 MB, foglio guardato). **Non verificato:** nessun controllo di un agente separato sulla v2; pause mute/LUFS non cambiano perché l'audio è la copia del v1 (non rimisurati a mano); sillabazione delle card di schermata 2 non confrontata con un'altra sessione.
