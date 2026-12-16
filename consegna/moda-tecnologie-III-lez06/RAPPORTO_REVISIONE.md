# RAPPORTO DI REVISIONE · moda-tecnologie-III-lez06

**Materia:** Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · III anno · **Titolo:** Nobilitazione
**Consegna in 2 Parti** (materiale della prof: 57 min di video, 27 pagine PDF, Excel con 12 domande).
**Tempi (§13):** consegnata OLTRE le 2 ore e mezza. Il ritardo viene da più riconsegne interne di audio e quiz (vedi sotto).

## 1. Esito dei controlli (misurati sul video FINALE)
| | Parte 1 | Parte 2 |
|---|---|---|
| File | Tecnologie_Lez6_Parte1_1080p.mp4 | Tecnologie_Lez6_Parte2_1080p.mp4 |
| Durata | 42,9 min | 49,1 min (v2) |
| Formato | 1920×1080, 30 fps | 1920×1080, 30 fps |
| Fotogrammi = durata × 30 | sì (77231) | sì |
| Peso | 193 MB | 247 MB (v2) |
| Volume | −16,4 LUFS | −16,5 LUFS (v2) |
| Picco | −1,9 dBTP | −1,3 dBTP (v2) |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| Schermate ferme oltre 3 min | nessuna | nessuna |
| Nome docente nel piè di pagina | no | no |
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Scatto jingle quiz (`controllo_jingle.py`) | scarto +0,005 s (Q1–Q4) | scarto +0,005 s (Q5–Q7) |

Codifica: x264 veryfast CRF 19, AAC 192k a 48 kHz, una sola codifica. Audio: loudnorm a due passi (−16 LUFS) più limitatore.
Il foglio dei fotogrammi e il json del controllo rapido sono accanto al video: `foglio_fotogrammi_*.jpg`, `controllo_rapido_*.json`.

**Timbro della voce della prof** (rapporto acuti >4 kHz / >100 Hz): originale −10,7 dB; Parte 1 −11,8 dB; Parte 2 −11,7 dB. Dentro il limite (−9…−20).

## 2. Fine di ogni pezzo della prof (§2.2)
| Pezzo | Parte | Fine nel video | Ultime parole | Frase finita |
|---|---|---|---|---|
| intro | 1 | 1:15.2 | …greggio del quale abbiamo parlato nelle precedenti lezioni. | sì |
| prof0 | 1 | 8:13.8 | …a seconda del tessuto con il quale noi ci interfacciamo. | sì (taglio spostato a 459,90 s nel silenzio, dopo la fine della parola) |
| prof1 | 1 | 18:57.9 | …Cromia o sull'irridescenza. | sì |
| prof2 | 1 | 29:15.9 | …le conseguenze | sì (la frase si chiude con quella parola; la prof fa una pausa prima) |
| prof3 | 1 | 39:39.2 | …quelle che noi utilizziamo oggi, in ogni caso. | sì |
| prof4 | 2 | 9:09.2 | …Quindi viene, diciamo, preparato all'imballaggio ultimo. | sì |
| prof5 | 2 | 23:29.0 | …legarsi alla fibra attraverso l'utilizzo di resine polimerizzate. | sì |
| prof6 | 2 | 36:24.3 | …risultato che può essere appunto richiesto. | sì |

Il taglio A2 era a 459,52 s e toglieva l'ultima sillaba di «interfacciamo»: lo ho spostato a 459,90 s, nel silenzio. Inizi: i tagli cadono nelle pause; non ho misurato uno per uno l'attacco di ogni pezzo (non verificato).
Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra due frasi; fermi immagine della prof: nessuno.
Introduzione della prof sopra la copertina: 45 s (massimo 3 minuti).

## 3. Struttura
- **Parte 1** (argomenti 1–4) si chiude con la scheda «Fine della Parte 1». **Parte 2** (argomenti 5–7) si apre con sigla e spiegone della Parte 1 (voce Kore, 4 inserti con immagini).
- Per ogni argomento: titolo con jingle, prof nel tondo con le slide, approfondimento animato con acquerello (voce Kore), pillola di ripasso con jingle, quiz da 5 domande (80%).
- Parte 2 in fondo: glossario, ripasso finale, **verifica di sbarramento con le 12 domande dell'Excel della prof**, sigla finale con avviso diritti.
- **Compiti (v2, 16/12):** arrivati dalla prof il 15/12. Aggiunti in fondo alla Parte 2, dopo la sigla finale: intro «Compiti» di 3,5 s con jingle e voce «Ed ora i compiti», poi una sola voce Kore `L6_COMPITI` con i 5 compiti con le parole esatte della prof, uno alla volta col bordo giallo (tempi presi dalla trascrizione della voce), e la riga finale «Svolgi i compiti qui sotto e premi Consegna…» a voce e sullo schermo. `compiti.json` consegnato (titolo «Compiti · Nobilitazione»: ho tolto «Lezione 6» dal titolo della prof perché nel materiale per lo studente non va il numero di lezione). Il resto della Parte 2 e tutta la Parte 1 non sono stati toccati. File: `Tecnologie_Lez6_Parte2_1080p_v2.mp4`.
- **Nessuna mappa**: il PDF della prof non ne ha. Come da §6 ogni argomento si chiude con la pillola di ripasso. Non c'è il PDF delle mappe.
- Durate: **le due Parti sono sotto i 50 minuti** (42,9 e 47,8; totale 90,7 min). Era sopra i 65, quindi si divide; non si allunga con materiale inventato (§3.6).

