# Rapporto di revisione · Il costume egiziano
Materia: Ideazione, progettazione e industrializzazione dei prodotti di moda (Tecnico Sistema Moda, III-IV). Tag: `moda-ideazione-III-IV-lez02`. Due Parti.

## Struttura
- **Parte 1 (53,9 min):** sigla, copertina, introduzione della docente (2 min 45 s), argomenti 1–5.
- **Parte 2 (22,9 min):** sigla, spiegone (SP1–SP5, voce Kore), argomenti 6–7, glossario, ripasso finale, verifica di sbarramento, sigla finale con avviso dei diritti, intro «Compiti», compiti letti da Kore.
- La lezione dura 76,8 min. Ho portato il quinto argomento nella Parte 1 per avere una Parte 1 di 50–60 min (come da §3.6). La Parte 2 è più corta di 50 min: va bene perché è il materiale della docente, non si allunga.
- **Mappa finale della lezione: non c'è.** La docente ha fatto 5 mappe (argomenti 1–5). Per gli argomenti 6 e 7 non ha fatto mappa: chiusi con la pillola di ripasso (§6).

## Misure (controllo_rapido.py, ESITO OK su entrambe le Parti)
| | Parte 1 | Parte 2 |
|---|---|---|
| Formato | 1920×1080, 30 fps | 1920×1080, 30 fps |
| Durata | 3234,27 s | 1372,07 s |
| Fotogrammi | 97028 = durata × 30 | 41162 = durata × 30 |
| Peso | 207 MB | 145 MB |
| Volume | −15,9 LUFS | −16,0 LUFS |
| Picco | −1,5 dBTP | −2,1 dBTP |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| Nome docente nel piè di pagina | no | no |
| Schermate ferme oltre 3 min | nessuna | nessuna |
| Titolo in copertina | 2/2 parole | 2/2 parole |
Codifica unica x264 veryfast CRF 19, AAC 192k 48 kHz. Sul picco: l'audio è passato in un limitatore e in loudnorm a un passaggio prima dell'AAC, perché l'AAC alzava il picco di circa 1,2 dB.

## Voce della docente
- Catena: filtro dei bassi 70 Hz, riduzione leggera del rumore, +0,9 dB e limitatore. Stesso audio e stesso video degli originali, tagliati insieme: **sincronismo labbra-voce 0,00 s per costruzione** (non misurato con strumento a parte).
- **Timbro** (acuti oltre 4 kHz meno tutto oltre 100 Hz): originale −8,1 dB; montato circa −8,7 / −8,9 dB (Parte 1), −9,4 dB (Parte 2, un campione di 200 s). **L'originale è già sopra il limite di −9 dB**: il montato non scende sotto −9 per colpa della pulizia (variazione di 0,6–1,3 dB), ma il valore assoluto è fuori dalla forbice −9/−20 per come registra lei. Lo dico come nella lezione 01: la voce non è stata rovinata.
- Pause oltre 1,2 s accorciate a 0,6 s solo tra due frasi: 5 punti, a 1952,8 s, 2205,6 s, 2225,8 s, 2933,4 s, 3049,1 s dell'originale. Una pausa a 3333 s cade dentro una frase e non è stata tagliata.
- Webcam: il suo tondo ripulito (ritaglio 58×58 px ingrandito a 124×124, circa 2 volte il tondino originale) con la fascia gialla.
- **Immagini della docente piccole**: il suo file ha immagini di bassa risoluzione, ingrandite con Lanczos e nitidezza leggera (almeno 1400 px sul lato lungo). La qualità resta limitata.

## Tagli dei pezzi della docente (tutti sulle pause, frase intera)
Vedi `tagli.md` (minuto nel video, prime parole, ultime 8 parole, frase intera sì/no). **Nessun taglio proposto oltre le pause:** il video della docente dura 56 min e entra tutto. Il pezzo D0 (introduzione sopra la copertina) dura 2 min 45 s, sotto il limite di 3 minuti.

## Slide e card
- Massimo 3 card per slide, frasi intere dalle slide della docente. La card in corso si accende (bordo giallo e pallino) quando la docente comincia la frase.
- **Come sono allineate:** le frasi del PDF sono allineate alla trascrizione con un confronto automatico. Controllo su 10 punti: 7 su 10 accese esattamente all'inizio della frase, le altre 3 con scarto da 1 a 3 s. **Non è un controllo a mano su tutta la lezione.**
- Le frasi del PDF che la docente non legge non hanno card (esempi: shebyu, henné, stibid, Nefertiti, «ricerca creativa»). Nel video non c'è la frase, nella dispensa la slide è quella che si vede.
- Schermata ferma più lunga: circa 90 s (argomento 5, 90,6 s); dentro la slide cambia però la card accesa. Limite Caputi: 90 s. **Va segnalato.**
- Numeri: «1.18 metri» nelle slide della docente è scritto «1,18 metri» nelle nostre card (refuso corretto).

