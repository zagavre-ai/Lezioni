# RAPPORTO DI REVISIONE · Chimica applicata e nobilitazione dei materiali per i prodotti della moda · «Coloranti e stampe»
Tag `moda-chimica-III-IV-lez11` · Parte 1 (unica) · ripresa 11–15/12/2026 · ramo di lavoro `lavoro-moda-chimica-III-IV-lez11` (script, senza video)

## Esito in una riga
Video completo nel modello Gonna: **57 min 17 s**, 1920×1080 30 fps, 185 MB. `controllo_rapido.py` → **ESITO OK** (−16,3 LUFS, picco −2,0 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, titolo copertina 2/2 parole). Tutte le voci Kore sono arrivate (14/12) e sono montate. Restano le cose elencate in «Non verificato» e «Residui».

## Struttura (timeline_Parte1.json)
Sigla Chimica 15 s → copertina con voce di benvenuto → introduzione della prof (40 s) → slide degli argomenti → per ognuno dei 5 argomenti: titolo (titolo.wav), prof, approfondimento animato (Kore), mappa della prof costruita ramo per ramo (Kore), pillola di ripasso (repaso.wav), quiz da 5 domande → conclusione della prof («il filo conduttore») → glossario animato → ripasso finale → mappa finale → verifica di sbarramento (10 domande dall'Excel, soglia 80%) → sigla finale con avviso dei diritti → intro «Compiti» → compiti letti da Kore.
Argomenti = le 5 mappe della prof: 1 La luce e il colore · 2 Coloranti: struttura e classificazione · 3 Coloranti naturali e sintetici · 4 Tintura e stampa tessile · 5 Analisi dei coloranti.

## Tabella dei tagli della prof (frase finita sì/no)
Tempi = posizione nel video finale. Pause della prof oltre 1,2 s tra due frasi accorciate a 0,6 s (28 pause, circa 39 s). **Nessun altro taglio**: le parti sono intere, dall'inizio della prima frase alla fine dell'ultima.

| Pezzo | Inizio | Fine | Ultime parole | Frase finita |
|---|---|---|---|---|
| intro | 0:20.4 | 1:00.5 | …adesso ci focalizziamo un po' sulla luce stessa. | sì |
| A1 | 1:26.4 | 9:10.1 | …va a formare il triangolo del colore stesso. | sì |
| A2 | 11:46.9 | 18:30.6 | …rimanere fissata sulla fibra dopo il suo risciacquo. | sì |
| A3 | 20:47.6 | 30:01.1 | …che possiamo effettuare. verso l'origine del colorante stesso. | sì |
| A4 | 32:24.7 | 40:53.1 | …più particolare. rispetto alle altre tipologie di fibra. | sì |
| A5 | 43:04.6 | 49:03.5 | …stessa, ovviamente anche quello che è il colorante. | sì |
| concl | 51:08.7 | 53:39.9 | …che devono portarci ad un filo conduttore finale. | sì |

Le ultime parole sono dalla trascrizione automatica (A2 verificata ascoltando la coda del file: «…dopo il suo risciacquo.»). Le code di A1, A4, A5 contenevano rumore di inizio parola: ho anticipato la fine per non includere l'attacco della frase dopo.
**Tagli oltre le pause: nessuno, solo proposti.** Proposta per Sara (se vuole una lezione più breve): le parti più lunghe sono A3 (9 min 14 s) e A4 (8 min 28 s); i passaggi su cui si potrebbe stringere sono le elencazioni di coloranti (a sviluppo, a mordente, dispersi) già riassunte nelle mappe. Non l'ho fatto: durata totale 57 min, dentro i 50–60.

## Audio
- Pulizia della prof: passa-alto 70 Hz + riduzione rumore leggera (afftdn 6 dB), poi loudnorm a −15,5 LUFS target su tutto il video (misurato **−16,3 LUFS, picco −2,0 dBTP**; i picchi dell'originale della prof erano a 0 dBFS con sovra-picco vero +3,9, ho dovuto usare TP −4 prima dell'AAC).
- Timbre (acuti > 4 kHz meno volume > 100 Hz): originale −7,9/−9,6/−8,5/−9,0/−8,3 dB, finale **−9,8/−10,7/−10,2/−10,2/−9,6 dB** per A1…A5 (finestre di 2 minuti, richiesto da −9 a −20: OK, ma vicino al limite alto).
- Jingle quiz a +0,5 s dall'inizio della scheda: scarto misurato **+0,016…+0,048 s** (controllo_jingle: OK entro 0,05; non 0,0 per il ritardo dell'encoder AAC).
- Mappe: la mappa intera resta ferma 4 s; per non avere pause mute oltre 2,5 s ho messo un suono morbido (trans.wav a volume basso) nella tenuta.

