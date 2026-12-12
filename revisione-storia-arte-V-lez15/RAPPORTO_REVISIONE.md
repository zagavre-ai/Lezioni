# RAPPORTO REVISIONE · Storia dell'arte V · «Arte Informale ed Espressionismo astratto» (tag storia-arte-V-lez15)

Rifacimento con il modello approvato (pipeline della lez14). Riusati solo trascrizione, tagli, quiz, testi e voci già esistenti. **Una sola Parte.**

## Stato in una riga (aggiornato 12/12)
Rimontato con le voci Kore arrivate dalla master: MAP1, MAP2, MAP3, MAPF, QUIZ_INTRO, VERIFICA_INTRO (ASR: parole giuste, bordi 0,0; Wright e Guggenheim pronunciati all'inglese/tedesco, da ascoltare). **Restano PROVVISORIE (espeak) le 10 voci che la master manda domani: PILL_1–6, COMPITI, S1_R2, S2_R2, GL_R2.** Quando arrivano serve un ultimo rimontaggio (clip in cache, ~1 h).

## Misure (controllo_rapido: ESITO OK, json e foglio in cartella)
- 1920×1080, 30 fps, durata 55,71 min (3342,37 s = 100271 fotogrammi), 336 MB (file 352,8 MB, in 4 pezzi da 90 MB + sha256).
- −16,0 LUFS, picco −1,2 dBFS. Nessuna pausa muta oltre 2,5 s; nessuna schermata uguale oltre 3 min; nome del docente mai nel piè di pagina; nessuna scheda con fasce; titolo copertina 4/4 parole.
- controllo_jingle: 7 quiz, scarti +0,002…+0,008 s (OK).
- Webcam 4:3 412×310 con fascia gialla. Origine: riquadro ≈246×138 px nel video originale (taglio 184×138), ingrandimento ≈2,2× Lanczos + nitidezza leggera. Timbro voce docente (primi 600 s): originale −16,8 dB, pulita −15,2 dB (dentro −9/−20).
- Taglio a metà frase: tabella in `tabella_tagli.md`: 7 pezzi, tutti «frase finita: sì». Pausa tagliata solo 1367,0–1369,9 s originali.
- Sincrono labbra/voce: per costruzione (immagine e audio dallo stesso originale, nessun ritardo applicato); misura separata NON fatta.

## Struttura
Sigla · copertina + intro docente (≈2 min) · 6 argomenti (titolo+jingle, docente+slide, approfondimento Kore, pillola, quiz 5 domande 80%) · 3 mappe del docente costruite ramo per ramo (dopo arg. 2, 4, 5) · glossario · ripasso finale · mappa finale · verifica (10 domande dal suo Excel, 80%) · sigla finale con diritti · «Compiti» con i compiti dal suo PDF. Schermate lunghe del docente spezzate con la card attiva ingrandita.
Titolo scelto: «Arte Informale ed Espressionismo astratto» (slide: «ARTE INFORMALE / ESPRESSIONISMO ASTRATTO», nome file: «…ED…»).

## Immagini e fonti
Wikimedia dalla nostra rete è bloccata (403) e la master ha detto di usare le immagini del docente migliorate (nessuna alta risoluzione arrivata): **tutte le immagini sono quelle delle slide del docente**, estratte con pdfimages alla massima risoluzione e ingrandite 2–4× (Lanczos + nitidezza). Risoluzioni d'origine piccole: Guggenheim int. ≈240×360, Tiburtino 417×345, Fontana/Burri/Pollock/Bacon/Giacometti 300–900 px. Sono nitide ma NON a vera alta risoluzione.
Opere citate dal docente senza immagine nel video (richieste alla master con --serve_master): Wright Guggenheim esterno, Le Corbusier Ronchamp, Mies Farnsworth House e Seagram Building, Hartung, Pollock *Autumn Rhythm*, de Kooning *Woman I*, Rothko (es. *No. 61 Rust and Blue*), Moore *Reclining Figure*, Bacon *Studio dal ritratto di Innocenzo X*, Giacometti *L'homme qui marche* (ev. foto migliori). Non arrivate: il video esce senza.

## Refusi e anomalie nel materiale del docente (da portare a Sara)
- Fontana *Attese*: a voce «1964», didascalie 1965/1966 → nel video le didascalie omettono l'anno in conflitto.
- Burri *Grande Rosso*: a voce 1964, didascalia 1963 → idem.
- Giacometti *Femme de Venise*: slide «gesso dipinto», a voce «bronzo dipinto» → riportato come dice lui.
- Le 3 mappe non hanno titolo: scritti da noi con le sue parole: M1 «Quali opere realizzano Le Corbusier e Wright?», M2 «Come si esprime l'Arte Informale in Italia?», M3 «Quali sono i protagonisti dell'Espressionismo astratto americano?». M1: radice «ARTE INFORMALE» con Le Corbusier e Wright; M3: Bacon (Irlanda) sotto Color Field. Lasciato come lui.
- Xlsx: verifica ricopiata con le sue domande; correzioni ortografiche nelle nostre slide/sottotitoli elencate in `montaggio/fixes.py`.

## NON verificato (onestà)
- Voci nuove: provvisorie, non ascoltate/trascritte come Kore. Le voci Kore vecchie: ASR confronta con il testo; S2 salta «poi rompe» e «forme plastiche», GL salta «Cretti», S1 non spiega INA-Casa → rigenerazioni S1_R2, S2_R2, GL_R2 richieste (il montaggio le usa se presenti in `vox/`). Bordi voci e dissolvenze 20–40 ms non misurati sulle nuove.
- Approfondimenti: 25–38 s (sotto i 40–60 s richiesti): dipende dalle voci esistenti.
- Agente separato del §11: NON eseguito; ho controllato io foglio + json (ho riguardato il foglio dei 24 fotogrammi: fondo bianco, schede blu, footer, mappe con legenda, compiti).
- Sottotitoli (917 cue) fatti dall'ASR del video con correzioni automatiche dei nomi, non riletti uno per uno.
- Bordo giallo sui 10 punti con la trascrizione: per costruzione dai tempi ASR, non a mano.
- Pause del docente: riempitivi («mmm», «eh») lasciati nella sua voce (regola: parole non si toccano).
- Dispensa (68 pagine, testo invisibile) e PDF mappe (4 pagine) rigenerati dal piano finale; aspetto non riaperto pagina per pagina.

## File
Video a pezzi `.parte_00…03` (ricomporre con `cat`; sha256 nel file `.sha256`), `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `quiz_argomenti.json`, `verifica_finale.json` (+ `verifica_finale_prof.xlsx`), `compiti.json`, dispensa + mappe PDF, foglio fotogrammi + json controllo rapido, `tabella_tagli.md`, `montaggio/`.
