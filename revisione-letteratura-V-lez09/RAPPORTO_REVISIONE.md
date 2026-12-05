# RAPPORTO DI REVISIONE · Letteratura italiana V · Lezione 9 · correzioni 22/11
Etichette: **[misurato]** · **[stima]** · **[non verificato]**

## 1. Cosa è cambiato rispetto alla consegna del 17/11
- **Mappa:** solo la mappa del prof, ridisegnata con i colori BES (5 colori + legenda), costruita ramo per ramo con la voce, evidenziazione gialla mentre la voce parla, una sola volta; tolti marchio e foto di terzi; le altre 9 mappe tolte. Compiti: solo Parte 2 (Parte 1 senza).
- **Slide:** card con frasi intere, testo 40 px (interlinea 1,5), al massimo 3 card; card gialla quando il prof comincia la frase; inserti «dal parlato del prof» per spezzare le slide lunghe.
- **Copertina Parte 1:** ora ≤ 3 min (140 s di D1 + intro), poi «Di cosa parliamo».
- **Spiegone Parte 2:** dopo la sigla, ripasso animato con voce Kore della Parte 1 (voci SPG), con immagini e mappa.
- **Voci Kore** rigenerate dalla master (R15–R20: erano troncate o con il nome del prof); verificate con trascrizione, bordi < 0,03.
- **Nome del prof** tolto dal piè di pagina (resta solo nella fascia gialla) e dai PDF. PDF slide A4 orizzontale + PDF mappe separato (copertina «MAPPE»).
- **Audio:** −16,4 / −16,1 LUFS [misurato], picco −2,1 dBFS; due pause lunghe del prof in P2 D1 accorciate di 1,4 s ciascuna.
- Rigenerati vtt, timeline_ParteN.json, scheda_pubblicazione_ParteN.json (titolo «Letteratura V · Lezione 9 · Giovanni Pascoli · Parte N»), secondi quiz/verifica.
- Durata: P1 53:28,6 (96 259 fotogrammi = durata × 30), P2 55:37,1 (100 116) [misurato].

## 2. Controllo severo (controllo_severo.py, Giovanni Pascoli)
**ESITO: RESPINTA nell'ultima esecuzione completa (P2); P1 prima della correzione copertina. NON è OK.**
Residui:
1. «…» segnalato in 30 campioni: sono i testi delle poesie del prof (X Agosto «dono…», L'assiuolo «chiù…») e «[...]» del brano T2; non sono card spezzate [da confermare].
2. «Pause > 2,5 s» (P1 9, P2 12): sono pause previste di quiz (pensiero), schede titolo e jingle, più alcune pause del prof di 2,7–3,0 s non accorciate (P1 ~1065, ~1384, ~1388, ~2578 s; P2 ~1164, ~2009, ~2908, ~2912 s). **Non corrette per mancanza di tempo.**
3. Dopo le correzioni (copertina P1, nome nel piè di pagina) il controllo severo **non è stato rieseguito** (tesseract troppo lento, scadenza 19:30 UTC).
Controllo indipendente (altro agente, 28–29 fotogrammi per Parte, non l'intera lista §11): copertina ≤ 3 min sì; mappa BES con legenda sì; nessuna sovrapposizione; nessun refuso evidente. Difetti trovati: (a) le slide «elenco 01/02/03» (P1 «La visione del mondo e Il fanciullino», P2 «Le idee politiche») hanno corpo ~24 px, **sotto 36 px: da correggere**; (b) nome del prof nel piè delle schermate mappa: coperto con rettangolo bianco nel video, **ma ancora presente nelle sorgenti**; (c) mappe senza «Pagina N»; (d) sigla finale kit troncata a «GRAZIE PER L'ATTE…» (asset del kit).
Il piè di pagina con il nome del prof era rimasto in tutte le slide per una cache di render: è stato **coperto in post con un rettangolo bianco** (ricodifica x264 CRF 19 aggiuntiva), non rigenerato.

## 3. Pezzi del prof (mai tagliati a metà frase)
| Parte | Pezzo | Nel video (min:s) | Nel video fino a | Tempo originale lezione | Finito a fine frase |
|---|---|---|---|---|---|
| 1 | D1 | 0:47 | 12:23 | 0:00–11:36 | sì |
| 1 | D2 | 17:48 | 21:15 | 11:36–15:02 | sì |
| 1 | D3 | 23:07 | 36:48 | 15:02–28:43 | sì |
| 1 | D4 | 43:01 | 46:49 | 28:44–32:31 | sì (l'inizio entra a metà frase del prof, già così nell'originale: da confermare) |
| 2 | D1 | 5:13 | 15:49 | 32:30–43:06 | sì |
| 2 | D2 | 19:27 | 30:58 | 43:09–54:40 | sì |
| 2 | D3 | 33:33 | 45:05 | 54:41–66:12 | sì |
| 2 | D4 | 48:31 | 51:36 | 66:12–69:17 | sì |
Tempi originali [stima da offset audio]. Tutti i fini pezzo verificati sulla trascrizione ASR come fine frase; l'unico inizio a metà frase è P1 D4 (già nell'originale).

## 4. Anomalie nel materiale del prof (non corrette, decide Sara)
Mappa: «1905/1906», «stupidi/stupiti»; risposte Excel «Italy» e «L'aria è del gemma»; mappa «studia all'università di Bologna: (come docente ha Carducci)».

## 5. NON verificato
Ascolto delle voci Kore (pronuncia); sottotitoli del prof non riletti per intero (ASR + correzioni); tempi di comparsa dei rami della mappa stimati dalle frasi; la mappa è su 3 schermate, non una; trans.wav solo ai Compiti (nessuna dissolvenza fra pezzi oltre 0,4 s di entrata); webcam morbida (ritaglio 184×138); lista §11 completa non spuntata; true-peak non misurato.

---
# Correzione 25/11 (solo 2 punti, durata e quiz invariati)
- **Mappa del professore** (P1 51:11, P2 3:51): ridisegnata in vettoriale, tre schermate (La vita + La personalità · La poetica · Le opere), stesse parole e frecce, colori BES con legenda, scritte a 35 px, costruita ramo per ramo agli stessi istanti della voce Kore già montata; ogni schermata ora entra in dissolvenza di 0,4 s già con titolo e ramo (mai più il solo «Giovanni Pascoli»). Piè di pagina «LETTERATURA ITALIANA V · Pagina N» senza «Prof.».
- **Testo dell'immagine** (P1 31:07 T2, P2 19:57 L'assiuolo): rifatto in carattere a 46–48 px (T2 su 2 schermate, spezzate alla frase; L'assiuolo su 3 schermate, una strofa ciascuna, evidenziata come prima agli stessi istanti). Parole, numeri di nota e numeri di verso del libro identici (riletti sull'originale); a capo diverso nel T2 (senza trattini).
- Ricodificate solo le finestre toccate (x264 CRF 19), il resto del video e tutto l'audio copiati. **Fotogrammi e durata identici all'originale** (P1 96259 = 3208,633 s; P2 100116 = 3337,200 s), quindi timeline, scheda_pubblicazione, vtt, quiz e verifica **invariati**.
- Strumenti in `correzione/` (genera.py mappa, testo.py testi, splice.py montaggio).

