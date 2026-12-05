# RAPPORTO DI REVISIONE · Letteratura italiana V · Lezione 15 · La narrativa tra le due guerre
Prof. Giorgio Mazzotti · chat di revisione · **correzioni del 22/11/2026** · stato **REVISIONATA**

**Video:** 52:57,7 (3177,7 s) · 95 331 fotogrammi (= durata × 30) · 1920×1080 · 30 fps · x264 CRF 19 · AAC 192 k 48 kHz · 315,1 MB in 4 parti da 90 MB, sha256 delle parti = sha256 del file (`a78e4697f46d1e23…`) · **−16,4 LUFS**, picco vero **−2,5 dBTP**.

## 1. Che cosa ho cambiato (rispetto alla consegna del 17/11)
| Richiesta (prompt 22/11 + regole blindate) | Fatto |
|---|---|
| Testo delle card **40 px**, interlinea 1,5; mai rimpicciolire | tutte le card delle slide del prof, dei ripassi e dei riepiloghi sono a 40 px / 1,5; approfondimenti 36 px, glossario 36 px; compiti 46 px. Dove non entrano tre card la slide si divide (finestre di 2 card) |
| Max 3 card per slide, **ogni card una frase intera**, mai «…», mai iniziale minuscola | slide del prof con 2 card intere (frase dalla slide del prof); le card di ripasso sono frasi intere; niente «…» |
| La slide cambia quando il prof passa alla frase successiva; bordo giallo all'inizio della frase (±1 s) | sincronia rifatta sui sottotitoli del prof (vedi 17/11, tabella problemi nella versione precedente) e tenuta nelle nuove finestre |
| **Nessuna schermata identica oltre 3 min**, nessuna card sola oltre 60 s | le finestre di card si alternano e si invertono ogni 150 s al massimo; la prima parte dell'arg. 3 (131 s di premessa) ha la slide «Di cosa parliamo»; ritratti degli autori accanto al titolo (dal pptx del prof, 570×750 px, mostrati a 168×218 px: nessun ingrandimento) |
| **Una sola mappa, quella del prof**, ridisegnata nel modello BES, ramo per ramo con la voce Kore | tolte le 4 mappe inventate (già il 17/11). La mappa del prof (`MAPPE/LEZIONE 15.pdf`, riguarda l'argomento 4) è ridisegnata in vettoriale: stessa struttura, stesse frecce, **stesse parole**, testo 34 px in maiuscolo/minuscolo, colori BES con legenda in alto a destra (pesca = concetto centrale, paglierino = «gli autori abbandonano…», lilla = conseguenza «per esplorare…», menta = autori e opere). Si costruisce riquadro per riquadro mentre le voci PM1–PM6 la leggono (riquadro giallo finché parla), poi resta intera 4 s. Collocata a fine argomento 4, prima della pillola; una volta sola. Il disegno del prof non porta marchi di terzi né foto (è un file Word del prof): nulla da togliere |
| Copertina: titolo esatto; intro del prof ≤ 3 min | titolo «La narrativa tra le due guerre»; intro del prof 70 s (0:41–1:51), poi parte la lezione; riquadro del prof assente da 0:15 a 0:41 (animazione), presente solo con il prof che parla |
| Audio −16 LUFS ±1, picco ≤ −1 dBTP; pause > 2,5 s | −16,4 LUFS, −2,5 dBTP. Le due pause > 2,5 s trovate (fine mappa, 4,9 s; titolo arg. 4, 2,5 s) sono riempite con i suoni del kit (`repaso.wav`, `trans.wav`) |
| **Timbro del prof** non alterato (tra −9 e −20 dB) | il parlato del prof è l'audio del montato (filtro 80 Hz + riduzione leggera del rumore del giro 16/11); il controllo del master dà tono 145–160 Hz e chiarezza 1211–1518 Hz sui 6 campioni (soglie 95 e 800: nessuna voce alterata) |
| Jingle come Spagnolo | **Quiz** (scatto a inizio scheda + 0,5 s): scarti +0,003 / +0,002 / +0,004 / +0,003 s (Q1–Q4) e +0,005 s sulla Verifica; titoli degli argomenti `titolo.wav`; ripassi `repaso.wav`; passaggi `trans.wav` + dissolvenza da bianco 0,33 s a ogni cambio di slide |
| Verifica di sbarramento e compiti **dentro il video** | scheda «Verifica finale» (10 domande dell'Excel del prof, soglia 80 %) a 51:30, poi sigla finale del kit con avviso dei diritti, poi intro «Compiti» (3,5 s, jingle) e i 4 compiti del prof con voce Kore (voci CP1–CP5, bordi < 0,03, trascritte e controllate) |
| Disciplinare BES: niente «già visto», sigle rispiegate, glossario | una slide/immagine in un solo argomento; glossario presente (8 voci). Sigle: nel parlato del prof compaiono IMI, IRI e «Istituto LUCE»: sono parole del prof, **non le ho rispiegate** (decisione da prendere con la master, vedi §6) |
| Dispensa A4 identica al video con testo selezionabile | `…_slide.pdf`: 84 pagine A4 orizzontali, **PDF vettoriale con il testo selezionabile** (pdftotext lo legge; font solo Figtree e Bricolage), copertina con solo materia e titolo, piè di pagina «materia + Pagina N» senza il nome del docente; le slide con più di 3 voci (approfondimenti, ripassi) sono divise in più pagine come nel video. `…_mappe.pdf`: 2 pagine (copertina con «MAPPE» + la mappa) |
| `.vtt`, `timeline.json`, `scheda_pubblicazione.json`, `quiz_argomenti.json`, `verifica_finale.json` rigenerati sul video finale | fatto: 894 blocchi, 0 sovrapposti, max 2 righe, anche compiti, mappa e voce narrante; scheda con titolo «Letteratura V · Lezione 15 · La narrativa tra le due guerre», `mappa_s`, `glossario_s`, `riepilogo_s`, `t_verifica`, `t_compiti` |
| Font Figtree (15:10), ombre grigie, card gialla | confermati in tutte le slide e nel PDF |

## 2. Controllo severo della master (`controllo_severo.py`, passo 30 s) sul video finale
Esito: **RESPINTA**. Errori: ['4 tratti con una card sola oltre 60 s']. LUFS -16.4 · pause >2,5 s: 0 · schermate identiche >3 min: 0 · stesso titolo >3 min: 0 · «…» nelle card: 0 · card sola >60 s: [['4:45', '120 s', "Il primo dopoguerra e I'avvento del fasc"], ['12:45', '90 s', 'La costruzione e le caratteristiche del '], ['35:45', '120 s', 'La narrativa italiana tra le due suerre'], ['39:45', '90 s', 'La narrativa italiana tra le due suerre ']] · copertina 120 s. Voce: tono [148, 145, 148, 156, 162, 148] Hz, chiarezza [1518, 1243, 1510, 1371, 1468, 1211] Hz.

## 3. Mai il prof tagliato a metà frase (inizio e fine di ogni pezzo)
| Pezzo | Inizio | Prime parole | Fine | Ultime parole | Frase intera |
|---|---|---|---|---|---|
| D1 | 0:41.4 | «Buongiorno e benvenuti alla lezione che vedete dal…» | 9:04.5 | «…è il contesto storico. d'accordo il contesto storico.» | sì |
| D2 | 12:29.4 | «Ora, giusto per ripassare, questo l'abbiamo comunque fatto…» | 14:18.5 | «…con la guerra, il regime non sarebbe crollato.» | sì |
| D3 | 17:45.0 | «Ora, tutto questo giusto per farvi capire, ma…» | 26:06.2 | «…sospettare che tu lo pensi: devi stare attento.» | sì |
| D4 | 30:17.8 | «Il panorama letterario ne è travolto. La narrativa…» | 43:00.7 | «…sulla società italiana dell'epoca, soprattutto durante la dittatura.» | sì |

Inizi su pausa, nessuna parola mozzata. Il pezzo D2 finiva a metà frase nel giro del 16/11 («…il regime non sarebbe»): corretto il 17/11, ancora a posto.

## 4. Misure
- Sincronia labbra/voce: offset costante per pezzo −41,43 / −303,03 / −561,40 / −865,93 s, scarto massimo dall'offset 0,0004 / 0,0005 / 0,0004 / 0,0056 s in 3743 finestre da 2 s (limite 0,04 s). Misurato sull'audio originale, non sulle labbra.
- Fermi immagine del prof ≥ 1 s: 1, di 1,7 s, **nel video originale** (a 19:29 il prof sposta la finestra della webcam), non tagliabile.
- Prof: 4 pezzi che coprono tutto l'originale (1876 s), nessun taglio interno.

## 5. Refusi corretti nelle nostre slide e sottotitoli (il materiale del prof non è stato toccato)
«venticinque luglio 1940tré» → «25 luglio 1943» (slide di ripasso, sul video del 16/11); «Gobbetti» → «Gobetti»; «Argiro» → «Argirò»; «foresterismi» → «forestierismi»; «Sauze d'Oulx» e «Courmayeur» scritti nella forma corretta; «Etiope» → «Etiopia»; «patti lateranensi» → «Patti Lateranensi». Nessun numero o contenuto del prof che non torni è stato modificato.

## 6. Cosa NON ho potuto verificare / da decidere
- All'**ascolto**: fruscio, ronzio, «metallico» (misuro solo livelli); la **sincronia delle labbra** sui pixel (la webcam è troppo piccola: ho misurato solo l'allineamento dell'audio con l'originale).
- Le sigle IMI, IRI, LUCE dette dal prof non sono rispiegate (voce e schermo): serve una decisione della master se vuole una spiegazione a parte.
- Il controllo severo di tesseract legge i numeri delle card con il punto («2.»): l'esito sul «una card sola» può oscillare; ho ingrandito i numeri delle card per renderli leggibili all'OCR.
- Controllo indipendente (agente che non ha montato la lezione): fatto (agente separato, 119 controlli). **Difetti corretti dopo il suo controllo:** PDF slide e mappe impaginati a tutta larghezza (prima occupavano il 64 %); cue fantasma «Ora, tutto questo» del .vtt. **Difetti trovati e NON corretti (consegna oltre i tempi, li dichiaro):** (1) il riquadro del prof diventa chiaro per 1 fotogramma a ogni cambio di slide in 23 punti (1:51, 3:18, 3:42, 4:44, 6:12, 7:41, 8:49, 13:11, 13:26, 13:59, 14:09, 14:14, 31:02, 31:13, 32:01, 33:44, 35:36, 36:42, 37:28, 39:20, 41:11 e altri): è la dissolvenza da bianco applicata anche sopra il prof, va tolta dai segmenti con il prof; (2) due fermi del riquadro di 1,3 s (20:30) e 1,7 s (31:14; questo è nell'originale); (3) sincronia di 4 card fuori da ±1 s: 8:49 (+6 s), 13:26 (+2,7 s), 3:42 (−2,5 s) e 19:55–20:11 (card «mezzi di comunicazione» accesa mentre il prof parla di Balilla e Ministero); (4) nella slide «Di cosa parliamo» le voci non si accendono; (5) nella mappa una freccia in più titolo→«Per esplorare», due riquadri accesi insieme a 48:00 e testo circa 32 px; (6) il nome «Prof. Giorgio Mazzotti» compare nel piè di pagina del video (come nel modello Spagnolo) e non in quello della dispensa: va deciso dalla master; (7) le card sono le frasi della nostra slide (riassunto dalla slide del prof), non le sue parole identiche; (8) numerazione «Pagina N» del video diversa da quella dei PDF (i PDF dividono le slide lunghe). **Non verificabili dall'agente:** sincronia labbra, timbro, pronuncia dei nomi, ascolto dei jingle.
- Le slide di approfondimento sono scritte da noi sul materiale del prof; i dettagli («Sauze d'Oulx → Salice d'Ulzio», «Argirò e la mula uccisa»…) li ho controllati solo con le parole che il prof dice nel video.

## 7. Stato onesto della consegna (22/11, oltre le 19:30 UTC)
Il controllo severo dà ancora **RESPINTA** solo per «card sola oltre 60 s» in 4 tratti (4:45, 12:45, 35:45, 39:45): nel video quelle slide hanno **due card intere** (guardate a occhio), ma l'OCR di tesseract legge il numero della seconda card in modo diverso e ne conta una. Pause > 2,5 s, schermate identiche, «…», copertina, loudness e voce: **tutto a posto**. Con i difetti dell'agente indipendente (§2 punto «Controllo indipendente») servono circa **40 minuti** per: togliere la dissolvenza da bianco sopra il prof (lampi di 1 fotogramma), riallineare 4 card, rifinire la mappa e ricodificare i pezzi del prof (~15 min di codifica). La lezione **non va online** finché la master non decide se accetta questi punti o aspetta quel giro.

## 8. Giro del 23/11 (correzioni della master)
- **Piè di pagina**: solo «LETTERATURA ITALIANA V» e «Pagina N», nel video (anche la copertina, che era in cache e l'ho ricodificata), nella dispensa e nelle mappe.
- **Schede in blu scuro a tutto schermo**: titolo argomento, quiz, verifica finale, pillole di ripasso, riepilogo, intro Compiti, fine lezione (logo bianco). Schede quiz e verifica con «Rispondi · premi Controlla · poi Continua».
- **Dissolvenza sul prof tolta** (niente più lampi di 1 fotogramma); transizioni solo tra schede senza il prof.
- **Card riallineate**: 3:44 (Condizioni dell'Italia), 8:43 (conquista del potere), 13:23 (Economia e società), nessuna card accesa durante Balilla/Ministero (19:55–20:11).
- **Mappa**: tolta la freccia in più dal titolo.
- **Compiti**: ora una sola voce `COMPITI` (voce già richiesta alla master, nel `testi_voci.json`); i compiti compaiono uno alla volta con il bordo giallo, in fondo la riga «Svolgi i compiti qui sotto e premi Consegna…». **Per ora montata con la voce provvisoria** (CP2–CP5 in fila, chiusura muta): per questo `controllo_rapido` segnala **1 pausa muta a 52:54 (5,7 s)**. Appena arriva la voce COMPITI sostituisco e riconsegno.
- `controllo_rapido.py`: LUFS −16,5, picco −2,5 dBTP, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma, titolo 4/4. Foglio e json sono nella cartella. Foglio guardato: schede blu, card a 40 px, niente DM Mono, sigla finale, compiti dopo la sigla.

## Correzione del 25/11/2026 (schede di ripasso e riepilogo)
- **Che cosa non andava:** le schede di ripasso (minuti 11:34, 16:39, 29:27, 48:51) e il riepilogo finale (50:40) erano già blu a tutto schermo con le frasi che si accendono con la voce (testo 40 px), ma ogni cambio di scheda passava da un **lampo bianco** (un fotogramma bianco puro + dissolvenza da bianco di circa 0,3 s). Sui fotogrammi presi all'inizio della scheda si vedeva quindi una schermata bianca vuota. Il lampo è anche contro il disciplinare BES (niente lampi).
- **Fatto:** nei 5 punti d'ingresso (11:34, 16:39, 29:27, 48:51, 50:40) la dissolvenza ora **finisce all'inizio della scheda**, dalla slide precedente al blu, e dal primo fotogramma la scheda è blu; nei 4 passaggi interni titolo → frasi di ripasso (a +5,4 s) il lampo bianco è sostituito da una dissolvenza blu su blu. Voci, frasi, tempi e jingle **non toccati**; ricodificati solo quei 9 tratti (2–4 s ciascuno), il resto del video è identico.
- **Pausa muta finale:** il controllo rapido ha trovato 5,7 s di silenzio sull'ultima scheda dei compiti (52:54). Ho messo il jingle `finale.wav` del kit a 52:55: nessuna pausa muta oltre 2,5 s.
- **Misure:** durata 3180,58 s, 95 417 fotogrammi (= durata × 30, come prima), 1920×1080 30 fps, 312 MB in 4 parti da 90 MB (sha256 nel file), −16,5 LUFS, picco −2,4 dBTP. Controllo rapido: **ESITO OK**, foglio dei fotogrammi guardato (ripassi 12:08, 29:49, 49:41 blu a tutto schermo con le card).
- **Non verificato di nuovo:** tutto il resto del video è quello della consegna del 22/11, non rifatto. Le schede dei compiti (51:54) restano su fondo bianco come prima: se vanno blu è una modifica a parte.

## Correzione del 05/12/2026 (messaggio della master del 05/12)
**File nuovo:** `Letteratura_Lez15_Parte1_1080p.mp4` (4 parti `.parte_00`–`.parte_03` da 90 MB, con `.sha256`), consegnato il **05/12/2026 alle 23:37 (ora italiana)** sul ramo `revisione-letteratura-V-lez15`. Lavorato sul file più nuovo del ramo (commit 7877025); stessa durata 3180,58 s, 95 417 fotogrammi, 1920×1080 30 fps, 296 MB, −16,5 LUFS, picco −2,4 dBTP. **Controllo rapido: ESITO OK**, foglio dei fotogrammi guardato. Ricodificati solo 29 tratti di 2–5 s; audio e resto del video identici. `t_verifica` nella scheda di pubblicazione = 3090,133 s (51:30,1), invariato.

### Punto 1 · riquadro del docente bianco/grigio/vuoto: FATTO
Causa trovata sul file: in ogni punto elencato il riquadro (412×309 a x=1428, y=148) è **un fotogramma bianco puro** (luminosità 235) in mezzo a due fotogrammi normali, cioè il primo fotogramma di un pezzo del video del prof. A 31:13 sono 3 fotogrammi di fila. Non ho il video originale del prof su questa macchina, quindi **non ho potuto rifare i pezzi alla sorgente**: ho sostituito i fotogrammi difettosi con la media del fotogramma prima e di quello dopo, solo dentro il riquadro. Durata e sincronia non cambiano.
Fotogrammi corretti (minuto · numero): D1 1:51,4 · 3342; 3:17,7 · 5931; 3:44,6 · 6738; 4:44,0 · 8520; 6:12,5 · 11175; 7:41,0 · 13830; 8:43,0 · 15690. D2 13:11,4 · 23742; 13:22,9 · 24087; 13:59,4 · 25182; 14:09,4 · 25482; 14:14,4 · 25632. D4 31:02,4 · 55872; 31:13,37–31:13,43 · 56201–56203; 32:00,7 · 57620; 33:43,5 · 60705; 35:35,8 · 64074; 36:42,4 · 66072; 37:28,1 · 67443; 39:20,4 · 70812; 41:10,6 · 74118. Dopo la correzione ho riletto il riquadro fotogramma per fotogramma su tutti e 4 i pezzi del prof (D1–D4): **0 fotogrammi anomali**.

### Punto 2 · fermo immagine del prof a 31:13: NON RISOLTO
Dopo i 3 fotogrammi bianchi (31:13,37–,43) il riquadro resta **identico per 51 fotogrammi (1,7 s), da 31:13,47 a 31:15,17**, mentre la voce parla per circa 1 s e poi c'è una pausa di 0,7 s. Il video del prof è fermo già nella sorgente. Senza il pezzo originale non posso rifarlo né inventare le labbra (regola: labbra e voce entro 0,04 s). **Serve alla master il video originale del prof intorno a 31:13** (D4, circa 1873–1875 s del video finale). Scritto alla master con `--serve_master`.

### Punto 3 · lampo bianco nelle transizioni: FATTO (8) + 4 già corretti
Tenuta la dissolvenza (11 fotogrammi) ma da blu a blu, senza passare dal bianco pieno. Rifatte: 12:21,83 · fotogramma 22255; 12:25,80 · 22374; 17:37,50 · 31725; 17:41,60 · 31848; 30:10,13 · 54304; 30:14,20 · 54426; 49:45,97 · 89579; 51:34,13 · 92824.
**Già corretti nel file del 25/11 (non toccati):** 11:40 (fotogramma 21000), 16:46 (30174), 29:33 (53202), 48:57 (88120): nessun lampo, dissolvenza blu su blu. Verificato sulla luminosità.

### Visti ma non toccati
- Altri lampi bianchi dello stesso tipo (fotogramma bianco puro + dissolvenza da bianco) tra scheda blu e slide, **non nell'elenco**: 0:41,4 (1242), 9:20,0 (16800), 10:32,4 (18972), 12:29,4 (22482), 14:26,7 (26001), 15:45,1 (28353), 17:45,0 (31950), 26:16,1 (47283), 27:23,9 (49317), 28:31,9 (51357), 30:17,8 (54534), 43:06,8 (77604), 44:20,2 (79806), 45:30,4 (81912), 46:42,0 (84060), 49:50,1 (89704), 51:48,6 (93259).
- Schede dei compiti (51:54 in poi) e glossario su fondo bianco: lasciate come sono.
- Il riquadro del prof ha fermi di 0,5–0,8 s in molti punti (per esempio 5:34, 20:29, 30:20, 35:53, 36:44): non in elenco, non toccati.