## 4. Cosa NON è a posto o NON è verificato (onestà)
1. **Sincronia delle card con la voce.** Gli istanti delle card derivano dalle stime vecchie e dalla nuova trascrizione automatica (118 card su 198 agganciate dalla trascrizione, le altre stimate). Ho confrontato il testo di ogni card con la trascrizione: **circa 25 card su 198 hanno una corrispondenza migliore a più di 4 s** dal loro istante (schede 2, 5, 11, 41, 49, 55, 78, 83, 89, 109, 117, 119, 120, 138, 139, 143, 145, 156, 157, 169, 174, 180, 195, 201, 202). Esempi nel controllo a campione sotto. **Non è corretto:** propongo la riallineazione come miglioria.
2. **Card come voci di elenco.** Molte card sono le voci a elenco del PDF (iniziano con «•», minuscola, chiudono con «;»). Le ho riportate come le scrive la prof (soluzione più fedele). Le regole §4 chiedono frasi intere: da decidere.
3. **Parole lunghe di attesa:** ci sono stati lunghi tratti in cui parla la prof senza una nuova card (fino a circa 100 s tra due card). Ho fatto ruotare l'evidenziazione della parola chiave ogni 12 s. Può esserci **una card sola oltre 60 s** (difetto non bloccante).
4. **Quiz senza voce Kore:** le domande dei quiz e della verifica non hanno voce (restava la quota). Al posto del silenzio c'è un tono di sottofondo molto leggero; ogni domanda ha 5–12 s di lettura. `trans.wav` non è ripetuto fra due domande consecutive.
5. **Verifica:** 12 domande (non 32) perché l'Excel della prof ne ha 12. Ogni domanda ha 1 risposta giusta e 3 sbagliate dall'Excel.
6. **Quiz:** testo e domande approvati dalla master (dal materiale della prof, 7×5). Le 4 risposte sono la giusta più 3 sbagliate del file `quiz.json`.
7. **Immagine dei coloranti (IMG_A3):** sostituita il 13/12 con la v2 della master (senza didascalie). Rifatti `an2` (Parte 1) e l'inserto dello spiegone nella Parte 2; Parti, sottotitoli, dispensa e controllo rapido rifatti (ESITO OK).
8. **Spiegone Parte 2:** il primo inserto (0:59) è su fondo bianco con immagine e una card, non è una scheda blu: possibile difetto non bloccante «scheda di ripasso bianca».
9. **Parole straniere nelle grafiche** (sono termini tecnici della prof, riportati come li scrive): «differential dyeing», «jitter», «devoré», «PBT Elité», «rameuse». La master deve confermare.
10. **Sigla non rispiegata:** «CAD» compare in una card di Parte 2 (circa 32:52) come la scrive la prof, **senza** spiegazione sullo schermo né a voce. Va deciso se aggiungere «CAD, cioè progettazione assistita dal computer».
11. **Foglio dei fotogrammi:** non mostra la fine dei video (ultimi 1–1,5 min) né la legenda delle mappe (non ci sono). Sigla finale e scheda finale non sono quindi verificate sul foglio: le ho viste solo come tracce nel montaggio.
12. **Sincronia labbra-voce:** non misurata numericamente. Video e audio della prof sono tagliati con gli stessi intervalli dal file originale, quindi la sincronia è quella dell'originale. Il file `controllo_finale.py` non ha trovato `quiz.wav` di riferimento (percorso fisso della macchina vecchia); il controllo dei jingle è stato fatto con `controllo_jingle.py` modificato solo nel percorso del file.
13. **Voci Kore:** non le ho riascoltate una per una. Controlli fatti dalla master (`controllo_voci.json`); nel montaggio ogni voce ha dissolvenza di 30–40 ms. Nomi stranieri nelle voci non verificati ad orecchio.
14. **Immagini:** sono gli 8 acquerelli forniti dalla master (1376×768). Nessuna immagine presa dal web. Le pochissime immagini piccole del PDF della prof non sono state usate nei video (le card sono solo testo).
15. **Dispensa:** A4 orizzontale, 74 + 88 pagine, identica al video (ultima schermata di ogni scena), con strato di testo invisibile. Le pagine blu hanno margini bianchi sopra e sotto perché la slide è 16:9. Il nome della prof compare solo nella fascia gialla delle slide, come nel video; copertina e piè di pagina non lo riportano.
16. **Sottotitoli:** costruiti sul video finale dalla trascrizione automatica con le correzioni in `subfix.json` (es. «inabilitazione/mobilitazione» → «nobilitazione», «poliessere» → «poliestere», «quadrigomia» → «quadricromia», «mordensanti» → «mordenzanti»). Non riletti per intero: possono restare errori della trascrizione. Il parlato Kore è distribuito per numero di caratteri, non per parola.
17. **Controllo separato (§11):** fatto da un agente che non ha montato, sul foglio dei fotogrammi e sui json; non ha riscaricato il video. Ha confermato: fondo bianco, schede blu a tutto schermo, piè di pagina senza nome, tondo con fascia gialla, nessuna sovrapposizione, Figtree Bold, titolo esatto. Difetti che ha segnalato: i punti 2, 8, 9, 10 qui sopra.

