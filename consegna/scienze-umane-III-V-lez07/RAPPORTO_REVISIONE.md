# Rapporto di revisione · Scienze umane · «Le grandi religioni del mondo» · Parte 1 (unica)
Tag `scienze-umane-III-V-lez07` · 22/12/2026. Una sola Parte: 51,64 min (3098,27 s), 92 948 fotogrammi = durata × 30, 333 MB, 1920×1080 30 fps, x264 veryfast, AAC 192k 48 kHz.

## Misure (controllo_rapido.py sul video finale: ESITO OK)
| Misura | Valore |
|---|---|
| Volume | −16,0 LUFS, picco −2,4 dBTP (misurato) |
| Pause mute oltre 2,5 s | nessuna (misurato) |
| Schermate identiche oltre 3 min / nome del prof nel piè di pagina / schede con fasce | nessuna (misurato) |
| Titolo in copertina | 4/4 parole lette (OCR) |
| Scatto jingle quiz a 0,0 s | Q1–Q7: scarto +0,005/+0,006 s (controllo_jingle.py) |
| Timbre del prof (acuti >4 kHz vs >100 Hz) | pezzi 1–7 da −17,1 a −19,6 dB (originale −16,5…−19,5): dentro −9/−20. Pezzo 0 (intro di 40 s) −20,1 dB, originale −16,2: al limite |
| Sincronia audio del prof | scarto misurato contro l'originale: 0,000 s su tutti i pezzi (era 0,025 s per la latenza del filtro, compensata) |

## Struttura
Sigla 15 s → copertina con benvenuto Kore (senza riquadro del prof) → intro del prof sopra la copertina (40 s) → «Di cosa parliamo» (Kore) → 7 argomenti: titolo con jingle · prof con slide · approfondimento «Lo sapevi?» (Kore, 38–61 s) · mappa del prof (argomenti 1, 4, 5, 6, 7) · ripasso 5–6 righe · quiz 5 domande → glossario (10 voci) → ripasso finale → verifica di sbarramento (10 domande dell'Excel, 80%) → sigla finale con avviso diritti → intro «Compiti» → compiti letti da Kore con bordo giallo, uno alla volta, riga finale.
Pause del prof oltre 2,5 s accorciate a circa 1 s: 2 (a 143 s e 293 s della sorgente), mai dove cambia la slide.
`t_verifica` = 3010,77 s, `t_compiti` = 3090,83 s (in scheda_pubblicazione_Parte1.json).

## Tabella dei tagli del prof
(vedi `tabella_tagli.md`) Tutti i pezzi cominciano 0,15 s prima della frase e finiscono su frase finita (punto/interrogativo) secondo la trascrizione automatica; fine di ogni pezzo: minuto, ultime parole, «sì» in tutte le 8 righe. Verificato solo sulla trascrizione, non ascoltando.

## Decisioni da confermare
1. **Mappe: il prof ne ha fatte 5, non una.** Tutte ridisegnate in vettoriale (colori BES, legenda, ramo per ramo con la voce, mappa intera ferma 4 s). La mappa dei tre monoteismi cade alla fine dell'islam (argomenti 2, 3 senza mappa propria). **Non c'è una «mappa finale» unica: non l'ho inventata.**
2. Titoli delle mappe: il prof non ha la domanda come titolo; l'ho scritta con le sue parole (es. «Quali sono le religioni monoteistiche?»).
3. **Quiz da 5 domande per argomento (35) scritti da me dal materiale del prof: da approvare** (`quiz_argomenti.json`, con la frase di riferimento).
4. Slide: il PDF del prof ha frasi più lunghe di 3 card a 40 px; ho diviso: «cinque pilastri (1) e (2)», «Le quattro nobili verità» / «La via della liberazione…», conferme cristiane in 2 slide, taoismo / confucianesimo e shintoismo. Le card del PDF sono tutte intere. Nelle parti in cui il prof racconta prima di leggere le slide, la card si accende quando comincia a parlare di quel punto (non sempre la frase letta alla lettera).
5. A7_APPROF: la voce Kore ripeteva due volte «eliminando le disuguaglianze». Ho tagliato la ripetizione (0,02 s di dissolvenza) sul file ricevuto e richiesto la R2 alla master: **se arriva, basta sostituire e rifare solo il pezzo**.

## Refusi corretti e anomalie nel materiale del prof
Corretti nelle nostre slide/mappe/dispensa: «medio Oriente»→Medio Oriente; «india»→India; «africa»→Africa; «dio»→Dio (slide e mappe); «Neviìm/Ketuvìm»→Nevi'im/Ketuvim (grafia da ricontrollare); «Buddismo Theravada/Mahayana»→buddismo; «(shabbat)»→Shabbat; «accumunate»→accomunate (mappa 5).
Anomalie lasciate come le dice il prof: la slide dice «retto comportamento» nell'ottuplice sentiero, a voce il prof dice «retta azione, retta sussistenza…» (nell'approfondimento Kore ho usato le parole dette a voce); nel PDF mappe l'islam è «fondata da Maometto» mentre le slide dicono «VII secolo d.C.»; la trascrizione automatica del prof contiene errori (nomi propri), usata solo per i tempi.

