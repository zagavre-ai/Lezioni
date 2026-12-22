# Rapporto di revisione · Scienze umane · «La ricerca in sociologia» · Parte 1 (unica)

## Misure (sul video finale)
- `Scienze_umane_Lez22_Parte1_1080p.mp4`: 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 48 kHz ~188 kbps; **30,7 min (1842,33 s), 55270 fotogrammi = durata × 30**; **286 MB** (4 pezzi da 90 MB + sha256).
- Volume −15,9 LUFS, picco −1,2 dBTP.
- Lezione sotto i 50 minuti perché il materiale del prof dura 17 minuti: non allungata (CLAUDE.md §3.6).
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min). Foglio e json in consegna. Una bozza precedente aveva 3 pause mute (mappa, verifica, intro Compiti): corrette con il jingle `trans.wav`.
- `controllo_jingle.py` (scatto quiz): Q1–Q4 scarto 0,000 s.
- Timbro del prof (rapporto energia >4 kHz / >100 Hz): originale −18,0 dB; finale −15,4…−16,8 dB per D0–D4 (limite −9…−20).

## Struttura
Sigla Scienze umane (15 s) · copertina con titolo esatto e 4 argomenti · intro del prof 41 s · per ognuno dei 4 argomenti: titolo con jingle, prof con slide, approfondimento animato (Kore), pillola di ripasso, quiz da 5 domande · mappa del prof (ramo per ramo, ferma 4 s) · glossario (10 voci) · ripasso finale · verifica di sbarramento (10 domande del test Excel) · sigla finale con diritti · intro Compiti · compiti letti da Kore (voce unica `C_COMPITI_R2`).
Argomenti: 1 Protagonisti, oggetto e scopi · 2 Le fasi dell'indagine · 3 Metodi e strumenti · 4 Imprevisti e professioni.

## Tagli del docente (tabella in `tabella_tagli.txt`)
Tutti i pezzi D0–D4 cominciano e finiscono su una frase intera (6 pezzi, tutti «frase finita: sì»). Tolte solo pause oltre 2,5 s (accorciate a circa 1 s); nessuna parola tolta. Le parole del prof non sono toccate (restano esitazioni e riprese).

## Voci Kore
15 voci + 2 rifatte (`P1_PILLOLA_R2`: la prima leggeva le istruzioni di stile; `C_COMPITI_R2`: la prima cambiava le parole del compito 1). Trascritte e confrontate parola per parola con il testo: restano solo differenze della trascrizione automatica (nomi stranieri, «Hawthorne»). Nel testo ho scritto Elton Mayo, William Foote Whyte, Howard Becker, Boas, Lévi-Strauss, Western Electric, Robert Merton (la trascrizione del prof sentiva «Hilton Mayo», «Foot White», «Baker»).

## Refusi e anomalie da riportare (master / Sara)
- Slide del prof: nessun refuso trovato. Aggiunte mie: nella card «Istituti promotori» ho spiegato le sigle, «Istat, cioè Istituto nazionale di statistica» e «Censis, cioè Centro studi investimenti sociali» (regola BES; le sigle sono spiegate anche dalla voce nell'approfondimento e nella pillola).
- Il prof dice a voce «classe L-40» e «LM-88» per le lauree: non le ho riportate né scritte (trascrizione incerta).
- Quiz della verifica (xlsx del prof): domanda 9 (Howard Becker, musicisti da ballo, anni Quaranta) non compare nelle slide né nell'audio; compare nell'approfondimento AP3b come dato del test del prof.
- Nel parlato il prof cita «Istituto YARD» (nome non comprensibile): non riportato.
- Le sigle dei nomi nei sottotitoli (`.vtt`) sono dalla trascrizione automatica corretta con un elenco di nomi; il parlato del prof non è stato riscritto.

## Slide
Card intere (frase intera del prof), max 3 per slide, 40 px, bordo giallo alla frase; mappa ridisegnata con le stesse parole e struttura della mappa del prof (titolo = domanda del prof), colori BES con legenda, riquadri ≥ 40 px.

## Difetti noti, non bloccanti
- Quattro approfondimenti durano 63–75 s (obiettivo 40–60 s): AP1 75 s, AP2 66 s, AP3b 63 s, AP4 63 s.
- «Istituti promotori»: una sola card per circa 61 s (60 s è il limite).
- Dispensa e PDF delle mappe: strato di testo invisibile presente.

## Cosa NON è stato verificato
- Ascolto umano delle voci Kore e della pronuncia dei nomi stranieri (solo trascrizione automatica; controllo di pronuncia alla master: Istat, Elton Mayo, Western Electric, Foote Whyte, Hawthorne).
- Scarto labbra/voce non misurato con uno strumento: audio e video del prof sono tagliati insieme dallo stesso intervallo (scarto zero per costruzione).
- Bordi delle voci (ampiezza negli ultimi 50 ms) non rimisurati da me: dissolvenza di 30 ms applicata nel montaggio; `controllo_voci.json` della master dà bordo 0,0.
- Sottotitoli `.vtt` fatti con lo strumento della lezione (non con `sub_finale.py`, che qui manca di una dipendenza).
- Controllo con agente separato: vedi sezione sotto.

## Controllo dell'agente separato (leggero: foglio, json, file di consegna)
Nessun difetto bloccante. Controllati: esito del controllo rapido, foglio dei 24 fotogrammi, ordine della timeline (sigla, copertina, argomenti, mappa, glossario, ripasso, verifica, sigla finale, intro Compiti, compiti), 4 quiz da 5 domande, verifica da 10, compiti uguali al PDF del prof, tabella dei tagli, copertine di dispensa e mappe (solo materia e titolo, «MAPPE»), assenza di cirillico nei sottotitoli.
Note: la mappa è stata vista solo all'inizio della costruzione sul foglio (la costruzione ramo per ramo e i 4 s finali non sono stati riguardati in video); dispensa non confrontata pagina per pagina con il video; testo di tutte le domande della verifica letto solo in parte.
Non controllato dall'agente: sincronia, timbro, pronuncia, sha256, testo invisibile.
