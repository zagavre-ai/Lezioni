# RAPPORTO DI REVISIONE · Il costume medievale (Parte 1, unica)
Materia: Ideazione, progettazione e industrializzazione dei prodotti di moda · tag moda-ideazione-III-IV-lez11 · Prof.ssa Piera Caputi.

## Esito misure
- Video `Ideazione_Lez11_Parte1_1080p.mp4`: 1920×1080, 30 fps, 3600,2 s (60,0 min), 108006 fotogrammi (= durata × 30), x264 veryfast CRF 19, AAC 192k 48 kHz, 214 MB, una sola codifica.
- Volume −16,0 LUFS, picco vero −1,9 dBTP.
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessuna schermata ferma oltre 3 min, nessun nome nel piè di pagina). Foglio e json in consegna; ho guardato il foglio.
- `controllo_jingle.py`: scatto quiz a +0,5 s, scarto massimo 0,027 s (Q1 +0,024, Q2 +0,018, Q3 +0,011, Q4 0,000, Q5 −0,027).
- Controllo separato (agente che non ha montato): vedi «Difetti noti».

## Struttura
Sigla 15 s → copertina con voce Kore (senza tondo) → introduzione della docente → per ognuno dei 5 argomenti: titolo (titolo.wav), docente con slide, approfondimento animato (Kore), mappa costruita ramo per ramo, ripasso (repaso.wav), quiz (quiz.wav a +0,5 s). Argomento 4: dopo l'approfondimento «Torniamo dalla professoressa». Poi glossario (12 termini), ripasso finale, mappa finale, scheda della verifica di sbarramento, sigla finale con avviso diritti, intro «Compiti» con jingle, compiti letti dalla voce Kore con la frase di chiusura. Una sola Parte (60 min).
Transizioni: dissolvenza di 0,5 s su ogni cambio di pezzo; trans.wav su ogni cambio tranne quando entra una scheda con jingle proprio (titolo, ripasso, quiz, verifica, compiti, sigla finale). trans.wav usato anche come chiusura nelle pause delle mappe e dei quiz per non avere pause mute oltre 2,5 s.