## controllo_rapido (rifatto su entrambe le Parti): ESITO «DA CORREGGERE» — NON OK
- Unico errore: pause mute oltre 2,5 s, **le stesse della consegna precedente** (non toccate: richiedono voce nuova o tagli che cambierebbero i tempi). P1: 17:42, 23:01, 23:05, 42:54, 50:09, 51:05, 51:34, 52:06, 53:20. P2: 0:26, 3:44, 4:14, 4:45, 19:20, 33:26, 48:25, 48:29, 54:12, 55:20, 55:29, 55:32.
- **Quelle dentro la mappa (P1 51:05, 51:34, 52:06; P2 3:44, 4:14, 4:45) sono di 5,6–6,2 s: oltre i 5 s.** Per risolverle serve voce Kore nuova (o accorciare la mappa e rigenerare timeline/scheda/vtt): decide la master.
- Gli altri controlli (formato 1920×1080 30 fps, LUFS −16,4/−16,1, picco −2,1 dB, piè di pagina, schede, titolo) senza errori. Foglio dei fotogrammi guardato (P2).
- Non verificato: ascolto; foglio P1 non riaperto; tempi dei rami = quelli del video precedente (stimati dalle frasi); le mappe nel PDF A4 non sono state rifatte.

---
# Correzione 05/12/2026, ore 18:23 (Italia) — messaggio della master del 05/12 18:05
**File di partenza:** consegna del 25/11, commit 0e72079 (sha256 verificato = quello del ramo: Parte 1 `71ad67ea…`, Parte 2 `0f6c8318…`).
**File nuovi (nomi esatti):**
- `Letteratura_Lez9_Parte1_1080p.mp4` — 96322 fotogrammi = 3210,733 s, 180 MB, sha256 `d36e7396c8ea…2f` (a pezzi `.parte_00…`, file `.sha256`)
- `Letteratura_Lez9_Parte2_1080p.mp4` — 100642 fotogrammi = 3354,733 s, 210 MB, sha256 `c101cb06374c…a7`
- `Letteratura_Lez9_Parte1.vtt`, `Letteratura_Lez9_Parte2.vtt`, `timeline_Parte1.json`, `timeline_Parte2.json`, `scheda_pubblicazione_Parte1.json`, `scheda_pubblicazione_Parte2.json` (con `t_verifica` e, in Parte 2, `t_compiti` aggiornati), fogli `foglio_fotogrammi_Letteratura_Lez9_Parte1_1080p.jpg` / `…Parte2…jpg`, json `controllo_rapido_…`, `jingle_P1.txt`, `jingle_P2.txt`.

