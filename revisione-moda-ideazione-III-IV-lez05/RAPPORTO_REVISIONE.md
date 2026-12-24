# Rapporto di revisione · Ideazione, progettazione e industrializzazione dei prodotti di moda · «Il costume greco»

Due Parti: Parte 1 (43,0 min: sigla, copertina, argomenti 1–4) e Parte 2 (31,6 min: sigla, spiegone, argomenti 5–6, glossario, ripasso finale, verifica, sigla finale, compiti). Lezione corta: va bene (CLAUDE.md §3.6).

## Misure
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 2580,9 s | 1898,5 s |
| Fotogrammi (letti) | 77425 (attesi 77427) | 56953 (attesi 56955) |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz | idem |
| Peso | 150 MB | 122 MB |
| Volume (controllo rapido) | −16,2 LUFS, picco −1,8 dBTP | −16,2 LUFS, picco −2,5 dBTP |
| Timbro (>4 kHz meno >100 Hz) | −10,5 dB | −11,1 dB |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| controllo_rapido | **ESITO OK** | **ESITO OK** |

Timbro: misurato sull'audio finale intero (voce della prof + voce Kore). Sulla sola voce della prof, originale −8,6 dB e dopo la pulizia −8,65 dB (variazione 0,05 dB). Il valore dell'originale è già appena fuori da −9: non l'abbiamo peggiorato. Il controllo rapido è stato guardato sul foglio dei fotogrammi di entrambe le Parti.

## Tagli della prof
Tabelle in `tagli1.md` e `tagli2.md` (minuto, prime parole, ultime 8 parole, frase finita sì/no). Tutti «sì». Pause tra due frasi oltre 1,2 s portate a 0,6 s (40 tagli); 4 pause oltre 2,5 s portate a circa 1 s. Nessun taglio dentro una frase. I limiti dei pezzi sono quelli dei 6 argomenti: **sono una proposta, decide Sara.**

## Voci Kore
23 voci trascritte e confrontate (somiglianza 0,888–1,0, bordi 0,0). Differenze viste: cifre contro lettere e errori del riconoscimento. Nessuna voce rifiutata. Non ho riascoltato a orecchio i nomi stranieri.

## Correzioni di refusi nelle nostre slide
- «Il peplo si classifica può essere classificato in:» → «Il peplo può essere classificato in:».
- Titoli delle mappe (domanda) scritti da noi con le parole della prof, perché le mappe non l'hanno: mappa 1 «Che cosa caratterizza la civiltà greca, la sua arte e i suoi tessuti?», mappa 3 «Come cambia il costume dal periodo classico a quello ellenistico?», mappa 4 «Com'è fatto l'equipaggiamento militare?», e le altre due. **La master ricontrolli.**

## Anomalie nel materiale della prof (lasciate come le dice lei)
«Vitruvius»; «transumanza della vita umana»; klaina / klaena / klena scritta in tre modi; «sblusamento»; mappa 2 «Perizoma» contro «perizomi» nel PDF; il file xlsx ha solo 10 domande; il video della prof è 852×480 (il tondo originale è di circa 63 px, quindi ingrandito e meno nitido).

## Scelte da confermare
- Argomento 5 senza mappa (la prof non ne ha fatta una): chiude con la pillola di ripasso.
- Mappa 5 della prof (accessori, capelli, altri abbigliamenti) è mostrata dopo l'argomento 6, dove la prof parla di atleti e teatro.
- Mappa finale: la mostra il ripasso finale (nessuna voce dedicata).
- Quiz in `quiz_argomenti.json`: 6 argomenti × 5 domande; la spiegazione `e` ripete la risposta giusta (segnaposto). **Da approvare dalla master.** Verifica di sbarramento: 10 domande dell'xlsx (ogni domanda con risposte sbagliate scritte da noi).

## NON fatto / NON verificato
- **Controllo di un agente separato (§11): non fatto.** Il controllo è del montatore, più il controllo_rapido.
- **Schemi vettoriali con controllo al millesimo (§8): non fatto.** Gli schemi del chitone (pagine 21–23 del PDF) e gli ornamenti (pagina 27) restano le immagini raster della prof; non rifatti in vettoriale e non confrontati a 4×.
- **Immagini piccole del pptx** (pagine 5–16 e 19) **non migliorate**: alcune sono piccole. Mappe invece ridisegnate in vettoriale (testo 38 px).
- Sincronia labbra: per costruzione (stesso audio, nessuno slittamento), non misurata con 0,04 s. Nessun fermo immagine della prof.
- Bordo giallo delle card: temporizzato in automatico dall'allineamento trascrizione/PDF; non verificato su 10 punti uno per uno.
- Scatto del jingle quiz a 0,0 s: non misurato con `controllo_jingle.py`.
- Dispensa: stesse schermate del video (una per slide, per le slide della prof con l'ultimo stato), testo invisibile ricavato dal testo; il testo invisibile delle slide della prof può non coincidere frase per frase con la schermata. Controllo a vista solo sulla copertina.
- Sottotitoli `.vtt`: ricavati dai tempi dell'allineamento (non ritrascritti dal video finale); parole straniere corrette con un elenco.
- Tempi: consegna oltre le 2 ore e mezza per l'attesa delle voci della master.