## Immagini e fonti
9 acquerelli generati dalla master (immagini.json), 1376×768 (la dimensione massima ricevuta), fondo bianco, soggetto intero: copertina, prisma, murice, cocciniglia, indaco, zafferano, bagno di tintura, stampa, cromatografia. Nessuna foto di persone, nessuna immagine web.
Tondo della prof: l'originale è un video 852×480 in cui il suo riquadro misura circa 58 px: dopo l'ingrandimento (240 px) è **morbido/sfocato**. È il limite della sorgente.

## Voci Kore
Controllate: parole (trascrizione e confronto), bordo finale < 0,03 (tutte 0,0). Le differenze nel confronto sono cifre/parole composte che la trascrizione automatica scrive diversamente. **Non ho riascoltato a orecchio** i nomi stranieri: Murex brandaris, Coccus cacti, Crocus sativus, Indigofera, ink-jet. La trascrizione automatica della master ha letto «Coccus Cactus» in una voce: da ascoltare.
Testi con numeri in lettere (voce), cifre sullo schermo. Nome del docente mai detto né scritto nelle animazioni (solo nella fascia gialla).

## Quiz, verifica, compiti
- `quiz.json` / `quiz_argomenti.json`: 5 domande × 5 argomenti, **scritte da me dal PDF della prof** e approvate dalla master (messaggio di ripresa).
- `verifica_finale.json`: 10 domande dall'Excel della prof, ognuna con 1 giusta e 5 sbagliate, soglia 80%.
- `compiti.json`: le 5 domande della prof, parole esatte, lette da una sola voce COMPITI.
- Titoli delle mappe: la prof non ha scritto domande-titolo; le ho scritte con le sue parole (dichiarato): 1 «Come viene a costituirsi il colore?» · 2 «Quali sono le sostanze coloranti e come sono fatti i coloranti?» · 3 «Come si distinguono i coloranti a seconda della loro origine?» · 4 «Che cosa sono la tintura e la stampa tessile?» · 5 «Come viene condotta l'analisi qualitativa di un colorante?»
- Mappe ridisegnate in vettoriale con le stesse parole e la stessa struttura della prof; colori BES assegnati da me; nella mappa 4 il nodo «Tecnologie» è una quarta colonna (nel disegno della prof è un nodo laterale); la mappa 1 ha colonne di larghezza diversa per far entrare i testi a 34 px.

