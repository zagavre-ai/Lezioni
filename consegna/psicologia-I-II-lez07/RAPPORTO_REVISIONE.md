# RAPPORTO REVISIONE · Psicologia · «Il metodo di studio» · Parte 1 (unica)

Docente: Prof. Giorgio Mazzotti (solo nella fascia gialla). Tag: psicologia-I-II-lez07.

## Misure
- File `Psicologia_Lez7_Parte1_1080p.mp4`: 1920×1080, 30 fps, 74503 fotogrammi = durata × 30 (41,39 min), 195,4 MB (sotto 400), x264 veryfast CRF 19, AAC 192k 48 kHz. Consegnato a 3 pezzi da 90 MB + sha256 (anche del file intero).
- **controllo_rapido.py: ESITO OK** (arrivato in fondo, ultimo giro sul file consegnato). LUFS −16,1; picco −1,3 dBTP; nessuna pausa muta oltre 2,5 s; nessun nome del docente nel piè di pagina; nessuna scheda con fasce; nessuna schermata ferma oltre 3 min; titolo copertina 2/2 parole.
- controllo_jingle.py: scatto quiz Q1–Q4 e verifica QV a +0,5 s dall'inizio della scheda, scarto +0,005 s (OK, tutti e 5).
- Timbro (acuti >4 kHz rispetto a >100 Hz): −16,7 dB, originale −18,2 dB (dentro −9…−20). Misurato sull'audio ripulito, non rimisurato sul file finale.
- Foglio fotogrammi aperto e guardato (24 fotogrammi).

## Difetti trovati e corretti prima della consegna
1. Picco true-peak +0,8 dBTP (sigla) → sigla abbassata e limitatore: ora −1,3.
2. 8 pause mute da 4,6 s su mappe e intro Compiti → sottofondo del jingle `repaso` nel finale delle mappe e jingle sull'intro Compiti: ora nessuna oltre 2,5 s (restano 2,47 s sulle schede quiz, sotto soglia).
3. Titolo della slide «Il supporto della tecnologia e della rete» andava a capo sopra la prima card → corpo ridotto (58 px); dispensa rigenerata.
4. Pillola di ripasso 1: quinta riga tagliata in basso → corpo 36 px, larghezza 1680; ripetuto su tutte le pillole.
Residui noti: nessuno.

## Tabella fine pezzi del docente (originale, minuto:secondi)
Vedi `tabella_fine_pezzi.md`. Fine su frase intera dalla trascrizione automatica per tutti i pezzi; l'unica senza punto nella trascrizione è la fine dell'introduzione («…di apprendimento eccetera»: pausa lunga dopo, fine in silenzio ≥0,3 s). **Non ho riascoltato i tagli a orecchio.** I tagli di riordino: 12:45–13:53 (organizzazione del tempo, detta prima) spostato nell'argomento 3; tolta «Torniamo pure indietro» (0,9 s).

## Cosa NON è stato verificato
- Controllo di un agente separato (§11): **non fatto**; il controllo rapido e il foglio li ho guardati io che ho montato.
- Sincronia labbra/voce misurata: **no**. Video e audio del docente sono tagliati con gli stessi intervalli dallo stesso originale.
- Ascolto delle voci Kore: non possibile. Il controllo della master dice somiglianza ≥ 0,81 (più bassa PIL1 0,814); bordo_fine 0,0.
- Pronuncia: la trascrizione ha sentito «Gerón Brunner» per Jerome Bruner → **da ascoltare e rigenerare se sbagliata**.
- Voce AP3 dura 63 s (oltre i 60 s); AP2 59 s.
- Sottotitoli: solo voce del docente (469 cue), termini corretti dal materiale; non riletti riga per riga.

## Anomalie e refusi
- «fake news» tenuto come lo dice il docente (termine suo). «méthodos» con accento scritto nelle slide.
- Termini corretti dalla trascrizione: Jerome Bruner, Cartesio, metacognizione, Joseph Novak, méthodos, svista, guru, affidabilità.
- Webcam sorgente 1092×614: il riquadro del docente è ingrandito 2,2×, quindi poco nitido (nessun file migliore).
- Argomento 4: il docente non ha una mappa → chiuso con la pillola di ripasso. Mappe usate: 4 per argomento (1–3) + 3 di sintesi come mappa finale, tutte del docente.
- Compiti: nella voce Kore lette con «o» dove sul foglio c'è «/».
- Quiz scritti da me dal materiale del docente (Q1–Q4, 5 domande); verifica = 10 domande del test Excel, soglia 80%. Vanno approvati dalla master.
- Nessuna immagine esterna usata: nessuna fonte Wikimedia da citare. Nessuna foto di persone reali.
- Introduzione del docente: 70 s (sotto i 3 min). Lezione 41 min con il solo materiale suo: non allungata.

## File
video a pezzi + sha256, .vtt, timeline_Parte1.json, scheda_pubblicazione_Parte1.json (con verifica), compiti.json, quiz_argomenti.json, dispensa A4 (17 pag., testo invisibile), mappe A4 (8 pag.), foglio fotogrammi + json controllo rapido. Script di montaggio in `lavoro/psicologia-I-II-lez07/`.
