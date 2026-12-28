# RAPPORTO_REVISIONE · Scienza e cultura dell'alimentazione · «Dolci e condimenti» · Parte 1 (unica)

Video: 57,23 min · 1920×1080 · 30 fps · 103.010 fotogrammi (= durata × 30) · 254 MB · −16,2 LUFS · picco −1,3 dBTP · 3 pezzi da 90 MB con sha256.
Fonte del docente a 852×480: il tondo della prof è ingrandito circa 4× (limite del materiale).

## Controllo rapido (kit/tools/controllo_rapido.py): ESITO OK
Pause mute oltre 2,5 s: nessuna. Nome nel piè di pagina: nessuno. Schede con fasce: nessuna. Schermate ferme oltre 3 minuti: nessuna. Titolo in copertina 2/2 parole.
Foglio dei fotogrammi guardato e consegnato con il json. Primo giro: picco +7 dBTP e 14 pause mute (mappe e quiz con 3–4,4 s di silenzio, voce del ripasso 2 mancante): corretti con un limitatore, jingle di fine mappa e schede quiz da 4,4 s; secondo giro OK.

## Tagli del docente (inizio e fine di ogni pezzo)
Ogni pezzo finisce su una frase intera (controllato sulla trascrizione). Tempi in minuti:secondi nel video originale.

| Pezzo | Inizio | Fine | Ultime parole | Frase finita | Prima frase |
|---|---|---|---|---|---|
| INTRO | 0:12.62 | 0:43.30 | «utilizzati appunto per il condimento dei nostri gatti.» | sì | «Quindi parliamo dei dolcificanti, dei dolci in gen…» |
| T1a | 0:43.42 | 5:50.59 | «momento in cui si utilizza questo zucchero invertito.» | sì | «Partiamo da quello che è lo zucchero.…» |
| T1b | 5:50.73 | 7:45.74 | «come alimento verso una persona diabetica.» | sì | «Passiamo invece adesso al miele.…» |
| T2 | 7:46.66 | 12:04.32 | «il miele e quindi noi andiamo ad estrarlo.» | sì | «Ritorniamo un attimo al miele. Il miele quindi è u…» |
| T3 | 12:07.36 | 17:31.21 | «per determinate ovviamente situazioni di salute.» | sì | «Quali invece possono essere le altre alternative a…» |
| T4a | 17:31.21 | 23:43.97 | «rigorose norme di igiene e anche di qualità.» | sì | «Arriviamo quindi alla produzione del gelato visto …» |
| T4b | 23:45.69 | 24:50.51 | «come un antidepressivo vero e proprio.» | sì | «Qual è l'altra caratteristica?…» |
| T5 | 24:50.68 | 29:09.01 | «farcite con cioccolato, marmellata, creme o altre farce.» | sì | «Passiamo adesso quindi alla categoria dei dolci in…» |
| T6a | 29:10.40 | 33:40.60 | «del prodotto stesso.» | sì | «Passiamo ora ai condimenti.…» |
| T6b | 33:40.47 | 37:02.49 | «cui parliamo di microbi e di agenti patogeni.» | sì | «Cosa ci dice invece la legge riguardo l'aceto?…» |
| CONCL | 37:04.88 | 38:46.71 | «situazioni più che altro nocive invece che positive.» | sì | «In sintesi questa lezione…» |

Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra due frasi (poche: T1a 2, T3 3, T5 1, T6a 3). Dissolvenze di 0,3 s nei pezzi, a cavallo di `trans.wav`.
Il primo pezzo (INTRO) parte a 12,62 s perché la frase a 2,0 s comincia a metà nel registrato: proposta per Sara, non modificata.