## Anomalie e refusi nel materiale della prof (da ricontrollare)
Corretti nelle nostre slide (originali intatti): «4000 A° (Angstrom)» → «4000 Å (angstrom)»; «Caesalpina» → «Caesalpinia».
Lasciati come li dice/scrive la prof, da portare a Sara: «Chermes ilicis» (di solito Kermes ilicis; nel PDF c'è «Chermes»); «moveina» nei sottotitoli scritta «mauveina» (da controllare); «Reakton» (Reacton?); sigla «pH» non spiegata dalla prof; fonte della sezione B «non dettagliata»; nell'Excel un'opzione «Tra 1000 Å e 3000» senza unità finale; la prima frase della pagina 1 è detta solo in parte; la relazione λ = c/ν è nel PDF ma non è detta a voce: **nessuna card** (non detta). Numeri e misure sono riportati come nel PDF, senza calcoli.

## Dispensa e mappe PDF
`Dispensa_Chimica_Lez11.pdf` (A4 orizzontale, 75 pagine, stesse slide e stesso ordine del video, numerazione = piè di pagina, con strato di testo invisibile; la pagina mostra il tondo della prof) e `Mappe_Chimica_Lez11.pdf` (copertina con «MAPPE», 5 mappe + mappa finale). Copertina: solo materia e titolo; piè di pagina: materia e «Pagina N», senza il nome del docente. Nella dispensa mancano per scelta le schede di titolo (blu animate) e l'intro «Compiti», che non hanno pagina numerata nel video.

## Sottotitoli
`Chimica_Lez11_Parte1.vtt`: 696 cue, spenti all'avvio, fatti sulla timeline del video finale. Testo della prof dalla trascrizione automatica con correzioni manuali (riempitivi tolti, «le tintura»→«la tintura», «alizarina»). **Il testo della prof non è stato rivisto riga per riga**: possono restare errori della trascrizione. Le voci Kore hanno i testi con i numeri in lettere.

## Controlli del §11 — cosa è verificato e cosa no
Verificato: controllo_rapido (ESITO OK), foglio dei fotogrammi guardato (24 fotogrammi: piè di pagina solo materia e Pagina N, schede blu a tutto schermo, tondo, fascia gialla, copertina, mappe con legenda, verifica); controllo jingle; timbre; pause mute; 5 mappe e mappa finale viste a piena risoluzione (corretti: testo tagliato in 3 box, altezza box, nodo «elettromagnetiche»); copertina corretta (immagine tagliata a destra).
**Non verificato / da fare:**
- Sincronia labbra-voce (0,04 s): non misurata. Audio e video della prof sono tagliati agli stessi istanti dallo stesso file e pausa per pausa, ma non ho misurato.
- Controllo dei 10 punti «bordo giallo a inizio frase»: fatto solo l'allineamento frase↔trascrizione e correzioni a mano di 7 frasi; non un controllo indipendente dei 10 punti.
- Controllo da parte di un agente separato (§11): non fatto: per il consumo ho usato il foglio e il json del controllo rapido io stessa chat.
- Ascolto dei nomi stranieri (vedi sopra); tondo della prof sfocato (limite della sorgente).
- Il 22/11 una versione precedente era già stata lavorata; qui riusati solo trascrizione, tagli e quiz.

## Residui
- Mappe e dispensa: le mappe sono disegnate in HTML/SVG ma nei PDF entrano come immagini 1920×1080 (nitide, non vettoriali); idem le slide della dispensa (con strato di testo invisibile).
- **3 slide della prof restano uguali oltre 90 s** (regola Caputi): conclusione 100 s, A1 91,6 s e 91,4 s. Cambia solo la card accesa. Nessuna card sola oltre 60 s (massimo 55 s). Proposta: dividere quelle 3 slide, ma cambierebbe la numerazione di pagina; non bloccante (§12).
- Pausa muta della mappa: nel mezzo c'è un suono di transizione; se Sara lo vuole diverso si cambia.
- Peso video 185 MB (sotto i 400). Consegna a pezzi da 90 MB: `Chimica_Lez11_Parte1_1080p.mp4.parte_00…02`, ricomporre con `cat` e controllare con il file `.sha256`.

## Correzioni 28/12 (consegna `_v2`)
Video corretto: `Chimica_Lez11_Parte1_1080p_v2.mp4` (pezzi `.parte_00…02` + `.sha256`). La v1 (`Chimica_Lez11_Parte1_1080p.mp4.parte_*`) resta nel ramo solo come riferimento: **vale la v2**.

| Difetto BLOCCANTE (controllo B) | Esito |
|---|---|
| Copertina con il segnaposto «acquerello in arrivo: IMG_COPERTINA» al posto dell'illustrazione | **FATTO.** L'acquerello vero `IMG_COPERTINA.png` (1376×768, dal ramo `voci-`) è montato intero, senza tagli, nel punto già previsto dalla scena. Ri-renderizzata solo la copertina (stessa voce BENV, stessa durata 5,367 s, 161 fotogrammi) e rimontata a 15,02–20,39 s al posto della vecchia (nel controllo B il minuto era indicato come 0:20–1:00: la copertina sta a 0:15–0:20, la presentazione della prof che segue non è stata toccata). |

Come è stato rimontato: nessuna ricodifica del resto del video. Flusso video e flusso audio della v1 sono stati tagliati ai punti di scheda (fotogramma chiave a 15,039 s e a 20,406 s) e la copertina nuova (x264 veryfast CRF 19, AAC 192k 48 kHz, 1080p 30 fps, stessi parametri) è stata inserita nello stesso posto. Fotogrammi video 103153 = come la v1; durata 3438,55 s (v1: 3438,54); peso 185 MB.

Verificato:
- fotogramma della copertina nel video finale guardato: illustrazione presente, intera, nessun testo di segnaposto;
- i fotogrammi chiave del video v2 coincidono con quelli della v1 per tutti i 434 (scarto massimo 18 ms, solo nei primi secondi della sigla);
- nessun altro segnaposto nel video: guardati gli approfondimenti A1, A3, A4, A5 (prisma, murice, cocciniglia, indaco, bagno, stampa, cromatografia presenti) e il foglio dei 24 fotogrammi; la copertina della dispensa PDF ha già l'immagine;
- `controllo_rapido.py` sul video v2: **ESITO OK** (−16,3 LUFS, picco −2,3 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, titolo 2/2 parole); foglio dei fotogrammi guardato.

Non verificato:
- il controllo da parte di un agente separato (§11) non è stato fatto: ho usato io il foglio e il json del controllo rapido;
- la sincronia labbra-voce non è stata rimisurata: l'audio e il video della prof non sono stati toccati, ma non ho fatto una misura;
- non ho riascoltato a orecchio l'audio al giunto dei tagli (solo la misura dei silenzi);
- l'immagine della cocciniglia (A3) ha un bordo/ombra non bianco dietro l'illustrazione: non bloccante, non modificato.
`timeline_Parte1_v2.json` identica alla v1 (durate delle scene invariate); `scheda_pubblicazione_Parte1_v2.json` con durata ricalcolata; i sottotitoli `.vtt` restano validi (stessa timeline).
