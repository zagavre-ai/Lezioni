# Rapporto di revisione · Il costume egeo (Ideazione, progettazione e industrializzazione dei prodotti di moda)

Tag `moda-ideazione-III-IV-lez04` · Parte 1 (unica) · modello «Gonna» · stato: REVISIONATA (in attesa di controllo della master).
Il video è in `Ideazione_Lez4_Parte1_1080p.mp4.part00/01` (si ricompone con `cat`), sha256 in `SHA256.txt`.

## 1. Misure sul video finale
| Controllo | Esito |
|---|---|
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz |
| Durata / fotogrammi | 2663,07 s (44,4 min) · 79 892 fotogrammi = durata × 30 ✓ |
| Peso | 163 MB (sotto i 400 MB) |
| Volume | −16,6 LUFS (richiesto −16 ±1) · picco −1,1 dBTP (≤ −1; margine stretto) ✓ |
| Controllo rapido | `controllo_rapido.py` → **ESITO OK**, nessun errore, nessuna pausa muta oltre 2,5 s, nessuna schermata ferma oltre 3 min, titolo in copertina 2/2 parole |
| Scatto del jingle del quiz | Q1–Q4: scarto +0,010 / +0,011 / +0,011 / +0,011 s rispetto a inizio scheda + 0,5 s (limite del controllo 0,05 s) |
| Slide più lunga del docente | 75,0 s (D2a e D4b); mai oltre 90 s |
| Sincronia voce-pezzi | audio e video di ogni pezzo hanno la stessa durata esatta (frame × 1/30) |

## 2. Struttura (timeline_Parte1.json)
sigla (15 s) · copertina con benvenuto · 4 argomenti, ciascuno con titolo + jingle, docente nel tondo con slide, approfondimento animato (Kore), ponte «Torniamo dalla professoressa», mappa del docente costruita ramo per ramo, ripasso con `repaso.wav`, quiz da 5 domande · glossario (11 termini) · ripasso finale (4) · verifica di sbarramento (80%) · sigla finale con avviso dei diritti · intro «Compiti» con jingle · compiti letti da Kore (5 compiti + frase finale).
Approfondimenti animati: 5 (A1, A2a, A2b, A3, A4); l'argomento 2 ne ha due, uno dopo D2a e uno dopo D2b.

## 3. Tagli del docente (tabella inizio/fine di ogni pezzo)
Controllati sulla trascrizione automatica (non ascoltati uno a uno).
| Pezzo | Da | A | Prime parole | Ultime parole | Frase intera |
|---|---|---|---|---|---|
| D1 | 0:01,1 | 5:05,3 | «Passiamo quindi all'evoluzione storica e sociale e» | «…maggiormente utilizzati per le corazze e le cintura.» | sì |
| D2a | 5:05,7 | 14:47,6 | «Andiamo a vedere quindi quello che è» | «…viene molto utilizzato per le cerimonie religiose.» | sì |
| D2b | 14:47,8 | 18:53,5 | «Andiamo quindi ad interfacciarci un po' con» | «…mantellina e una larga pasta decorata a meandro.» | sì |
| D2c | 18:53,9 | 21:52,0 | «La statuetta, diciamo, in terracotta policroma, che va» (la trascrizione automatica scrive «interrocotta») | «…mentre i capelli vengono lasciati sciolti sulle spalle.» | sì |
| D3 | 21:52,7 | 25:42,6 | «Per quanto riguarda invece la civiltà micenea,» | «…o diciamo bracciali utili per entrambi i sessi.» | sì |
| D4a | 25:42,7 | 27:38,5 | «La natura invece bellicosa della società micenea» | «…nel momento in cui abbiamo già mostrato questa.» | sì |
| D4b | 27:39,1 | 28:54,1 | «Differenza di religione proprio tra la» | «…di quella data popolazione.» | sì |
(minuti = tempo sul video originale; le parole sono quelle della trascrizione automatica, che sbaglia qualche grafia.)

Pause accorciate (solo tra due frasi, pausa oltre 1,2 s → circa 0,6 s): D2a 2, D2b 2, D2c 2, D4a 1; D1, D3, D4b nessuna. Le parole non sono state toccate. Nessun fermo immagine del docente.

**Tagli che propongo (non fatti, decide Sara):** D4b dura circa 75 s con una sola immagine (Vaso dei guerrieri) e D2a quasi 10 minuti: se Sara vuole una lezione più serrata si possono accorciare, ma non ho ascoltato i passaggi per proporre tagli precisi.

## 4. Voce del docente: timbro
Rapporto energia sopra 4 kHz / sopra 100 Hz, originale → montato (limite −9…−20 dB, sotto −25 la voce è rovinata):
D1 −16,6 → −17,9 · D2a −16,2 → −17,1 · D2b −16,6 → −17,4 · D2c −15,5 → −16,6 · D3 −17,2 → −18,1 · D4a −17,3 → −18,2 · D4b −16,5 → −17,7.
Tutti dentro il limite; scarto massimo 1,3 dB (filtro dei bassi leggero + riduzione leggera del rumore).

