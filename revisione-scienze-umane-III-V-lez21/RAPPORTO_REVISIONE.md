# RAPPORTO DI REVISIONE · Scienze umane · «La ricerca in antropologia» (Prof. Giorgio Mazzotti)
Ramo `revisione-scienze-umane-III-V-lez21`. Etichette: **M** = misurato, **S** = visto sul foglio dei fotogrammi, **NV** = non verificato.
Video: `Scienze_umane_Lez21_Parte1_1080p.mp4` a pezzi da 90 MB (`.parte_NN`), sha256 nel file `.sha256` (si ricompone con `cat *.parte_* > Scienze_umane_Lez21_Parte1_1080p.mp4`).

## 0. Cose da guardare per prime
1. **Voce P1_PILLOLA difettosa.** La voce ricevuta diceva a voce, nei primi 17 s, le istruzioni di stile («…per studenti BES e DSA, dizione italiana cristallina…»). Ho tagliato i primi 17,45 s (resta la parte buona). Nell'ultima frase la voce **non dice «metodi adeguati»** («la vita a stretto contatto con la popolazione, per raccogliere ed elaborare i dati»), mentre la riga sullo schermo lo scrive. Richiesta alla master la rigenerazione `P1_PILLOLA_R2`: se arriva, cambio solo il pezzo PIL1.
2. **C_COMPITI**: nel quarto compito manca la parola «Esponi» (la voce dice «Quarto compito. L'articolazione dei tre settori…»). La scheda a video riporta il testo esatto del prof. La master deve ascoltare e decidere.
3. **Slide già vista in due argomenti (§5):** da 468 s del video del prof (inizio Argomento 2) il prof torna a rileggere i «tre pilastri» (slide dell'Argomento 1). Ho rimesso quella slide per 13 s, perché il prof sta dicendo quelle parole; è una ripetizione voluta.
4. **Slide nostra per la monografia** (Argomento 3, da 879 s del video del prof): il prof parla della monografia ma nel suo PDF non c'è una slide su questo. Ho fatto una slide con tre card che riportano frasi dette da lui (dalla trascrizione, che ha errori: da ricontrollare, soprattutto «Clifford Geertz»).
5. **Pronunce da ascoltare** (la mia trascrizione delle voci sente «Griot» per Griaule, «Taylor/Fraser» per Tylor/Frazer, «mdea 01»): `A1_APPROF`, `A4_APPROF`, `P4_PILLOLA`, `C_COMPITI` (Bronisław, photovoice).
6. **Una sola mappa**: è quella del prof (una sola per la lezione), messa prima del glossario. Il testo della voce «caratterizzata da il lavoro sul campo» segue i riquadri del prof («è caratterizzata da» + «il lavoro sul campo»): non è un refuso nostro. Il quarto compito del prof nel PDF non ha il punto finale: riportato come nell'originale.

## 1. Struttura e Parti
Lezione di 22 minuti del prof: con le aggiunte il video dura **33,95 min** (§3.6: sotto 50 minuti va bene, non si allunga). **Una sola Parte.** Ordine (timeline_Parte1.json): sigla (quella della master), copertina con voce di benvenuto (senza riquadro del prof), introduzione del prof 43 s, argomenti (voce Kore), per ognuno dei 4 argomenti titolo+jingle / prof con slide / approfondimento animato (5 in tutto: due nell'argomento 3) / pillola (jingle repaso) / quiz da 5 domande, poi mappa del prof, glossario (10 voci), ripasso finale, verifica di sbarramento, sigla finale con avviso diritti, intro «Compiti» e compiti letti da Kore.

## 2. Misure sul video finale (M)
| | |
|---|---|
| Formato | 1920×1080, 30 fps |
| Durata / fotogrammi | 2037,13 s / 61 114 = durata × 30 |
| Peso | 311 MB |
| Volume / picco | −15,8 LUFS / −1,2 dBTP |
| Pause mute > 2,5 s | nessuna |
| Schede con fasce / nome del docente nel piè di pagina | nessuna / nessuno |
| Schermate ferme > 3 min | nessuna |
| `controllo_rapido.py` | **ESITO OK** (json e foglio nel ramo) |
| Scatto jingle Quiz (controllo_jingle) | Q1–Q4 a +0,000 s |
- **Timbro della voce del prof** (energia sopra 4 kHz rispetto a quella sopra 100 Hz; originale → finale, M): D0 −17,6→−16,7; D1 −16,3→−15,3; D2 −18,0→−16,8; D3a −17,4→−15,9; D3b −17,7→−16,2; D4 −18,9→−17,6 dB. Tutti tra −9 e −20.
- **Audio del prof:** filtro dei bassi (70 Hz), riduzione leggera del rumore (afftdn nr=6), poi sul mix finale un compressore leggero e loudnorm (−16 LUFS, TP −1,5). Pause oltre 2,5 s accorciate a 1 s (nessuna esisteva tra le frasi tranne una).
- **Bordi voci Kore** (ultimi 50 ms, M): tutte 0,000 (P1 dopo il taglio: inizio 0,0006). Nel montaggio dissolvenza di 30 ms. 
- **Trascrizione delle voci (confronto parola per parola con il testo, M):** somiglianza 0,92–1,00. Differenze solo di forma: numeri e sigle sentiti come cifre («01», «70»), «video lezione», nomi stranieri (vedi §0). Difetti veri: P1 e C_COMPITI (§0).
- **Webcam:** riquadro 4:3 (412×309 a x=1428, y=148) ricavato dal ritaglio 4:3 dell'originale (180×135 px) ingrandito 2,3 volte con lanczos, leggero antirumore e nitidezza, ombra grigia, fascia gialla «Giorgio Mazzotti / Prof. di Scienze umane». Il riquadro compare solo quando il prof parla (mai nella copertina animata né nell'introduzione Kore).
- **Sincronia labbra-voce: NV come misura.** I pezzi sono tagliati con lo stesso trim su video e audio dello stesso file (stessi tempi), quindi per costruzione lo scarto è 0; non ho fatto la correlazione.
- **Fermi immagine del prof (freezedetect): NV**; il video del prof è continuo (webcam in movimento), i tagli per le pause lunghe sono salti di montaggio.
- **Risoluzione:** il video originale del prof è 1092×614; la webcam è molto piccola nell'originale (245×136 px): l'immagine del prof è per forza morbida. Nessuna foto di persone reali né immagini esterne usate: tutte le grafiche sono nostre (testo e forme).
- **Controllo separato (agente che non ha montato):** nessun difetto bloccante; osservazioni: etichette delle frecce nella mappa (34 px, vicine al bordo destro), testo delle card degli approfondimenti 36–40 px, scheda del testo «da il»: vedi §0. Non ha potuto verificare labbra, timbro, bordi (misurati qui sopra).

## 3. Pezzi del prof: inizio e fine (M, trascrizione automatica; minuto nel video finale)
| Pezzo | Inizio | Prime parole | Fine | Ultime parole | Frase finita? |
|---|---|---|---|---|---|
| D0 | 0:25 | «Buongiorno e benvenuti alla lezione La…» | 1:08 | «…dubbi si sta parlando delle altre culture, no?» | sì |
| D1 | 1:40 | «Benissimo, il problema è definire la…» | 7:10 | «…adeguati di raccolta, elaborazione e sintesi dei dati.» | sì |
| D2 | 8:47 | «Raccomandava di imparare la lingua locale.…» | 13:34 | «…liberandosi dai propri pregiudizi e schemi mentali etnocentrici.» | sì |
| D3a | 15:13 | «La seconda tappa della ricerca è…» | 18:31 | «…ad una spiegazione globale e ricca di sfumature.» | sì |
| D3b | 19:18 | «Tecniche di ricerca qualitativa e azione,…» | 23:23 | «…affrontare problemi reali, contribuendo direttamente al cambiamento sociale.» | sì |
| D4 | 25:02 | «Parte del nostro ragionamento, il percorso…» | 28:04 | «…più importanti inglese, francese, arabo e ovviamente cinese.» | sì |

## 4. Slide, card, mappa, quiz, verifica, compiti
- Slide del prof rifatte nel modello (fondo bianco, card a 40 px intere, massimo 3 per slide, bordo giallo e pallino alla frase in corso, altre card attenuate, parole chiave nella colonna destra, piè di pagina «Scienze umane · Pagina N»). I punti di accensione sono stati scelti a mano dalla trascrizione, non misurati a ±1 s con 10 controlli: **NV**.
- Mappa del prof («Quali sono le caratteristiche della ricerca in antropologia?») ridisegnata in vettoriale nello stile BES con legenda, costruita ramo per ramo con la voce, ferma 4 s alla fine. Parole identiche al prof.
- Quiz: 4×5 domande scritte da me dal materiale del prof (`quiz_argomenti.json`, ognuna con la frase di riferimento): **da approvare dalla master**. Verifica: le 10 domande del test Excel del prof (`verifica_finale.json`), soglia 80% gestita dal player: `t_verifica` = 1928,5 s, `t_compiti` = 1943,1 s (in `scheda_pubblicazione_Parte1.json`). `compiti.json`: 4 compiti del prof.
- Sigle spiegate: M-DEA/01 sempre scritta con «cioè discipline demoetnoantropologiche».
- Sottotitoli `.vtt`: costruiti dalla trascrizione originale mappata sui tempi del video finale (tagli noti), con correzione dei nomi (Malinowski, Tylor, Frazer, Griaule, Lévi-Strauss, Geertz, photovoice…). Possono restare errori della trascrizione automatica: NV.
- Dispensa A4 (15 pagine) e PDF mappe (2 pagine) con copertina solo materia + titolo (+ «MAPPE») e strato di testo invisibile.

## 5. Cosa non è stato verificato
Sincronia labbra misurata, fermi immagine, accensione delle card a ±1 s sui 10 punti, pronuncia dei nomi stranieri (nessuno ha ascoltato le voci), «già visto» a parte i casi del §0, qualità dei refusi nella trascrizione del prof.
