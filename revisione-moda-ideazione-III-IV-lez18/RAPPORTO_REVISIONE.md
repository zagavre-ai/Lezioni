# Rapporto di revisione · Ideazione, progettazione e industrializzazione dei prodotti di moda · Il costume del ’700

Tag `moda-ideazione-III-IV-lez18`. Montata da zero nel modello Gonna. Due Parti.

## Titolo
Il materiale della prof dice «Il costume del ’700» (nome file e slide). L'avvio della master dice «Il costume del Settecento». In copertina, nel rapporto e nel controllo rapido ho usato «Il costume del ’700» (la voce Kore dice «Settecento»). Cambiare titolo è una riga: la master decide.

## Struttura
- **Parte 1** (51 min 40 s): sigla, copertina, argomenti 1–3 (contesto e Reggenza; Rococò; Neoclassicismo e costume veneziano). Finisce con il quiz 3.
- **Parte 2** (21 min 15 s): sigla, spiegone dei 3 argomenti della Parte 1, argomenti 4–5, glossario, ripasso finale, mappa finale, verifica di sbarramento, sigla finale, intro «Compiti», compiti.
- La lezione dura circa 73 minuti (oltre i 65): si divide alla fine di un argomento. La Parte 2 è sotto i 50 minuti: va bene, non si allunga.
- Per argomento: titolo con jingle, prof nel tondo con card intere, approfondimenti animati con voce Kore (7 in tutto), mappa ramo per ramo, pillola di ripasso, quiz.

## Misure
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 3099,67 s | 1275,00 s |
| Fotogrammi | 92990 (= durata × 30) | 38250 (= durata × 30) |
| Peso | 191 MB | 77 MB |
| Volume | −16,0 LUFS | −16,0 LUFS |
| Picco | −1,9 dBTP | −1,6 dBTP |
Formato 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica. Controllo rapido: **ESITO OK** su entrambe (nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata uguale oltre 3 minuti). Fogli dei fotogrammi guardati. Nella Parte 2 l'OCR legge 2 parole su 3 del titolo in copertina (limite dell'OCR, il titolo è giusto).
Scatto del quiz: scarti da −0,014 a +0,005 s (accettato ≤ 0,05 s), non esattamente 0,0 s. Jingle controllato con `controllo_jingle.py` (versione con il percorso del suono corretto).