## 1. Voci rifatte («dieci agosto», «Mirìce»): pezzi rimontati
Solo i pezzi che nel montaggio usano le 20 voci; voce nuova al posto della vecchia (stesso inizio, stesso volume misurato sul video), animazione ritemporizzata sulla voce nuova (allineamento frase per frase della vecchia con la nuova), tutto il resto copiato e spostato. Minuto = inizio nel video nuovo.
| Parte | Minuto | Voce | Pezzo | Durata pezzo vecchia (s) | nuova (s) |
|---|---|---|---|---|---|
| 1 | 39:34 | P1_AN5 | AP_P1_AN5 | 83,43 | 83,57 |
| 1 | 46:49 | P1_AN8 | AP_P1_AN8 | 83,93 | 87,20 |
| 1 | 48:16 | P1_AN8b | AP_P1_AN8b | 74,43 | 73,13 |
| 2 | 4:50 | R19 | INTRO (argomenti) | 18,87 | 18,50 |
| 2 | 15:48 | P2_AN1 | AP_P2_AN1 | 102,67 | 103,13 |
| 2 | 17:31 | P2_AN1b | AP_P2_AN1b | 79,47 | 92,80 |
| 2 | 19:04 | S5 | S1 (riepilogo) | 27,50 | 28,67 |
| 2 | 31:13 | P2_AN3 | AP_P2_AN3 | 57,27 | 55,53 |
| 2 | 45:17 | P2_AN5 | AP_P2_AN5 | 79,87 | 79,07 |
| 2 | 53:02 | P2_AN7b | AP_P2_AN7b | 51,63 | 52,10 |
| 2 | 54:28 | GL2 | GL (glossario) | 27,73 | 31,47 |
| 2 | 54:59 | RF2 | RF (ripasso finale) | 30,13 | 31,40 |
- **Voci della lista non presenti nel montaggio (non usate):** INTRO2, R4, P1_AN9, P1_MF1, P2_AN2, P2_AN4, P2_MF2, R10 (cercate nell'audio dei video: nessuna corrispondenza).
- Le durate cambiano: il video è più lungo di +2,10 s (P1) e +17,53 s (P2); timeline, scheda_pubblicazione e .vtt rigenerati (spostamento di tutto ciò che segue; sottotitoli dei pezzi rimontati riportati sulla voce nuova con lo stesso testo, «X Agosto» e «Myricae» invariati). Scatto dei quiz misurato con `controllo_jingle`: 8 quiz su 8 a +0,004…+0,006 s [misurato].
- Audio: riassemblato e ricodificato una volta (AAC 192k, 48 kHz): −16,4 / −16,0 LUFS, picco −1,7 / −1,5 dB [misurato]. Il montaggio dei pezzi del docente non è stato toccato.
## 2. Scheda ARGOMENTI
- **Parte 2, 4:50–5:09 (compreso 5:00):** riquadro ridisegnato più alto, con tutte e quattro le voci dentro («I Poemetti e le ultime raccolte» non esce più); testo 29 px, stessa dissolvenza d'ingresso dell'originale.
- **Parte 1 (0:15–0:43, controllato a 0:20, 0:30, 0:36, 0:40):** già corretta, le quattro voci stanno nel riquadro: **non toccata**.
## controllo_rapido (su ogni Parte): ESITO «DA CORREGGERE» — NON OK
- Unico errore: pause mute oltre 2,5 s, **le stesse della consegna del 25/11, solo spostate di minuto** (non toccate): P1 17:42, 23:01, 23:05, 42:55, 50:11, 51:07, 51:36, 52:08, 53:22; P2 0:26, 3:44, 4:14, 4:45, 19:35, 33:39, 48:37, 48:41, 54:25, 55:37, 55:46, 55:50. Nessuna pausa nuova. Formato, peso, LUFS, piè di pagina, titolo: nessun errore. Foglio della Parte 2 guardato.
## Visti ma non toccati
- Le pause mute sopra; 6 di esse, dentro la mappa (P1 51:07, 51:36, 52:08; P2 3:44, 4:14, 4:45), durano 5,6–6,2 s.
- Schede bianche («Ripasso della Parte 1», quiz, ecc.): come richiesto, le fa la master.
- Il testo della voce P2_AN1b dice «Il docente nota…» (compare «docente», non il nome).
- Allineamento delle animazioni sulle voci nuove fatto per frasi (non per parola): nei pezzi più cambiati (P2 17:31 +13 s; P2 54:28 +3,7 s; P1 46:49 +3,3 s) può restare uno scarto di qualche decimo di secondo tra voce e animazione. **Non verificato** ascoltando; pronuncia di «dieci agosto» e «Mirìce» non ascoltata.
- Strumenti usati in `correzione_05-12/`.