## Tagli della docente: fine di ogni pezzo (minuto nel video finale)
| Pezzo | Minuto | Ultime parole (trascrizione) | Frase finita |
|---|---|---|---|
| introduzione | 0.9 | …proprio come si è evoluto questo abbigliamento stesso. | sì |
| argomento 1 | 9.9 | …e quindi verso queste sopravvesti, diciamo, troppo ricche. | sì |
| argomento 2 | 23.1 | …copricapo risulta essere foderato di questa morbida pelliccia. | sì |
| argomento 3 (parte) | 32.9 | …che veniva attuata per colorare il tessuto ottenuto. | sì |
| argomento 4 (prima parte) | 41.4 | …questa cuffia prendeva il nome anche di obeta. | sì |
| argomento 4 (seconda parte) | 49.5 | …pronunciata. delle maniche pendenti e anche delle tasche. | sì |
| argomento 5 | 53.5 | …Die sammel. caratteristica appunto della dell'epoca gotica stessa. | sì |
Ogni pezzo comincia a inizio frase. Le pause della docente oltre 1,2 s tra due frasi sono state portate a 0,6 s; pause oltre 2,5 s dentro una frase portate a 1,0 s; tagli solo nelle pause e agganciati ai 30 fps; le sue parole non sono state tolte né cambiate. La trascrizione automatica sbaglia su nomi e sigle: la fine pezzo T5 («dell'epoca gotica stessa») e T4b sono lette sulla trascrizione, non riascoltate.
**Tagli proposti per Sara** (non eseguiti, decide lei): nessun taglio di contenuto proposto; la docente improvvisa e il video termina a metà materiale (ultimo argomento: ultime frasi sulle collezioni), segnalato.

## Audio e timbro della docente
Filtro dei bassi 70 Hz, riduzione leggera del rumore, −16 LUFS. Rapporto energia sopra 4 kHz / sopra 100 Hz (dB), originale → pulito:

| Pezzo | originale | pulito |
|---|---|---|
| P0 | -10.1 | -11.8 |
| T1 | -8.7 | -10.2 |
| T2 | -10.4 | -11.7 |
| T3 | -10.8 | -11.6 |
| T4a | -11.6 | -12.2 |
| T4b | -11.0 | -12.0 |
| T5 | -10.3 | -11.4 |
Tutti tra −9 e −20 dB (−10,2 … −12,2). Sincronismo labbra/voce: per costruzione (audio e video tagliati sugli stessi istanti agganciati ai fotogrammi, ritardo audio 0,45 s = anticipo video 0,45 s); **non misurato con strumento**.

## Voci Kore (22) e immagini
Generate dalla master. Normalizzate a −16 LUFS con dissolvenze di 30 ms; bordi 0,0 (controllo master). Le ho trascritte con Parakeet e confrontate parola per parola: scarti solo su nomi/numeri/sigle che la trascrizione automatica rende male (Bayeux, Godefroid de Huy, polonais, bliaud, zeppa, ardesia, numeri in cifre). Non ho riscontrato omissioni certe; due parole («cotta» in RF, «lucco» in M4) mancano a una delle due trascrizioni e presenti nell'altra. **Non verificato all'ascolto:** pronuncia di Bayeux, Godefroid de Huy, champlevé, polonais, bliaud, Francigena, mi-parti, à plat. La master li riascolti.
Acquerelli: 6 (IMG_COPERTINA, CITTA, COLORI, LANA, MIPARTI, PALETTE) della master, interi con margine. Immagini della docente: prese dal suo PPTX alla massima risoluzione, ingrandite con Lanczos + nitidezza; molte originali sono piccole (150–400 px) e restano meno nitide: **difetto residuo da segnalare**. Nessuna immagine dal web.

## Mappe
Le 5 mappe della docente ridisegnate in vettoriale con le sue parole (BES, legenda in alto a destra, riquadro acceso in giallo, mappa intera ferma 4 s). Testi 34–48 px (legenda 20 px). **Titoli = domande scritte dalla chat** (la docente non le ha in forma di domanda): M1 «Che cosa cambia nella civiltà e nella società medievale?»; M2 «Com'è fatto il costume romanico?»; M3 «Come si articola la manifattura della lana?»; M4 «Com'è fatto il costume gotico?»; M5 «Come si ispira la moda di oggi al costume medievale?». La mappa finale (MF) è nostra, costruita con i titoli degli argomenti: «Che cosa abbiamo visto nel costume medievale?». Il controllo al millesimo di una sessione diversa **non è stato fatto** (le mappe sono tabelle di testo, non disegni a mano; nessuna formula o cartamodello in questa lezione).

## Anomalie nel materiale della docente (tenute come le dice lei)
- Slide 2: «Federico II … nel 1211 nominato dal papa» è dentro la frase sul XIV secolo; «terza crociata del 1187» tra gli eventi dell'XI–XII secolo; «università di Bologna 1088», «morte di Matilde di Canossa 1115» riportati come scritti.
- «romanico … tra il IX e il XII secolo» (voce: XI–XII nel titolo dell'argomento, come nel PDF).
- Excel: «rimborsata sul bacino» (forse «rimboccata»); «cum acum» per la maglia; la crosna descritta nel PDF come mantello. Nella domanda 1 dell'Excel il «romanico» e il «IX–XII» come sopra.
- Il PDF ha 2 frasi che la docente non legge (chiusura «L'evoluzione delle forme storiche…» e «Una seconda proposta progettuale…»): non mostrate come card. Altre righe del PDF non trovate nella voce restano come card.
- Voce della docente: per il finale improvvisa e il video si interrompe; ASR poco affidabile sui nomi (Wiligelmo, Antelami, Stephan Janson, Tropario in prosa).
Refusi corretti nelle nostre grafiche: nessuno trovato da correggere oltre agli spazi del PDF (righe spezzate unite); accenti e maiuscole controllati a campione, **non su ogni parola**. Il nome «Bombyx mori» e simili non compaiono in questa lezione.

## Quiz, verifica, compiti
- `quiz_argomenti.json`: 25 domande (5 per argomento, 1 giusta + 3 sbagliate) scritte dalla chat dai fatti della docente; la master le approva.
- `verifica_sbarramento.json`: le 6 domande del suo Excel così come sono (1 giusta + 5 sbagliate), soglia 80% (quindi 5 su 6).
- `compiti.json`: 5 domande del PDF, parole esatte; lette dalla voce COMPITI (una sola voce), uno alla volta, chiusura «Svolgi i compiti qui sotto e premi Consegna…».

## Dispensa, mappe, sottotitoli
- `Ideazione_Lez11_dispensa_A4.pdf`: A4 orizzontale, copertina con sola materia e titolo, poi i fotogrammi del video finale (99 pagine, stesso ordine e grafica), con strato di testo invisibile. Piè di pagina: materia e «Pagina N». Il testo invisibile nelle pagine è quello delle card/frasi (non 1:1 per i grafici).
- `Ideazione_Lez11_mappe.pdf`: copertina con «MAPPE», materia e titolo, poi 6 mappe.
- `.vtt`: 589 cue, costruiti dal testo del PDF/voce Kore con i tempi delle card (testo con i termini corretti del materiale), NON trascrizione automatica del video finale: per questo i tempi dei sottotitoli della docente seguono le card (±1 s). Introduzione della docente: trascrizione automatica, non rivista.

## Difetti noti e cosa NON è verificato
1. **Card non intere (da master):** gli elenchi del PDF (mantello…; cernita…; lavatura…; pellanda…; cotta…; guarnacca…; frasi che finiscono con «:») sono card con iniziale minuscola e «;»: sono le voci elenco della docente, ma il disciplinare chiede frasi intere. Correzione possibile ricodificando solo i pezzi docente (~2 h); la master decide.
2. Mappa del primo argomento e altre occupano parte dello schermo (nodi ≥34 px).
3. 3 carte su 10 controllate sono stime (±2 s) nella parte finale improvvisata (T4b, T5); le altre 7 coincidono con la parola di inizio.
4. Immagini piccole della docente (vedi sopra).
5. Foglio fotogrammi: 24 campioni, non vede le schede brevi; le ho viste solo nelle prove (titolo, ripasso, quiz, verifica in blu a tutto schermo); sigla finale e intro Compiti non riguardate fotogramma per fotogramma.
6. Il quiz dura 4,6 s nel video e la verifica 10,4 s (ingresso): le domande sono interattive nella pagina, come nel modello.
7. Non verificati: lip-sync con strumento, pronuncia dei nomi stranieri, ascolto delle voci.
8. Tempi: consegna oltre le 2 ore e mezza, perché le voci sono arrivate il giorno dopo; i tempi di rendering (~6 h) lo avrebbero comunque superato.

## Correzioni 28/12
Video corretto: `Ideazione_Lez11_Parte1_1080p_v2.mp4` (sostituisce la versione senza suffisso). Durata, fotogrammi (108006), audio, tagli e tempi identici: soste non cambiate, nessun `soste_*.json`.

**Difetto bloccante: riquadro grigio «SEGNAPOSTO IMG_COPERTINA» sulla copertina con il tondo (0:36–0:53).**
- Verificato: vero. Presente dal fotogramma 1082 (36,07 s) al 1606 (53,53 s), più le due dissolvenze.
- Fatto: ricodificato solo il tratto 27,27–60,60 s (1000 fotogrammi, x264 veryfast CRF 19), il resto del video è copia dei dati originali. Nel tratto, la zona del riquadro (x 1140–1860, y 365–935) è stata sostituita con l'acquerello vero `IMG_COPERTINA.png` (ramo voci-<tag>, `scambio/<tag>/img/`), ritagliato attorno alle due figure, intero e con margine, ad alta risoluzione (originale 1376×768, ingrandito a 720 px). Nelle due dissolvenze (entrata e uscita) la correzione è stata miscelata con lo stesso fattore della dissolvenza, per non avere salti. Il tondo della docente, la fascia gialla, il titolo e l'elenco degli argomenti non sono stati toccati.
- Guardati i fotogrammi a 35,3 / 36 / 45 / 53,6 / 53,8 s: nessun segnaposto, figurini interi.
- Audio: flusso AAC copiato senza ricodifica, md5 identico all'originale. Voce, jingle e sincronismo non toccati.
- Misure: 1920×1080, 30 fps, 108006 fotogrammi = 3600,2 s × 30, 214 MB, −16,0 LUFS, picco −1,9 dBTP (invariati, audio identico).
- `controllo_rapido.py` sul v2: **ESITO OK** (nessuna pausa muta, nessun nome nel piè di pagina, nessuna schermata ferma oltre 3 min). Foglio e json in consegna; foglio guardato.
- Non verificato: il controllo separato di un agente diverso (non fatto in questa correzione); le giunture del tratto ricodificato (inizio 27,27 s e fine 60,60 s, su fotogrammi chiave) controllate solo con il conteggio dei fotogrammi, non all'ascolto. `.vtt`, timeline e scheda di pubblicazione: tempi invariati, copiati come `_v2` (il `.vtt` resta quello esistente).
- Nota: l'acquerello grande a destra durante l'introduzione della docente (0:36–0:53) è nuovo rispetto alla versione precedente, dove nella copertina c'era lo stesso disegno più piccolo.