## 5. Voci Kore e immagini della master
- 17 voci: confrontate parola per parola con `testi_voci.json` (trascrizione + confronto; numeri e date, es. millequattrocento, milleottocentosettantasei, quarantadue virgola sette, coincidono). Rapporto di somiglianza 0,80–1,00; le differenze sono solo grafie della trascrizione (Knosso, peloponeso, a.C.). Bordi: ampiezza negli ultimi/primi 50 ms = 0,0 su tutte.
- **Non verificato:** la pronuncia dei nomi stranieri e latini (Cnosso, tholos, volants, Lineare A/B, Heinrich Schliemann) non è stata ascoltata da me: la trascrizione automatica non basta per dirlo. La master deve ascoltarli.
- Acquerelli: 10 consegnati, tutti interi e senza tagli. Ritagliati sul contenuto con margine (non tagliano il soggetto). **9 usati su 10: `IMG_DONNA_MICENEA` non è stata usata** (nessuna scheda la richiede; il disegno ha una gonna a volants più minoica che micenea).
- Nessuna immagine presa da Wikimedia Commons (nessuna fonte esterna). Le immagini del docente sono quelle estratte dal suo PDF, ingrandite con filtro di qualità (non sono ad alta risoluzione nativa: alcune sono piccole, difetto non bloccante).

## 6. Refusi e anomalie nel materiale del docente
**Corretti nelle nostre slide e dispensa:** «a.C..» → «a.C.»; «42.7 cm» → «42,7 cm»; «2.20 metri» → «2,20 metri»; iniziali maiuscole e punteggiatura delle card.
**Lasciati come dice il docente (la master li porta a Sara):**
1. PDF: «leoni d'oro di 3 metri» per la Porta dei Leoni (a Micene i leoni sono di pietra).
2. Mappa 3 dice «bicolori», il PDF «multicolori»: nella voce Kore ho messo «bicolori» come la mappa.
3. PDF «13° secolo a.C.» (lasciato così nella card).
4. Le prime frasi del PDF (musei, bibliografia) e altre 15 frasi non sono dette dalla prof: niente card (frasi 1–4, 19–23, 52, 87, 94, 103–105 del mio elenco).
5. Le mappe del docente non hanno la domanda come titolo: ho scritto «Che cosa sappiamo della civiltà cretese?», «Com'era l'abbigliamento della civiltà minoica?», «Com'erano la civiltà micenea e il suo costume civile?», «Com'era l'equipaggiamento militare miceneo?» (con le sue parole).
6. Nei sottotitoli «omominoico» (D2a, vicino ai «primi palazzi») è una parola che la trascrizione non risolve: da ricontrollare all'ascolto.
7. La webcam originale è 852×480: il tondo di partenza è di circa 61 px, ingrandito a 256 px (4,2×). È al limite della nitidezza; la regola dice «al massimo circa 2 volte il tondino originale»: **non rispettata alla lettera**, l'ho tenuto leggibile.

## 7. Cose da decidere o ricontrollare (master)
- **Quiz di 5 domande per argomento** (`quiz_argomenti.json`): scritti da me dal materiale, **non ancora approvati dalla master**.
- Verifica di sbarramento: dal test Excel del docente (5 domande, 1 giusta + 5 sbagliate), «42.7 cm» → «42,7 cm».
- Compiti: le 5 domande testuali del PDF dei compiti (`compiti.json`).
- La «mappa finale della lezione» non c'è: il docente non ha fatto una mappa unica; il ripasso finale riusa le 4 mappe, argomento per argomento.
- Sottotitoli `.vtt`: docente dalla trascrizione automatica con correzioni dei termini; voci Kore dal testo originale (perizoma, volants, Micene, micenea, cretese, egeo): non riletti riga per riga.

## 8. Dispensa e mappe
`Dispensa_Il_costume_egeo.pdf` (A4 orizzontale, 79 pagine, identica al video, con testo invisibile selezionabile; piè di pagina materia + pagina, niente nome del docente fuori dalla fascia gialla). `Mappe_Il_costume_egeo.pdf` (copertina con «MAPPE» + 4 mappe vettoriali ridisegnate con legenda BES).
**Non verificato:** l'ordine di lettura del testo invisibile con uno screen reader.

## 9. Cosa NON è stato verificato
- Labbra/voce entro 0,04 s: non misurato (pezzi tagliati dalla stessa sorgente, audio e video con gli stessi tagli; per costruzione in sincrono).
- Ascolto del parlato del docente e delle voci Kore: solo trascrizione automatica e misure.
- Controllo del vettoriale al millesimo delle mappe (4× su tutta la figura, rette 1,5 px, curve 2 px): il confronto è stato visivo da parte di chi le ha disegnate; **il controllo di una sessione diversa va fatto dalla master**.
- Il controllo §11 «agente separato»: vedi sotto.

## 10. Controllo §11 (agente separato)
Vedi `CONTROLLO_SEPARATO.md` (esito, difetti trovati e correzioni, tabella dei 10 punti).

## 10 bis. Correzioni dopo il controllo separato
Ripasso finale con la mappa a tutto schermo (scritte leggibili); sottotitoli estesi alle voci Kore (726 cue, fino a 44:21, senza sovrapposizioni); tabella dei 10 punti card in `CONTROLLO_SEPARATO.md`.
**Tondo:** nella lezione 1 approvata (stesso modello) il tondo è circa la metà del mio (≈ 136 px contro 256 px a 1920×1080). Qui è più grande e quindi più nitido ma ingrandito 4,2× dall'originale 852×480; la regola dice «al massimo circa 2×». Non corretto: servirebbe rifare tutti i pezzi della prof. Decide la master.
Le copertine di dispensa e mappe sono identiche alla copertina del video (con sottotitolo e argomenti), come chiede §9.

## 11. Tempi
Consegna oltre le 2 ore e mezza: la lezione ha dovuto attendere voci e acquerelli, generati dalla master a distanza di giorni; il primo push era finito per errore su un ramo locale sbagliato e la master non lo vedeva.
