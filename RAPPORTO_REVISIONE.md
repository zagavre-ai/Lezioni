# RAPPORTO DI REVISIONE · Offerta gastronomica (Laboratorio dei servizi enogastronomici · Settore cucina)
Tag: alb-cucina-III-IV-lez07 · Prof.ssa Caputi · una sola Parte, 66 min 15 s (3974,9 s), 1920×1080, 30 fps, 229 MB.

## Misure
- Fotogrammi 119 248 = durata × 30. Codifica unica x264 veryfast CRF 19, AAC 192k 48 kHz.
- Volume −16,3 LUFS; picco −2,1 dB (campioni, dopo AAC). Nessuna pausa muta oltre 2,5 s.
- `controllo_rapido.py`: ESITO OK (json e foglio fotogrammi allegati; il foglio è stato guardato).
- Jingle quiz: scarto +0,003 s (un campione AAC) su tutti e 5 i quiz (controllo_jingle.py).
- Timbro del docente (acuti oltre 4 kHz rispetto a oltre 100 Hz), primi 2 min di ogni pezzo: P1A −8,4 dB, P3A −9,2, P5A −8,9; originale −8,7. Un valore è appena fuori dalla fascia (−9) ma identico all'originale: la voce non è alterata.
- Schede di titolo, ripasso, quiz, glossario, verifica: blu scuro a tutto schermo. Piè di pagina solo materia e «Pagina N». Nessun numero di lezione.

## Scelte da confermare (master / Sara)
1. **Una sola Parte** da 66 min 15 s ("circa 65"). Se serve la divisione, si taglia alla fine dell'argomento 3 e si usa lo spiegone (voce S_SPIEGONE già pronta, non montata).
2. **Nome materia** sulla fascia e nei piè di pagina: «Laboratorio dei servizi enogastronomici · Settore cucina» (dal PDF della prof, al singolare). La master ha scritto «Laboratori…» e non ha risposto alla domanda.
3. **Compiti:** la prof non ne ha forniti. Non c'è `compiti.json`, né intro «Compiti».
4. **Quiz**: le 25 domande (5 per argomento) le ho scritte io dal materiale della prof; non risultano approvate. Verifica di sbarramento: 7 domande dall'xlsx della prof, soglia 80 %.
5. **Argomento 5** (legge contro lo spreco): la prof non ha una mappa, si chiude con la pillola. Mappa finale composta dai titoli delle 4 mappe.
6. **Titoli delle mappe**: nei file della prof non sono domande; ho scritto io le domande con le sue parole.
7. Argomento 3 e 4 non sono divisi come in PDF: segue l'ordine del parlato.

## Tagli del docente: fine di ogni pezzo (tutti su frase intera)
| Pezzo | Fine nel video (min:s) | Fine nell'originale (s) | Ultime parole | Frase finita |
|---|---|---|---|---|
| D1a | 8:44 | 459.1 | …dei peperoni, del cacao ma anche dei fagioli. | sì |
| D1b | 13:40 | 702.5 | …quelli che potevano essere grassi di origine animale. | sì |
| D2a | 20:39 | 996.4 | …di gastronomia, di abitudini alimentari e di evoluzione. | sì |
| D2b | 29:10 | 1461.2 | …riferimento solo all'ambito domestico ma anche alla ristorazione. | sì |
| D3a | 34:24 | 1649.9 | …tecniche di sottovuoto e abbassando ovviamente i costi. | sì |
| D3b | 38:24 | 1848.9 | …quale vengono poi aggiunte salse o vegetali differenti. | sì |
| D4a | 45:46 | 2159.2 | …d'oliva o il cioccolato, in una polvere naturale. | sì |
| D4b | 56:37 | 2775.0 | …essere la scelta alimentare ma anche nell'alimentazione stessa. | sì |
| D5a | 62:32 | 3011.8 | …la nostra salute ma anche quella del pianeta. | sì |

Tagli interni nelle pause, nel punto più silenzioso entro 40 ms. Nessuna pausa del docente accorciata oltre i casi sopra 1,2 s: le pause lunghe sono poche, il risparmio è trascurabile.
**Tagli proposti (decide Sara):** nessun taglio di contenuto. Il materiale della prof dura 50 min, quindi la lezione sfora di poco i 65 min.

## Anomalie nel materiale della prof (non toccate nell'originale)
- «La colazione (pranzo)» e «pranzo serale» nel PDF: riportati come sono.
- La prof dice «19492» (anno/numero poco chiaro): non ripetuto in grafica.
- Parlato con termini storpiati dal riconoscimento (es. «World Feud Cusing»): corretti nei sottotitoli con «World Food Cuisine».
- Il tondo della prof è di soli ~60 px nel video originale a 480p: ingrandito risulta morbido (limite della sorgente).

## Refusi corretti nelle nostre grafiche, sottotitoli e dispense
oms → OMS; italia → Italia; ferran adrià → Ferran Adrià; el bulli → El Bulli; °c → °C; n2o → N₂O; Trinium → triclinium; Tylevent → Taillevent; gerificazione → gelificazione; Hervé This (nome come nel PDF). La master li ricontrolla.

## Immagini
Solo i 12 acquerelli generati dalla master (`immagini.json`, tutti «OK»), 1376×768. Niente immagini dal web, niente foto di persone. Le due immagini `_v2` (dispensa B, sifone D) non erano arrivate: `IMG_B_dispensa` e `IMG_D_sifone` hanno scritte inglesi e non sono usate.

## Cosa NON è verificato
- Controllo severo con agente separato: **non fatto**; vale il controllo rapido (§11).
- Sottotitoli del docente da riconoscimento vocale con correzioni di termini: non riletti per intero.
- Le card sono le frasi del PDF della prof (non il parlato esatto), allineate al parlato. Una card inizia con un pronome che continua la precedente («Essa rappresenta…»).
- Sincronia labbra/voce: tagli quantizzati a 1/30 s; scarto non misurato a pezzo con strumento dedicato.
- Una card può restare oltre 60 s (non bloccante).
- Dispensa e PDF mappe: generati, controllati a campione; testo invisibile presente.
- Ritardo: la lezione ha superato le 2 ore e mezza.

## Aggiornamento 28/12 · Coda «Compiti» (Parte 1, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i 5 compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i 5 compiti sono quelli di `mappe/compiti_cucina_tecnologie.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 67:36.2, fotogrammi 121684 (= durata × 30), 246 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -16.3 LUFS, picco -2.1 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte1.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.