## Cosa NON ho verificato
- Labbra/voce: misurato solo lo scarto audio contro l'originale (0,000 s); non guardato fotogramma per fotogramma.
- Ascolto delle voci Kore con nomi stranieri: solo trascrizione automatica (le differenze sono numeri scritti in lettere, sigle e nomi stranieri; master ha già controllato). «navi o aerei»: la trascrizione sente «navi o aeree» in A7 e glossario: da ascoltare.
- Immagini: non ho aggiunto immagini esterne (nessuna fonte da citare); negli inserti solo testo e grafica.
- Sottotitoli: .vtt fatto sui tempi del video finale ma sul testo della trascrizione automatica pulita da riempitivi e correzioni di termini: **da rivedere**. Le voci Kore hanno tempi per frase proporzionali ai caratteri.
- Dispensa: PDF con testo vero selezionabile (vettoriale, non c'è bisogno dello strato invisibile); non ho confrontato a occhio ogni pagina col video. Pagina 2 e glossario/compiti incluse.
- Controllo separato del §11: eseguito da un agente distinto sul foglio, sul json e sui file della consegna (esito in fondo).
- Bordo giallo con la frase (10 punti): non misurato; ±1 s atteso, controllato solo a campione sul foglio.
- Webcam: nel video sorgente il riquadro del prof è 247×139 px: ingrandito 2,2× (nitidezza limitata).
- Compressione: i pezzi delle schede blu sono a CRF 24 (non 19) per stare sotto i 400 MB; prof e slide a CRF 19/21.

## Esito del controllo leggero separato (agente distinto, su foglio, json e file)
Nessun difetto bloccante certo. Rilievi e risposte:
- Il foglio (24 istanti regolari) non arriva alla sigla finale e all'intro «Compiti» (50:15–50:23 in timeline): non confermati a vista, solo da timeline e json.
- Numeri di pagina non crescenti sul foglio (Pagina 6 a 3:13, Pagina 4 a 5:22): l'ordine delle slide nel video segue quello del prof e la dispensa è generata nello stesso ordine; non ho confrontato pagina per pagina: da ricontrollare dalla master.
- Domanda 8 della verifica: «vecchiaià» è un refuso del file Excel del prof, corretto nella nostra copia (vecchiaia). Domanda 3: «criticisti» lasciato come nell'Excel del prof (parola dubbia): alla master.
- Scritte delle mappe: dimensione in px non misurata.
- Glossario (48:24): scheda bianca come le slide, non blu: da valutare dalla master (è in stile slide con card a bordo giallo).
- `t_compiti` (3090,83 s) = momento in cui la voce dice la riga finale «Svolgi i compiti…»; la scheda COMPITI comincia a 3023,3 s (le due cifre sono eventi diversi).
- Mappe per gli argomenti 2 e 3: non esistono mappe separate del prof (la mappa dei monoteismi, argomento 4, le riassume).
