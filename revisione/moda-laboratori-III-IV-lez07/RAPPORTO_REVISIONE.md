# RAPPORTO_REVISIONE · Laboratori tecnologici ed esercitazioni · «Confezionamento»
Tag `moda-laboratori-III-IV-lez07` · 2 Parti · 22/12 · modello «Gonna» (prof nel tondo, colonna destra, card intere, schede blu).

## Correzioni 28/12 (consegna `_v2`)
**Difetto BLOCCANTE segnalato dal controllo B:** nelle schede quiz e nella verifica compariva la risposta giusta (opzione verde, le altre attenuate, scritta «✓ Risposta giusta: X» in basso) a circa 6 s dall'inizio di ogni scheda.
- **Parte 1:** Q1 (5 domande), Q2 (5), Q3 (5) = 15 schede. **Fatto.**
- **Parte 2:** Q4 (5), Q5 (5), VER_01…VER_10 = 20 schede. **Fatto.** (Il controllo segnalava 44:00, 46:44, 47:29: stessa cosa, corretta su tutte le domande, non solo quelle.)
- **Come:** non c'erano più le scene sorgenti del montaggio di questa lezione sul ramo, quindi non ho ri-reso le schede. Su ogni scheda ho preso l'ultimo fotogramma prima della rivelazione (opzioni tutte visibili, nessuna evidenziata) e l'ho rimesso al posto dei fotogrammi con la rivelazione (circa 88 fotogrammi, 2,9 s, per scheda; zona dalle opzioni al piè di pagina), con la correzione della lenta luce di fondo (adattamento polinomiale misurato sul resto del fotogramma) e della dissolvenza finale. Le opzioni restano ferme per gli ultimi 3 s, e il fondo continua a muoversi; non restano né verde, né attenuazione, né «Risposta giusta».
- **Invariato:** audio (copiato senza ricodifica), durata (Parte 1: 2789,967 s, 83 699 fotogrammi; Parte 2: 2964,167 s, 88 925 fotogrammi), tempi di ogni scheda e del jingle quiz, domande e testi, `timeline_ParteN_v2.json` e `scheda_pubblicazione_ParteN_v2.json` (identici ai precedenti: stessi tempi, durata misurata sul file nuovo). Pagina e soste non toccate: nessun cambio di durata. Parole del docente non toccate.
- **Codifica:** x264 veryfast CRF 19, AAC 192k 48 kHz copiato dall'originale, 1920×1080, 30 fps. Le due Parti sono state ricodificate per intero (una seconda generazione su tutto il video: differenza media tra fotogrammi fuori dalle schede e originale sotto 1,5 livelli su 255 nei campioni).
- **Verificato:** (1) `controllo_rapido.py` sulle due Parti `_v2`: **ESITO OK** (foglio guardato; LUFS −16,2/−16,1, picchi −3,1/−3,8 dBTP, nessuna pausa muta, nessuna fascia, nessuna schermata ferma). (2) Fotogrammi = durata × 30 contati sul file nuovo, tempi regolari a 1/30 s. (3) Rilevatore di verde sulle 35 schede a 5 fotogrammi al secondo (tutti i fotogrammi di tutte le schede, zona sotto la domanda): **0 fotogrammi con verde** nelle `_v2`; lo stesso rilevatore sui video vecchi ne trova 210 nella sola Parte 1 (calibrato). (4) Guardati a occhio fotogrammi dopo la vecchia rivelazione di Q1_2, Q3_3, Q5_5, VER_01, VER_02, VER_05, VER_07, VER_10: opzioni tutte uguali, nessuna scritta. (5) Allineamento: campioni a intervalli e ai bordi delle schede, uguali all'originale fuori dalle schede.
- **NON verificato:** il controllo leggero «di un agente separato» non l'ha fatto un agente separato (non avevo lo strumento): l'ho fatto io, sui rilevatori e sui fotogrammi sopra, non su ogni fotogramma a occhio. Pronuncia, sottotitoli e dispensa non toccati e non ricontrollati. Per le schede il fondo animato è ricostruito, non re-reso: a occhio nudo non ci sono cuciture, ma a ingrandimento forte (±2 livelli di grigio) restano tracce nella fascia tra la domanda e le opzioni.
- Il `.vtt` non cambia (nessuna voce e nessun tempo cambiato). `compiti.json`, dispense e mappe: invariati.
- Rimossi dal ramo i pezzi del video v1 e il vecchio foglio/json del controllo rapido (restano nella storia del ramo).

