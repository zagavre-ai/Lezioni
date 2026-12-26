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