## 5. Refusi e anomalie nel materiale della prof
- **Corretti nelle nostre grafiche:** frammenti di grassetto spezzati nel PDF («l|avaggi» → «lavaggi»); maiuscole e accenti.
- **Nel parlato (sottotitoli):** vedi punto 16. In particolare la prof dice «mobilitazione» al posto di «nobilitazione» in una frase («La tintura invece è la mobilitazione utile all'applicazione del colore»): nel sottotitolo ho scritto «nobilitazione»; **è una parola diversa dal parlato**, la master deve decidere.
- **Numeri e misure:** riportati come li dice la prof, senza calcoli. Non ho trovato numeri che non tornano, ma non ho rifatto un controllo incrociato completo PDF/voce.
- **Sigle:** ogni sigla delle card è riportata come la scrive la prof; solo «CAD» è senza spiegazione (punto 10).

## 6. Tagli oltre le pause: PROPOSTE (non applicate)
Nessun taglio oltre le pause. Possibili tagli da proporre a Sara (parti del docente con frasi ripetute o digressioni): non ho individuato tagli netti, quindi propongo di **non tagliare**. La lezione dura 90,7 minuti in due Parti, già sotto il minimo di 50 minuti per Parte.

## 7. Controllo a campione card / voce (10 istanti)
2:35.0 card 6: «Queste lavorazioni preliminari richiedono l'impiego massiccio di <b>au…» | voce: «Queste lavorazioni preliminari, ovviamente richiederanno sempre l'utilizzo di un ausiliari»
6:49.2 card 25: «• un bagno acquoso con imbibenti, emulsionanti, detergenti e soda caus…» | voce: «oppure attraverso dei trattamenti che vengono effettuati successivamente. In ogo gli eleme»
14:26.8 card 47: «Una tecnica creativa di grande interesse è la <b>tintura incrociata o …» | voce: «differente delle fibre per riuscire ad ottenere questi effetti bicolore o tricolore.»
22:25.8 card 66: «Il <b>potere migratorio</b> consiste nella capacità del colorante di s…» | voce: «Tonalità cromatica richiesta. Il potere migratorio, invece, va a rivolgersi alla capacità »
26:58.2 card 85: «Gli strumenti impiegati per analizzare e formulare i colori si classif…» | voce: «Per riuscire ad ottenere l'esatta tonalità richiesta del cliente abbiamo bisogno di un'ana»
29:30.1 card 104: «• serpentina per il riscaldamento del bagno;…» | voce: «I sistemi di livello, le pompe, il termometro, la centrifuga, il motore, il quadro elettri»
35:44.5 card 123: «• <b>lavaggio a umido</b>;…» | voce: «Il lavaggio in umido invece ci aiuta ad eliminare residui di colorante.»
39:58.2 card 142: «Per ogni classe di colorante si preparano paste madri altamente concen…» | voce: «Una volta che abbiamo quindi capito quali sono gli ausiliari possibili da utilizzare, andi»
45:17.9 card 161: «• <b>stampa a transfert</b>;…» | voce: «delle tecniche particolari.»
50:15.8 card 180: «Ciascun quadro è rivestito da un fine tessuto a tela denominato burazz…» | voce: «Storicamente in realtà questo burazzo veniva realizzato in seta, in ogni caso oggi comunqu»

Le card 25 e 142 sono in anticipo sulla voce (circa 15 s): sono tra le card segnalate al punto 1.

## 8. File di questa consegna
Video a pezzi da 90 MB con sha256 (`video/`), `.vtt`, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json` (rifatti sul video finale), `quiz_argomenti.json`, `verifica_finale.json`, dispensa A4 (2 PDF), foglio dei fotogrammi e json del controllo rapido. Niente release: nessun video è stato pubblicato.
