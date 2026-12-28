# Rapporto di revisione · Ideazione, progettazione e industrializzazione dei prodotti di moda · Il costume mesopotamico

Tag `moda-ideazione-III-IV-lez01`. Montata da zero nel modello Gonna. Due Parti.

## Struttura
- **Parte 1** (53 min 44 s): sigla, copertina, argomenti 1–7.
- **Parte 2** (26 min 44 s): sigla, spiegone dei 7 argomenti della Parte 1, argomenti 8–9, glossario, ripasso finale, verifica di sbarramento, sigla finale.
- La lezione dura 80 minuti: si divide dopo l'argomento 7. La Parte 2 è sotto i 50 minuti: va bene, non si allunga.
- Ogni argomento: titolo con jingle, prof nel tondo con slide a card intere, approfondimento animato (voce Kore), pillola di ripasso, quiz da 5 domande.

## Misure
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 3224,24 s | 1604,07 s |
| Fotogrammi | 96727 (= durata × 30) | 48122 (= durata × 30) |
| Peso | 213 MB | 141 MB |
| Volume | −16,5 LUFS | −16,6 LUFS |
| Picco | −1,3 dBFS | −1,3 dBFS |
Formato 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica.

Controllo rapido (`controllo_rapido_*.json`) e foglio dei fotogrammi sono accanto ai video: vedi l'esito in fondo.

## Voce della prof
- Timbre (acuti sopra 4 kHz meno volume sopra 100 Hz): montato = originale, differenza 0,0 dB in tutti i 9 pezzi. I valori vanno da −7,7 a −9,2 dB. Sette pezzi su nove (da −7,7 a −8,9) sono più chiari del limite −9 già **nell'originale**; solo Copricapi (−9,2) e Persiani (−9,1) sono nell'intervallo. La pulizia non cambia nulla: la voce è come l'originale e non è rovinata (sotto −25 dB). La master decide se il limite −9 vale per questa registrazione.
- Tagli: tabelle di inizio e fine di ogni pezzo in `tagli1.md` e `tagli2.md`. Tutti i pezzi cominciano con la maiuscola e finiscono con il punto. Verifica fatta sulla trascrizione automatica.
- Pause della prof oltre 1,2 s accorciate a 0,6 s, solo tra due frasi.
- **Argomento 9**: nel finale la prof improvvisa per 115 s con una sola card. Ho diviso il pezzo dopo la frase «…alle altre popolazioni.» (fine frase, nel silenzio). In mezzo l'approfondimento e un ponte con la voce «Torniamo dalla professoressa». Schermata fissa più lunga ora: 66 s.
- Schermata più lunga negli altri pezzi: 74,5 s (argomento 4). Nessuna oltre i 90 s.

## Anomalie e refusi nel materiale della prof
Corretti solo nelle nostre grafiche:
- «classification» → «classificazione»; «a.C..» → «a.C.»; «kaunakes» → «kaunakès»; «1.02» e «1.83 metri» → «1,02» e «1,83 metri».
Da portare a Sara, lasciati come li dice la prof:
- Statua della moglie di Gudea datata «XII secolo a.C.» (forse XXII).
- «Giove» nel testo; «330 a.C.» con doppio punto nel PDF.
- Frasi del PDF che la prof non legge (nessuna card): cuneiforme (3), 48, 50, Meskalamdug (73), strada reale (133), arte persiana (139–141), 165.
- Il file Excel contiene un disegno (drawing1.xml) non controllato.

## Immagini
- Del PDF: piccole, ingrandite con Lanczos e nitidezza (p08, p10, p12, p14, p20, p26, p28, p31_2). Non sono perfette.
- Acquerelli della master: tutti 1376×768. **IMG_KAUNAKES3** mostra tre abiti frangiati che sembrano femminili, non chiaramente le gonne semplice/nobile/talare: da controllare.

## Cosa NON c'è
- **Mappe**: il PDF della prof non ne ha. Non le ho inventate. Mancano anche il PDF delle mappe e la mappa finale. Gli argomenti chiudono con la pillola.
- **Compiti**: nessun compito nel materiale. Niente `compiti.json`, niente intro «Compiti».
- **Sigla**: la nota della master del 19/12 parla di «Sigla di Psicologia». Ho usato la sigla di Ideazione (`Sigla_Ideazione_progettazione_moda_15s.mp4`).

## Verificato e NON verificato
Verificato: frame, volume, peso, timbre, tagli (con la trascrizione), schermate ferme, controllo rapido.
**Non verificato in modo indipendente**:
- sincronia labbra: per costruzione (stessa sorgente, scarto ≤ 0,033 s), senza misura separata;
- tempi delle card: allineamento automatico con trascrizione, nessun controllo a 10 punti;
- sottotitoli: automatici con una mappa di correzione dei termini, non riletti;
- trascrizione della prof con errori (es. «Zigorat», «standardo di Urra»): le grafiche usano le grafie del PDF;
- il controllo del §11 non è stato fatto da un agente separato.
La dispensa A4 (127 pagine, testo invisibile) è quella del video; il ponte «Torniamo dalla professoressa» e le schede della Parte 2 senza slide non hanno pagina.

## Tagli proposti (decide Sara)
Nessun taglio extra fatto. Si può accorciare la chiusura a braccio dell'argomento 9 (circa 66 s dopo il ponte).

## Esito del controllo rapido
- Parte 1: **ESITO OK**. Parte 2: **ESITO OK**. Nessun errore (pause mute oltre 2,5 s tolte accorciando le schede quiz e verifica).
- Ho guardato i due fogli dei fotogrammi. Ho corretto una sovrapposizione immagine/testo nello spiegone dell'argomento 7.
- Il controllo l'ha fatto la stessa chat che ha montato: nessun agente separato (§11).
- Per ricomporre i video: `cat Ideazione_Lez1_ParteN_1080p.mp4.parte_* > Ideazione_Lez1_ParteN_1080p.mp4` e `sha256sum -c`.

## Aggiornamento 28/12 · Coda «Compiti» (Parte 2, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i compiti sono quelli di `mappe/compiti_altre_lezioni.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 27:51.4, fotogrammi 50142 (= durata × 30), 146 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -16.6 LUFS, picco -1.3 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte2.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.