## 1. Cosa c'è
| | Parte 1 | Parte 2 |
|---|---|---|
| File | `Laboratori_Lez7_Parte1_1080p.mp4` | `Laboratori_Lez7_Parte2_1080p.mp4` |
| Durata | 46,5 min (2789,97 s) | 49,4 min (2964,17 s) |
| Peso | 188 MB | 199 MB |
| Formato | 1920×1080, 30 fps, x264 CRF 19, AAC 192k 48 kHz | idem |
| Fotogrammi | 83 699 = 2789,967 s × 30 | 88 925 = 2964,167 s × 30 |
| Volume | −16,2 LUFS, picco −3,1 dBTP | −16,1 LUFS, picco −3,8 dBTP |
| Contenuto | sigla · copertina + intro prof · argomenti 1-3 (titolo, prof, approfondimenti, mappa, pillola, quiz da 5) · sigla finale | sigla · spiegone Parte 1 · argomenti 4-5 · glossario · ripasso finale · mappa finale · verifica di sbarramento (10 domande, soglia 80%) · sigla finale con diritti · intro «Compiti» · compiti letti da Kore |

Le due Parti durano poco meno di 50 minuti perché il materiale della prof è questo (lezione di 69 min, 96 min totali con le nostre aggiunte). Non si è allungato niente (CLAUDE.md §3.6). Oltre i 65 minuti si divide: diviso dopo l'argomento 3.
Altri file: `.vtt` per Parte, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_ParteN.json`, `verifica_finale.json` (Parte 2), `compiti.json`, foglio fotogrammi e json del controllo rapido, dispensa A4 per Parte, `Mappe_Laboratori_Lez7.pdf`, video a pezzi da 90 MB con sha256.

## 2. Controlli arrivati in fondo
- `controllo_rapido.py` su Parte 1 e Parte 2: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome docente nel piè di pagina, nessuna fascia, nessuna schermata ferma oltre 3 min, titolo in copertina). Ho guardato i due fogli dei fotogrammi.
- Scatto del jingle quiz a +0,5 s: scarto entro ±0,05 s su tutte le schede Q (15 + 10; `controllo_jingle` con il jingle del kit). Le schede della verifica usano lo stesso codice.
- Fotogrammi = durata × 30 (83 699 e 88 925, contati); audio e video combaciano al campione (verificato con prova di assemblaggio).
- Timbro della voce della prof (energia >4 kHz meno energia >100 Hz): originale −7,8/−8,0 dB; pezzi lavorati −7,9/−8,4 dB; intere Parti (con le voci Kore) −10,6 e −11,6 dB: dentro −9/−20.
- Voci Kore: la master ha trascritto e confrontato (controllo_voci.json, bordi 0,0). Io ho riascoltato la trascrizione dei due casi più bassi (A4_PILLOLA 0,83; A5_MAPPA 0,85): differenze solo del riconoscimento (cifre, «Cucerino», «ASO.»), testo letto giusto. Pronuncia non ascoltata da me.
- Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra due frasi: 9 tagli (A2b 2, A2c 4, A3a 3; nelle altre il silenzio non supera 1,2 s). Tagli su griglia di 1/30 s.

## 3. Tabella fine dei pezzi della prof (tutti finiscono su frase intera)
Parte 1
| pezzo | minuto | ultime parole | frase finita |
|---|---|---|---|
| COVER_PROF | 0:55.3 | …andremo a vedere passo per passo come avviene. | sì |
| A1 | 4:38.2 | …venuti a modificare con le nuove esigenze tecnologiche. | sì |
| A2a | 10:03.2 | …punti con i quali possiamo entrare in contatto. | sì |
| A2b | 17:00.7 | …il totale stesso che siamo andati a misurare. | sì |
| A2c | 31:36.9 | …avere delle la creazione di eventuali difetti. | sì |
| A3a | 40:05.5 | …appunto all'esigenza richiesta dalla formazione stessa del modello. | sì |
| A3b | 43:24.2 | …ovviamente parliamo sempre di una grande produzione standardizzata. | sì |

Parte 2
| pezzo | minuto | ultime parole | frase finita |
|---|---|---|---|
| A4a | 12:40.1 | …di realizzare quindi questa unica striscia di tessuto. | sì |
| A4b | 21:44.6 | …la macchina da cucire con il punto 301. | sì |
| A4c | 24:57.1 | …capi più eleganti, sartoriali e di alta qualità. | sì |
| A4d | 27:57.3 | …lo vediamo graficamente nella sezione qui a destra. | sì |
| A5a | 33:14.1 | …che noi abbiamo visto in tutta questa lezione. | sì |
| A5b | 40:35.8 | …essere totalmente eliminato e sostituito con uno nuovo. | sì |

Le ultime parole sono quelle della trascrizione automatica (ASR); le frasi sono state tagliate nelle pause, 0,15 s prima della frase seguente, con 0,5 s di coda. Nessun taglio dentro una frase.

## 4. Cose da sapere (la master ricontrolli)
1. **Nome della materia.** Il PDF della prof dice «Laboratori tecnologici - Tecnico Sistema Moda»; sulla fascia, nel piè di pagina e nella copertina uso «Laboratori tecnologici ed esercitazioni» (come nella sigla e nel prompt). Fascia: «Tecnico Sistema Moda · III-IV anno».
2. **Mappe.** Sono le 4 mappe della prof, ridisegnate in vettoriale (BES, legenda, ramo per ramo con la voce, mappa intera ferma 4 s). Mappe 1-3 agli argomenti 1-3; la mappa 4 della prof è unica per i componenti e la qualità e va dopo l'argomento 5. **I titoli-domanda delle mappe 2-4 li ho scritti io con parole sue** (la mappa 1 usa la domanda della prof: «Che cos'è il confezionamento industriale e quali sono le principali fasi che portano dalla ricezione delle sagome alla realizzazione del capo finito?»; le altre non avevano il titolo in forma di domanda): «Come vengono classificati i punti di cucitura e le cuciture?», «Quali macchine servono per cucire e come funziona l'automazione?», «Come si standardizzano i componenti e che cosa garantisce una confezione di qualità?». Nella mappa 1 il PDF ha «Scheda tecnicacaratteristiche» (refuso di impaginazione): reso «Scheda tecnica: caratteristiche». Alcune voci sono state riordinate in colonne interne per la leggibilità, parole invariate. L'argomento 4 non ha mappa propria (non inventata): si chiude con la pillola. **Mappa finale**: la mia, con i titoli delle sue 4 mappe.
3. **Il tondo della prof è morbido.** Nel video della prof la webcam è di 62 pixel: ingrandita a 270 px non si può migliorare. Sfocatura dello sfondo non applicata.
4. **Schemi e cartamodelli: rifatti in vettoriale (27/12, decisione di Sara)**: vedi sezione 7.
5. **Acquerelli** (12, dalla master): in IMG_COPERTINA la macchina da cucire riporta una scritta di marca sul corpo macchina («JUKI», visibile in copertina e in dispensa): se non va bene va rigenerata.
6. **Jingle usati come richiami** per non avere pause mute oltre 2,5 s: schede quiz (quiz, ripasso, titolo, transizione), fine mappa (repaso). Gli stessi richiami sono nel suono della verifica.
7. **Numerazione «Pagina N»** delle slide della prof: conta le slide del suo PDF (Parte 2 riparte dalla pagina del PDF). Nelle altre schede il piè di pagina porta solo la materia.
8. **A4a** finisce con la frase che apre i passanti; l'approfondimento sulla cerniera segue subito dopo, quindi un poco dopo l'argomento. L'approfondimento A4 è diviso in cerniera, orli, asole.
9. **Quiz.** Le domande sono 5 per argomento; la corretta era la prima opzione e il montaggio la sposta (A/B/C). La verifica di sbarramento ha 10 domande dal test xlsx della prof (1 corretta e 2 sbagliate scelte tra le 5, che nel file sono 6 opzioni). Soglia 80%.
10. **Compiti**: le 4 domande del PDF «Lezione 7_ Confezionamento» lette da Kore parola per parola (senza il nome della prof), seguite dalla riga «Svolgi i compiti qui sotto e premi Consegna…». `compiti.json` con le 4.
11. **Anomalie del materiale** (riportate come le dice la prof, non toccate): refusi nel PDF («tessuto,.», «capo.scarico»), numero di punto «503/504» nella slide dei punti sul rovescio, spazio in «dell' affrancatura» nell'xlsx. La trascrizione automatica ha molti errori sulle parole tecniche; corretti con un dizionario nei testi di card e sottotitoli (sagome, sopraggitto, tagliacuci, fascioni, occhiello, catenella, travetta, …). **Possono restare errori residui nelle card e nei sottotitoli**: la master ricontrolli i termini tecnici.
12. **Sottotitoli (.vtt)**: costruiti dal testo delle card (prof) e dai testi delle voci Kore, agganciati ai tempi del video finale (non da una nuova trascrizione). Attacco medio non misurato sull'audio.
13. **Tempi**: consegna oltre le 2 h 30 perché le voci e gli acquerelli sono arrivati la mattina dopo (già detto con `--serve_master`).

## 5. NON verificato
- Dimensione in pixel delle scritte delle mappe (progettate a 34-50 px; la mappa 4 è molto fitta: da misurare). La legenda della mappa finale nel video mostra solo i colori già usati man mano che si costruisce; nel PDF è completa.
- Pronuncia dei nomi (punto 301, sopraggitto, ecc.) nelle voci Kore: non riascoltata da me.
- Controllo a vista dei fotogrammi: solo i 24 dei fogli e i campioni delle schede; non ogni slide.
- Controllo di un agente separato: vedi in fondo (esito).
- Labbra e voce entro 0,04 s misurato solo per costruzione (pezzi ritagliati e rimontati con la stessa griglia di 1/30 s), non con una misura indipendente.
- Dispensa: pagine uguali agli schermi del video (125 e 120 pagine, testo invisibile presente), non controllate pagina per pagina.

## 6. Controllo dell'agente separato (leggero, solo file di consegna)
Nessun difetto bloccante. Trovati e **corretti**: «ehm» in 2 cue dei .vtt; titolo mappa 1 diverso dal rapporto. Da far guardare alla master: scritte della mappa 4, legenda mappa finale in costruzione. Non controllati da lui: audio/video veri, pronuncia Kore, metà delle pagine delle dispense, sha256.

## 7. Figure della prof rifatte in vettoriale (riconsegna 27/12)
**Cosa è stato fatto.** Le 32 immagini di schemi, tabelle e cartamodelli della prof (`figure_vettoriali/*.svg`) sono state ricostruite in SVG: (a) **tutte le scritte sono testo vero in Figtree**, rilette una per una sull'originale da agenti separati (cancellati rumori, corretti OCR e accenti, aggiunte le scritte non lette; **refusi della prof lasciati com'erano**, es. «Descricione», «sitratura», «softtetto»); (b) **righe di tabella come linee vere** con posizione e spessore al sotto-pixel; (c) **disegni e tratteggi tracciati in curve** (potrace) per strati di colore, con i colori dell'originale; (d) **le fotografie reali restano immagini** alla risoluzione originale (non sono ridisegnabili: tessuti, tasche, contapunti, foto di cuciture). Nel video le figure sono grandi (1374×614 px) e, se il testo è piccolo, la finestra scorre a tappe sulla figura ingrandita (almeno 4,5 s a finestra), con una sola card sotto. Rifatti **tutti i 12 pezzi della prof** (stessa voce, stessi tagli e tempi: durate identiche al fotogramma; ho dovuto rifarli tutti perché il numero delle slide cambia e con esso i numeri di pagina), poi due riassemblaggi, una sola ricodifica per Parte.

**Controllo a 4× da agenti separati (strumento Agent, che non hanno disegnato).** Due giri sui 32 SVG: tasselli «originale sopra, resa sotto» (`figure_vettoriali/controlli/` giro 1, `controlli2/` giro 2). Giro 1: molti difetti (testi spostati/sovrapposti, righe sottili sparite, fili viola resi neri, titoli bianchi rovinati); corretti nel motore (baseline per riga, lettere isolate al centro dello spazio, soglia per i tratti sottili, tinte di fondo, tratti scuri solo se grigi, colori del testo) e ripetuto il giro 2 sul risultato. Misura automatica: `figure_vettoriali/metriche.json` (tutto l'inchiostro scuro dell'originale entro 1 px dalla resa nel 99% dei casi per le figure al tratto; ma la resa ha anche inchiostro in più dove il testo è più pesante dell'originale).

**Difetti RESIDUI, dichiarati (il controllo al millesimo NON è pienamente superato):**
- **Righe e curve a 4×:** rette di tabella entro 1,5 px (per costruzione, misurate sul profilo). Le **curve** dei disegni sono tracciate: entro 2 px sull'inchiostro scuro, ma i **tratti grigi molto sottili** (matita) sono resi un po' più scuri/spessi; image5 e image34 hanno ancora qualche tratto spezzato; image32/26 hanno perso parte del contorno ondulato sottile.
- **Colori:** i fili viola/magenta e rossi dei punti (image2–13) sono resi un po' più scuri o virano al bordeaux/oliva; le tinte di fondo delle intestazioni sono ~5% più scure.
- **Testo:** pesi (grassetto/regolare) e corsivi non sempre uguali all'originale; apostrofi curvi resi dritti in alcune righe; piccole sbavature su «a»/«e» isolate in qualche riga; alcune scritte degradate dell'originale (image30/34) sono state lette con incertezza («ovi», «d'usione», «eucttura», «londo»).
- **Da rifare/da rivedere:** image45 (manca il primo disegno del bottone con filo orizzontale), image44 (titolo bianco «Schizzo» illeggibile e campioni a righe resi troppo neri: visibili nel foglio a 25:43 della Parte 2), titoli bianchi su fascia in image41/42.
- Le figure con foto sono raster per scelta; il testo dentro le foto non è testo.

**Verificato ora:** controllo_rapido ESITO OK su entrambe le Parti (foglio guardato: piè di pagina solo materia e pagina, schede blu a tutto schermo, nessuna fascia, nessuna pausa muta >2,5 s, nessuna schermata ferma >3 min); fotogrammi 83 699 e 88 925 = durata × 30; −16,2 e −16,1 LUFS; 188 e 199 MB; jingle quiz a +0,5 s (`controllo_jingle_Parte*.txt`, nessuna riga fuori scarto); dispense rigenerate dal video finale (170 e 153 pagine); vtt e timeline rigenerati. Voce della prof non toccata (stessi wav, stesse durate).
**NON verificato:** schermo fermo ≤90 s (Caputi) misurato solo dal controllo rapido (3 min); leggibilità a 1080p della finestra scorrevole non guardata fotogramma per fotogramma (visti i fogli e due fotogrammi); il giudizio finale sulla fedeltà delle figure è di agenti, non un confronto numerico completo.