## Voce della prof
- Timbro (acuti sopra 4 kHz meno volume sopra 100 Hz), campioni sul video finale a confronto con l'originale: −16,5 dB (finale) contro −15,5 dB (originale) all'inizio; −16,4 contro −16,9 più avanti. Dentro l'intervallo −9/−20 dB. Sono misure a campione, non su ogni pezzo.
- Tagli: tabelle in `tagli1.md` e `tagli2.md` (inizio e fine di ogni pezzo, minuto, parole, frase intera). Tutti i pezzi finiscono a fine frase (verifica sulla trascrizione automatica Parakeet). Il taglio tra argomento 2 e 3 cade nel silenzio dentro un segmento (1508,4–1509,0 s dell'originale): il pezzo prima finisce con «Sull'abito stesso.», quello dopo comincia con «Per quanto riguarda invece l'ascesa al trono di Luigi XVI».
- Pause della prof oltre 1,2 s accorciate a 0,6 s, solo tra due frasi. Pezzi con tagli a mano (da proporre a Sara, vedi sotto): nessun taglio di contenuto oltre alle pause e ai punti di inserimento.
- Sincronia labbra/voce: audio e tondo sono ricostruiti con gli stessi intervalli (stessa durata 3220,867 s per audio e video). Lo scarto in secondi **non è stato misurato** con uno strumento: non lo dichiaro OK.
- Audio del montaggio: nel mix la somma di jingle e voce arrivava a picco positivo prima della normalizzazione; la normalizzazione a −16 LUFS è stata fatta con limitatore (picco finale −1,9 e −1,6 dBTP).

## Card e schermate
- Le card sono le frasi del PDF della prof, aggiunte alle slide dall'allineamento automatico col parlato (la prof parafrasa molto). **Non è un controllo a 10 punti riuscito**: ho provato un controllo a campione su 40 card con un confronto automatico, ma la prof parafrasa e il confronto non è affidabile (solo 5 su 40 entro ±1 s, con punteggi bassi). La master deve controllare a occhio il bordo giallo in alcuni punti (consiglio: argomento 3, 4:00–6:00 della Parte 1 e 13:00–16:00 della Parte 2).
- Schermata più lunga senza cambio di card: **113 s** (Parte 2, 13:24–15:17, slide con una sola card lunga e una foto); poi 86 s (Parte 1, 49:35 circa), 82 s e 77 s. Il tondo della prof si muove sempre, ma lo schermo resta fermo oltre i 90 s di Caputi in questi punti. Proposta per Sara: aggiungere un inserto Kore dopo la frase della slide del Consolato (Parte 2, 13:23–15:17). Non l'ho tagliata né accorciata.
- Card sole oltre 60 s: P11 (113 s), P7 (86 s), P5 (82 s), P4 (77 s), P2 (68 s), P1 (65 s). Non bloccante.

## Anomalie e refusi nel materiale della prof
Corretti solo nelle nostre grafiche:
- «de robe» → «della robe»; «cravatte» → «cravatta»; «a tempo» → «a terra» («scendono dalle spalle a terra»).
- Titolo della mappa: la prof non ha scritto la domanda; le ho scritte io con le sue parole (vedi Mappe).
Da portare a Sara, lasciati come li dice la prof:
- «Lady Nill» (dipinto citato nelle card, nome non verificato).
- «castecche» (forse «casacche»), «formalità formale».
- Il parlato della prof ha errori di trascrizione/pronuncia, per esempio «fioremente» (forse «fieramente»), non toccati nelle voci.
- Il PDF e le slide non riportano la domanda delle mappe; per l'argomento 3 la mappa unisce Neoclassicismo e Venezia come nel materiale.

## Mappe
- Ridisegnate nitide, in vettoriale (HTML/CSS), con le parole della prof, colori BES con legenda, costruite ramo per ramo con la voce Kore, mappa intera ferma 4 s.
- Titoli-domanda scritti da me: 1 «Quali sono il contesto e la moda della Reggenza?», 2 «Come si caratterizza il Rococò?», 3 «Che cosa cambia con il Neoclassicismo e come si veste a Venezia?», 4 «Come cambia il costume con la Rivoluzione francese e il Direttorio?», 5 «Che cosa resta dell'età napoleonica nella moda moderna?».
- Mappa finale della lezione: creata da noi con i 5 titoli degli argomenti (nessun originale della prof).
- Controllo di un agente separato sulle parole di ogni mappa a confronto con l'originale: vedi in fondo.

## Quiz, verifica, compiti
- **Quiz:** 25 domande (5 per argomento) scritte da me dal PDF della prof: **in attesa di approvazione della master** (`quiz_argomenti.json`).
- **Verifica di sbarramento:** le 10 domande del file Excel della prof, soglia 80 % (`verifica_sbarramento.json`). Il file Excel contiene un disegno (drawing) che non ho controllato.
- **Compiti:** le 5 domande del PDF «Lezione 18» della prof, parole esatte (`compiti.json`), letti dalla voce Kore con la frase finale «Svolgi i compiti qui sotto e premi Consegna…».

## Voci Kore (controllo)
- 23 voci, tutte presenti. Trascritte con Parakeet e confrontate parola per parola con i testi: nessuna frase persa; ritmo uniforme (12–16 caratteri al secondo); fine e inizio di ogni voce a 0,000 (sotto 0,03).
- Differenze rimaste: numeri letti in lettere e riconosciuti come cifre (normale); **nomi francesi** (Watteau, rocaille, panier, échelles de rubans, engageantes, canezou, redingote, sans-culottes, Bonaparte…) spesso mal riconosciuti dall'ASR italiano: **la pronuncia non è verificata ad orecchio** (non posso ascoltare). La master controlli almeno R2, M1–M3, S_SPIEGONE, G_GLOSSARIO, C_COMPITI. Pillole con confronto più basso: R2 (0,70 nella mia misura, cause: frasi francesi mal trascritte), R4 (0,85).
- Le voci nei video hanno dissolvenza di 30–40 ms.

## Immagini
- Dalla presentazione della prof (pptx), alla massima risoluzione disponibile. Alcune sono piccole (per esempio un file da 621×990) e sono state ingrandite con Lanczos e nitidezza; non sono perfette.
- Acquerelli Kore della master (11 file 1376×768), ritagliati dal bianco in eccesso con margine (il soggetto è intero).
- Nessuna immagine da Wikimedia Commons o dal web.

## Dispensa e mappe PDF
- `..._dispensa_A4.pdf`: A4 orizzontale, 98 pagine, gli stessi schermi del video a tutta larghezza (un fotogramma per schermata), con strato di testo invisibile; copertina solo materia e titolo; piè di pagina «materia · Pagina N» dentro la grafica. Quiz non inclusi. Il testo invisibile usa accenti latini (apostrofi tipografici resi con '). I numeri di pagina seguono il video (le pagine dei quiz e dei titoli non compaiono).
- `..._mappe_A4.pdf`: copertina con «MAPPE», materia e titolo, poi le 5 mappe e la mappa finale.
- La dispensa non è stata controllata da un agente separato pagina per pagina.

## Sottotitoli
- `.vtt` per ogni Parte, generati dai tempi della trascrizione della prof (già nei tempi del video finale) e dai testi Kore con i tempi delle voci. Spenti all'avvio. Non ho controllato i termini uno per uno: la parte della prof è la trascrizione automatica con poche correzioni (rococò, Watteau).

## Cosa non è stato verificato
- Sincronia labbra/voce misurata (vedi sopra).
- Bordo giallo delle card entro ±1 s (vedi sopra).
- Pronuncia dei nomi stranieri nelle voci.
- Spiegone: le mappe sono mostrate piccole come promemoria (testo sotto i 34 px).
- Controllo separato della dispensa e delle mappe vettoriali al millesimo: solo le parole delle mappe sono state confrontate dall'agente separato.
- Sigla della materia e sigla finale: kit usato com'è, non rimisurato.

## Proposte di taglio per Sara
Sono solo proposte (decide Sara):
- Parte 2, argomento 5 (13:23–15:17): la prof descrive una slide con una sola card per 113 s. Si può accorciare a metà o inserire un approfondimento Kore sulle giacche maschili (marsina e frac) con le immagini della slide.
- Parte 1, argomento 3 (49:35–50:20): 86 s di card unica sulla toletta di Pietro Longhi.

## Controllo separato (agente che non ha montato)
- **Mappe 1–5, parole:** confronto con le mappe originali della prof, riquadro per riquadro e voce per voce: **nessuna parola mancante, aggiunta o cambiata**; struttura uguale. Letto a occhio sulle immagini finali (non animazioni, non misurato in pixel).
- Differenze minori: M2, il ramo «Accessori» ha il collegamento a Rococò dal riquadro dell'elenco e non dall'intestazione come nell'originale; i colori dei riquadri sono quelli BES (nell'originale erano diversi); nelle liste «Incredibili» e «Meravigliose» (M4) sono in grassetto senza pallino. Scritte 36–44 px a stima.
- **Mappa finale:** layout in due file un po' irregolare, linee dei due rami bassi vicine ai riquadri alti. Non bloccante.
- **Fogli:** nessun difetto bloccante. Il fondo grigio della mappa a 20:26 (Parte 1) è un fotogramma preso nella dissolvenza (verificato sul fotogramma pieno: fondo bianco). Sigla finale: è la sigla del kit (non rimisurata).
- L'agente non ha potuto verificare: copertina, quiz, verifica, glossario completo, mappa finale nel video, intro Compiti, audio, sincronia, tagli, dispensa e sottotitoli.