## Anomalie e refusi nel materiale della docente (lasciati come li dice lei, da portare a Sara)
1. «astuccio penico»: probabilmente «peniano».
2. «Ammon» e «Amon» usati per lo stesso dio; «scettro was/uas».
3. Il trono di Tutankhamon è datato 1553 a.C.: storicamente il suo regno è circa 1332–1323 a.C.
4. Mappa 1 dice «Lana poco usata nei templi», la slide dice «impura, mai negli abiti sacri».
5. Le sue mappe non hanno una domanda come titolo: ho scritto 5 domande con le parole della docente (§6).
6. Trascrizione automatica con errori sui termini egizi: nei sottotitoli sono stati corretti con una tabella (kalasiris, skentis, hosokh, bretelle, klaft, uraeus, Tebe, pschent, Ankhesenamon). Una parola della trascrizione, «moet hebben», non è italiano e non l'ho capita.
7. «a.C.» scritto «(avanti Cristo)» nelle nostre grafiche (§5, ogni sigla si rispiega).

## Voci Kore
- Generate dalla master, 28 voci. INTRO e SP5 rigenerate/aggiunte il 26/12 dopo la mia richiesta (la prima INTRO leggeva le istruzioni di stile e diceva «Il Costume E.»).
- Confronto con il testo fatto dalla trascrizione automatica: tutte tra 0,82 e 1,00; numeri e date giusti. **La pronuncia dei nomi egizi (skentis, hosokh, kalasiris, atef, Ankhesenamon) NON è verificata all'ascolto:** la trascrizione automatica li sbaglia anche quando la voce è giusta. **Va ascoltata dalla master.**
- Bordo finale delle voci: ampiezza sotto 0,03 negli ultimi 50 ms (dal controllo della master). Ogni voce ha dissolvenza di 30 ms circa.

## Jingle
- `trans.wav` a ogni cambio di pezzo, `titolo.wav` sulle schede dei titoli, `repaso.wav` sulle pillole.
- **Quiz:** `quiz.wav` a +0,5 s dalla scheda. Misurato sul video finale (soglia 0,02): scatto a +0,53–0,545 s sulle 8 schede (7 quiz e verifica). Lo scarto di 0,03–0,045 s dipende dalla soglia di misura, non l'ho potuto ridurre a 0,0 s con certezza. `controllo_jingle.py` non l'ho potuto usare (riferimento in un percorso che qui non c'è).
- La scheda del quiz dura 3,0 s (non 4,0 s) perché le pause mute oltre 2,5 s non sono ammesse.

## Immagini
- 10 acquerelli generati dalla master (copertina, lino, skentis, kalasiris, hosokh, trucco, evoluzione, corone, moda di oggi; amuleti richiesto ma non usato).
- Nessuna immagine da Wikimedia Commons o altri archivi. Le immagini storiche sono quelle della docente.
- Nessuna foto di persone reali.

## Sottotitoli (.vtt)
Fatti da me dalla trascrizione sui tempi del video finale (per la docente) e dai testi delle voci (per Kore, tempi distribuiti sulle parole, non frase per frase). **Il `sub_finale.py` del kit non l'ho usato** (serve una cartella che qui non c'è). Spenti all'avvio, a cura del lettore.

## Dispensa e mappe
- `Ideazione_Lez2_dispensa_A4.pdf`: A4 orizzontale, 80 pagine, immagini identiche ai fotogrammi del video (slide docente, approfondimenti, mappe), con strato di testo invisibile. Copertina con materia e titolo, senza nome della docente. Quiz, pillole e glossario non hanno pagina: nella numerazione delle slide non c'erano.
- `Ideazione_Lez2_mappe_A4.pdf`: copertina con «MAPPE», materia e titolo, poi le 5 mappe a tutta pagina.
- **Dispensa e foglio dei fotogrammi sono controllati a occhio da me solo a campione.**

## Cosa NON è verificato
- Pronuncia delle voci Kore sui nomi egizi (vedi sopra).
- Sincronismo labbra-voce: solo per costruzione.
- Card: allineamento automatico, controllato su 10 punti.
- Misura del timbro: un campione per Parte, non tutta la lezione.
- Controllo «al millesimo» di schemi/formule: nella lezione non ci sono cartamodelli né formule da rifare. Le 5 mappe sono ridisegnate in vettoriale (HTML); il controllo a 4× non è stato fatto da un'altra sessione.
- Controllo separato (§11): vedi sotto.

## Controllo separato (§11, agente che non ha montato)
Fatto sui file di consegna (fogli, json, .vtt, PDF, sha256), senza riscaricare i video. **Difetti bloccanti: nessuno.**
Verificato OK: sha256 dei pezzi, pesi, ESITO OK del controllo rapido, ordine della timeline, quiz (5 domande per argomento, verifica da 10 con soglia 80%), `compiti.json`, `.vtt` (tempi crescenti, termini egizi giusti), nessun nome della docente o numero di lezione nei testi, copertine di dispensa e mappe, testo invisibile in tutte le 80 pagine, tagli.md.
Osservazioni non bloccanti:
1. La Parte 2 dura 22,9 min (sotto 50): è l'ultima Parte dopo 53,9 min; la master può confermare la divisione.
2. Il glossario nel foglio mostra solo il titolo al minuto campionato (inizio animazione). Controllato a mano su un altro fotogramma (19:50): quattro termini, uno acceso.
3. Una parola chiave attenuata nella colonna destra (min 2:22, Parte 2): dettaglio estetico.
Non verificato dall'agente: parole della docente intatte, sincronismo, timbro, voci Kore e pronuncia, copertina e sigla finale (fuori dai campioni dei fogli), misure in pixel delle scritte.
