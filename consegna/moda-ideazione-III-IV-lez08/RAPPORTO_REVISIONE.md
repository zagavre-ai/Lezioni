# Rapporto di revisione · «Il costume bizantino» · Ideazione, progettazione e industrializzazione dei prodotti di moda (Tecnico Sistema Moda, III-IV anno) · Parte 1 (unica)

Tag: moda-ideazione-III-IV-lez08 · Durata 51 min 21 s (3081,03 s) · 92431 fotogrammi (= durata × 30) · 183 MB · 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica video (concatenazione senza ricodifica; l'audio è codificato una volta sola dopo il montaggio).
Una sola Parte: 51 min, nel limite dei 65. Il materiale della prof da solo non arriva a 50 min nei suoi pezzi (35,5 min): va bene secondo CLAUDE.md §3.6.

## Misure
- Controllo rapido (kit/tools/controllo_rapido.py): **ESITO OK**. LUFS −16,5; picco −1,7 dBTP; nessuna pausa muta oltre 2,5 s; nessun nome della docente nel piè di pagina; nessuna scheda con fasce; nessuna schermata uguale oltre 3 minuti; titolo in copertina 2/2 parole. Foglio dei fotogrammi guardato a occhio (24 fotogrammi).
- Timbro voce della prof (energia >4 kHz rispetto a >100 Hz): originale −15,52 dB, pulita nel video −16,17 dB (R01) e −17,10 dB (R06): tutte nell'intervallo −9…−20 dB. Pulizia: filtro dei bassi 80 Hz + riduzione leggera del rumore, guadagno +0,9 dB.
- Sincronia labbra-voce: l'audio pulito è allineato all'originale compensando 25 ms di latenza del denoise (correlazione incrociata); scarto residuo ≤ 0,04 s. Il video della prof non è mai fermo.
- Limitatore audio sul montaggio finale per tenere il picco sotto −1 dBTP.

## Tagli del docente (fine di ogni pezzo)
Le uniche accorciature: pause tra due frasi oltre 1,2 s portate a 0,6 s. Nessuna parola tolta. Le dissolvenze (0,35 s) cadono nel silenzio, 0,45 s prima/dopo i confini di frase.

| Pezzo | Minuto | Ultime parole | Frase finita |
|---|---|---|---|
| R01.1 | 8:04 | …alla successiva applicazione delle tessere sull'intonaco appunto fresco. | sì |
| R02.1 | 11:12 | …pietre preziose soprattutto nella sua sezione del diadema. | sì |
| R03.1 | 14:38 | …molluschi come abbiamo già visto nelle precedenti epoche. | sì |
| R04.1 | 19:41 | …che le due estremità potessero ricadere sul petto. | sì |
| R05.1 | 21:58 | …o meglio, subentrarono grazie all'imperatore Eraclio. | sì |
| R05.2 | 22:16 | …venivano trattenuti da delle cuffie o dei nastri. | sì |
| R06.1 | 24:55 | …luminosità che deve derivare appunto dal divino stesso. | sì |
| R06.2 | 26:47 | …pelle immaculata. Questi prendono il nome di Anaxyrides. | sì |
| R06.3 | 29:32 | …luminosità in eccesso caratterizzata appunto dalla divinità stessa. | sì |
| R07.1 | 30:49 | …che va ovviamente a essere simbolo di potere. | sì |
| R08.1 | 35:51 | …sinistra, dove tutte le donne rappresentate hanno appunto. | sì |
| R08.2 | 36:57 | …di quella che è ovviamente la figura umana. | sì |
| R09.1 | 42:04 | …essere anche schiacciato e diviso in due punte. | sì |
| R09.2 | 43:17 | …in realtà riservato come utilizzo verso gli arcivescovi. | sì |
| R10.1 | 45:28 | …dell'epoca bizantina. | sì |

Nota R08.1: la prof chiude la frase con «…hanno appunto.» e riprende con una frase nuova (è la sua frase, lasciata incompleta da lei): il taglio cade sulla sua pausa, la frase non è spezzata da noi.

## Tagli che propongo alla prof (decide Sara; NON eseguiti)
Intercalari «Um/Uh» attorno a 174 s, 461 s, 970 s, 1358 s, 1509 s (tempi del video originale); ripetizioni «appunto/ovviamente».

## Voci Kore (20) e immagini (8 acquerelli)
- Trascritte e confrontate parola per parola con i testi (ASR del kit + confronto della master). Le differenze residue sono solo cifre scritte in cifre dall'ASR (anni e numeri) e pronunce latine/greche rese male dall'ASR (opus, tablion, maniakion, loron, campagi, paenula, Anaxyrides). **Non verificato all'ascolto** da una persona: pronuncia di opus sectile/tessellatum/vermiculatum, tablion, maniakion, loron, mandyas, scramangion; e parole che l'ASR non ha trascritto: «la porpora» (A2, M2), «contesto storico» (M1). Da ascoltare dalla master.
- Bordi: ultimi 50 ms sotto 0,03 (controllo della master, bordo_fine 0,0 in tutte).
- Mappe M4 e P3 avevano somiglianza ASR più bassa (0,76-0,85) per i nomi stranieri: sincronia dei rami fatta con tempi stimati sul testo, non perfetta.
- Acquerelli usati: IMG_COPERTINA, IMG_SETA, IMG_PORPORA, IMG_GIUSTINIANO, IMG_VESCOVO (ritagliati dal bianco e ingranditi 2×). IMG_MOSAICO, IMG_REMAGI, IMG_VERGINI non sono stati usati (nessun inserto li richiedeva nel montaggio).
- Wikimedia Commons non usato (limite di richieste, HTTP 429): tutte le immagini reali sono dal pptx della prof. **Fonti Wikimedia: nessuna.** Immagine 17 della prof (575×756) è piccola: usata com'è, **da migliorare** (immagine piccola, difetto non bloccante).

## Anomalie e refusi nel materiale della prof
- Parlato «Romolo Augusto»; PDF «Romolo Augustolo» (usato sullo schermo il PDF).
- Parlato «pezzi di plastica e di vetro» (≈340 s); PDF «pietra o vetro».
- Immagine/card di Eudossia mentre la prof descrive solo «abbigliamento cerimoniale di derivazione orientale».
- Dignitari/dame: destra e sinistra diverse tra PDF e parlato.
- «120 x 180 cm» della clamide: nel PDF ma non detto a voce (riportato come nel PDF).
- PDF usa sia «VI secolo» sia «sesto secolo».
- Test xlsx: «Giustignano» (refuso) tra le risposte sbagliate: corretto in «Giustiniano» solo nei nostri JSON.
- Nome file: «Il cotume bizantino».
- Mappa: «Loran» → corretto in «Loron» nelle nostre mappe.
- Domande-titolo delle 4 mappe scritte da noi con le sue parole perché le sue mappe non avevano la domanda; vedi sotto.
- Sigle riespresse: cm → «(centimetri)», d.C. → spiegato sulla mappa 1 solo in parte (**non completo**: «d.C. = dopo Cristo» non ancora in nota sullo schermo).

## Mappe
Quattro mappe della prof ridisegnate in vettoriale, colori BES con legenda, costruite ramo per ramo con la voce, riquadro in giallo mentre la voce parla, mappa intera ferma 4 s con un suono. Titoli (domande) scritti da noi: M1 «Quali sono la storia, l'arte e i mosaici della civiltà bizantina?»; M2 «Quali sono i tessuti e l'abbigliamento civile bizantino?»; M3 «Qual è il costume religioso e la liturgia bizantina?»; M4 «Quali sono le acconciature e il costume nell'arte bizantina?». La mappa finale usa solo i quattro titoli delle sue mappe.

## Quiz, verifica, compiti
- 4 quiz da 5 domande (quiz_argomenti.json) scritti da noi dal materiale della prof: **da approvare dalla master**. Scheda quiz di 4,6 s con jingle a +0,5 s (scarto 0,0 s).
- Verifica di sbarramento: le 7 domande del suo xlsx (verifica.json), soglia 80%.
- Compiti: compiti.json con i 5 compiti, letti da Kore (una sola voce COMPITI) mentre compaiono uno alla volta, poi la frase finale.

## Immagini e sigle
Sigla della materia (15 s) all'inizio, sigla finale con avviso diritti, intro Compiti con jingle.

## Dispensa e mappe PDF
Dispensa A4 orizzontale: 68 pagine (una per slide, identica al video) con strato di testo invisibile. Copertina = copertina del video (elenca anche i 4 argomenti, oltre a materia e titolo: **difetto da valutare**). PDF delle mappe: copertina con «MAPPE» + 6 pagine. Il testo invisibile delle pagine con mappe e approfondimenti è minimo (titolo), non l'intero testo. Quiz/verifica non sono in dispensa.

## Sottotitoli
.vtt generato dal parlato della prof (ASR, con termini corretti da un elenco di refusi noti: campagi, paenula, tablion, maniakion, loron, pallio, clamide, Re Magi…) e dai testi Kore. **Non rivisti riga per riga**; i numeri del parlato della prof possono comparire in lettere.

## Cosa NON è verificato
Ascolto umano delle voci; lettura riga per riga dei sottotitoli; controllo millesimale di cartamodelli (non presenti in questa lezione); lip-sync misurato solo come compensazione di latenza, non con un confronto indipendente finale; agente separato del §11: vedi sotto.

## Controllo dell'agente separato (§11)
Agente separato (non ha montato la lezione; ha lavorato su foglio, json, timeline, vtt, rapporto): **OK con riserve, nessun difetto bloccante §12**. Struttura, quiz (4×5 con 3 sbagliate), verifica (7 domande), compiti.json, formato, LUFS/peso/fotogrammi: OK. Difetti rilevati e **residui non corretti** (miglioramenti non bloccanti):
1. R08.1 chiude su «…hanno appunto.»: frase lasciata incompleta dalla prof, non spezzata da noi; da decidere dalla master.
2. «d.C.» sulla mappa 1 non rispiegato sullo schermo/voce.
3. Testo interno delle mappe possibilmente sotto 34 px e mappe non a tutto schermo (non misurato).
4. Dispensa: copertina con anche i 4 argomenti; testo invisibile minimo su mappe e approfondimenti.
5. Immagine 17 della prof piccola, non migliorata; a 7:29 la seconda immagine tocca la colonna «Parole chiave».
6. Layout: su molte slide metà bassa dello schermo bianca.
7. Durata nella scheda_pubblicazione 3081,25 s (contenitore, misurata sul file) contro 3081,03 s dei fotogrammi: differenza dell'audio.
Non verificabile dai file: schede blu, copertina, sigle (il foglio non le mostra; fidarsi del controllo rapido), scatto del jingle quiz a 0,0 s (dichiarato, non misurato), regola dei 90 s di Caputi (misurato solo il limite di 3 minuti), sincrono, dispensa e PDF mappe non aperti.
Compiti: testo = le parole esatte del PDF dei compiti della prof (letto da Kore).