## Audio e sincronismo
- Timbro (rapporto 4–16 kHz / oltre 100 Hz, 120 s di parlato): originale −5,59 dB, pulito −5,65 dB, differenza −0,05 dB: il timbro non cambia. Il valore assoluto con la mia formula è fuori dalla fascia −9/−20 del §2.4: lo segnalo, la differenza dall'originale è nulla. **Da ricontrollare con la formula della master.**
- Filtro dei bassi 80 Hz e riduzione leggera del rumore (afftdn 6 dB) solo sulla voce della prof.
- Labbra e voce: audio e video tagliati con gli stessi istanti per costruzione. **Non misurato** lo scarto (0,04 s) con uno strumento.
- Voci Kore: 102 trascritte e confrontate, bordi finali tutti sotto 0,03. I confronti sotto 0,85 sono differenze cifre/lettere («300-320» contro «trecento, trecentoventi»), non parole diverse. Da riascoltare per pronuncia: «saccarosio» in M1_1 e «dolciumi» in MF_6 (la trascrizione automatica ha dato «sacarosio» e «Dulciumi»).

## Controlli fatti da un agente separato (che non ha montato)
- Mappe contro i 5 PNG della prof: scritte tutte presenti e identiche; legenda BES presente. Difetti lievi **non corretti**: collegamento «Classificazione» (mappa 2) e «Varietà di cioccolato» (mappa 4) disegnati in modo fuorviante; frecce titoletto→riquadro molto piccole; mappe a due terzi di pagina; dolcificanti artificiali in lilla (nell'originale arancione); nel PDF mappe il piè di pagina porta il numero della dispensa. Espansioni oltre «kcal»: «4 kcal/g» → «4 kcal (chilocalorie) per grammo», «kcal/100 g» → «kcal (chilocalorie) per 100 g».
- Consegna (json, foglio, PDF, vtt, timeline): nessun difetto bloccante. Lievi: ripasso finale con testo che sul foglio sembra sotto i 30 px (da misurare); a 1:11 la slide non ha ancora la card (attimo prima che la prof parli).

## Non verificato
Sincronismo labbra misurato · confronto a 4× di ogni mappa riga per riga (fatto a occhio ingrandendo) · schede di approfondimento: gli acquerelli sono generati dalla master e appaiono piccoli in alcune schede · sigla finale, copertina e mappe non compaiono tra i 24 fotogrammi del foglio (guardati a parte) · pronuncia di ogni voce.

## Anomalie nel materiale della prof (non corrette dove sono sue)
- Materia: nel PDF «Scienze e cultura dell'alimentazione»; sigla e release «Scienza e cultura dell'alimentazione» (usata).
- Mappa 5 ha titolo «Dolciumi, pasticceria, sale e aceto» ma contiene solo dolciumi e pasticceria: sale e aceto (argomento 6) chiude con la pillola. La mappa elenca «bignè», la prof e il PDF dicono «babà».
- Refusi del PDF corretti nelle nostre slide: «saccarisio», «lactitolo/xilitolo.;», «dolcificante o edulcoranti artificiali», «160 - 250 - volte», «perchè»; nei compiti «dello saccarosio» → «del saccarosio».
- Le mappe non hanno la domanda come titolo: scritte con le sue parole («Cosa dobbiamo sapere riguardo il saccarosio?», «Come possiamo ottenere il miele?», «Quali invece possono essere le altre alternative al saccarosio?», «Qual è la particolarità del cioccolato?», «Come possono presentarsi i dolci nella ristorazione?»).
- «kcal» espanso in «(chilocalorie)» in mappe e card (sigle). Maiuscole delle mappe normalizzate (BES). Le card sono le sue frasi pulite dagli errori del riconoscimento vocale.
- Il test Excel ha 8 domande (verifica finale); i 30 quiz degli argomenti li ho scritti io dal suo materiale (proposta alla master, `quiz_proposta_per_approvazione.json` sul ramo voci).

## File consegnati
Video a pezzi + sha256 + sha256 intero, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `quiz_argomenti.json`, `verifica_finale.json`, `compiti.json`, foglio fotogrammi + json del controllo, dispensa A4 (98 pagine, testo invisibile), PDF mappe, tabella dei tagli.

## Correzioni 28/12 (video `_v2`)
**Bloccante C2 (46:20–47:00, «Dal vino all'aceto»): VERO e corretto.** Sul fotogramma (2785–2800 s) la scheda «Lo sapevi?» sul sale («Sale comune: cloruro di sodio (circa 97%)…») stava sopra l'immagine di aceto e uva, e anche la voce Kore dell'approfondimento (A6) leggeva le tre frasi sul sale («Lo sapevi? Il sale comune non è un composto puro…», cue 599–601 del .vtt) dopo la frase sull'aceto. Il sale non ha una scena sua nel video, quindi non c'è dove spostarlo: l'ho tolto, come chiesto.
- Cosa ho fatto: tolti 14,000 s esatti (420 fotogrammi): dalla fine della voce sull'aceto (ultima frase «…aroma tipico dell'aceto», finisce a 2785,4 s) più mezzo secondo di coda, fino al silenzio prima di `trans.wav` (2799,83 s del vecchio video). Il video prima di 2777,63 s e dopo 2808,63 s è copiato senza ricodificare; ricodificati solo 17 s (2777,63–2785,83 e 2799,83–2808,63; x264 veryfast CRF 19) con la scheda dell'aceto che resta fino alla fine della voce e poi si dissolve nella slide «Le tipologie di aceto». Nessuna parola della docente toccata; la voce Kore sull'aceto è intera (nessun taglio dentro una frase), nessuna voce nuova necessaria.
- Audio: ricodificato una volta tutto (AAC 192k, 48 kHz) con −0,4 dB per tenere il picco sotto −1 dBTP dopo la ricodifica. Misurato sul `_v2`: −16,7 LUFS, picco −1,5 dBTP.
- Durata: 3419,67 s (era 3433,67; −14,0 s) · 102.590 fotogrammi = durata × 30 (verificato con ffprobe) · A/V: stesso taglio e stesso scarto (audio e video tolti dello stesso intervallo).
- Silenzio dopo la fine della voce sull'aceto: 0,66 s (nessuna pausa muta oltre 2,5 s nella finestra toccata).
- **Soste (la pagina le aggiorna la master):** `soste_alb-alimentazione-III-IV-lez08-p1.json` = `{"Q1": 647.63, "Q2": 1052.07, "Q3": 1509.1, "Q4": 2099.1, "Q5": 2487.13, "Q6": 3022.87, "VF": 3315.0}`. Q1–Q5 invariati (prima del taglio); Q6 e VF spostati di −14,0 s; Q6 e VF verificati con un fotogramma sul `_v2` (scheda blu «Quiz» e «Verifica finale»). `CFG.dur` nuova: 3419.67. Anche gli altri tempi dopo 2800 s (compiti, sigla, mappa finale) sono −14,0 s: timeline in `timeline_Parte1_v2.json`.
- File rigenerati sul video finale: `.vtt` (tre cue tolte, tutte le seguenti −14,0 s, rinumerate), `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json` (durata_s 3419,67), video a pezzi `…_v2.mp4.parte_NN` + sha256 + sha256_intero.
- **Dispensa A4:** la pagina 83 mostrava la stessa scheda «Lo sapevi?» sul sale; l'ho sostituita con il fotogramma dell'approfondimento senza la scheda sul sale (immagine della pagina + tolto il testo invisibile corrispondente). Le altre 97 pagine invariate. PDF mappe invariato.
- Non toccate le migliorie (timbro, immagine piccola, silenzi 2,39–2,40 s, «mg/kg», mappa 5).
- Nota per la master: il fatto sul sale (cloruro di sodio 97%) era del materiale della docente ma non ha una sua scena; se si vuole mantenerlo serve una scena «Lo sapevi?» dedicata con voce Kore nuova (testi_voci.json), da inserire nell'argomento 6 sul sale. Non fatto.
- **Non verificato:** sincronia labbra con strumento (come prima); ascolto a orecchio della giunzione a 2785,8 s; il dissolvi a 2786,3–2786,6 s è un incrocio semplice fra la scheda dell'aceto e la slide della docente (visibile per 0,2 s la scheda sovrapposta alla slide, simile alla dissolvenza precedente).
- **controllo_rapido.py non rilanciato sul `_v2`**: tesseract assente nella macchina (errore FileNotFoundError). Foglio fotogrammi e json consegnati restano quelli del v1 (il resto del video è invariato). Misurati a mano sul `_v2`: LUFS, picco, fotogrammi, fotogrammi di Q6 e VF, pausa mute nella finestra toccata.
