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
- **Controllo di un agente separato (§11):** per la prima consegna non fatto. Per gli schemi vettoriali del 27/12 sì (vedi sotto).
- Schemi del chitone e ornamenti: vedi «Aggiornamento 27/12» sotto (ridisegnati in vettoriale, ma **non conformi** alla tolleranza del §8).
- **Immagini piccole del pptx** (pagine 5–16 e 19) **non migliorate**: alcune sono piccole. Mappe invece ridisegnate in vettoriale (testo 38 px).
- Sincronia labbra: per costruzione (stesso audio, nessuno slittamento), non misurata con 0,04 s. Nessun fermo immagine della prof.
- Bordo giallo delle card: temporizzato in automatico dall'allineamento trascrizione/PDF; non verificato su 10 punti uno per uno.
- Scatto del jingle quiz a 0,0 s: non misurato con `controllo_jingle.py`.
- Dispensa: stesse schermate del video (una per slide, per le slide della prof con l'ultimo stato), testo invisibile ricavato dal testo; il testo invisibile delle slide della prof può non coincidere frase per frase con la schermata. Controllo a vista solo sulla copertina.
- Sottotitoli `.vtt`: ricavati dai tempi dell'allineamento (non ritrascritti dal video finale); parole straniere corrette con un elenco.
- Tempi: consegna oltre le 2 ore e mezza per l'attesa delle voci della master.

## Aggiornamento 27/12 (sera) · schemi p. 21–23 e p. 27 in vettoriale, ricalcati sull'inchiostro
Rifatte solo le scene con le quattro immagini; la voce della prof non è toccata. Cambia solo la Parte 2 (argomento 6); la Parte 1 è identica.

**Tolleranza.** Le misure del primo giro erano già in pixel della sorgente (1 unità SVG = 1 px, viewBox = pixel del raster): gli SVG a mano libera erano fuori (51–84 % entro 2 px). Come da indicazione della master, ho rifatto gli schemi **ricalcando le linee sull'inchiostro ripulito** (tracciato di contorno e a linea centrale), con le scritte come testo vero e nessun `<image>`/base64 (grep = 0). File in `schemi_vettoriali/`; font Jost (OFL) per i titoli di image18 in `fonts/`.

**Controllo di un agente separato** (non ha disegnato né tracciato; `controllo_finale_4.md`, codice suo). Percentuale dell'inchiostro scuro (luminanza < 110) dell'originale entro 1,5 / 2 px dal disegno, e viceversa:

| Schema | Originale → SVG | SVG → originale |
|---|---|---|
| image15 Dis. 2 | 99,7 / 99,8 | 97,2 / 98,3 |
| image15 Dis. 3 | 99,8 / 99,9 | 98,4 / 99,1 |
| image16 (Dis. 4), intera | 98,3 / 99,0 | 99,0 / 99,4 |
| image17 figure 1, 2, 4 e cilindri | 99,3–99,7 / 99,4–99,8 | 99,6–100 |
| image18 meandri, cerchi, spirali | 98,4–99,1 / 98,6–99,8 | 97,1–99,9 |
| image18 titoli A e B | 99,5–99,7 | 99,6 |
| image18 titolo C | 99,1 / 99,2 | **83,7 / 85,6** |

**Le linee scure sono dunque entro 1,5 / 2 px della sorgente**, tranne il titolo C di image18 (lettere sfocate dell'originale rese più scure: scritta vera, ma sotto il 98 %). Le scritte «Dis. 2/3/4» e i titoli A e B coincidono entro 3 px (Dis. 3 a destra −3 px), nessuna lettera mancante.

**Residui (non di linea) che il controllore segnala:**
- **image15: il controllore lo dà «BLOCCANTE» per l'aspetto**, non per le rette. Capelli a macchie grigie piatte senza fili e riflessi; volti a campiture piatte con contorno grigio di 2–4 px; il cilindro di Dis. 3 senza la trama del lino e senza sfumatura (scarto colore medio 11,8, massimo 21,4); pieghe di Dis. 3 a trattini; con soglia adattiva (anche i tratti medio-chiari) ~87 % entro 2 px del mio inchiostro nell'originale. **La master decide se basta.**
- image16: capelli quasi neri a blocchi, ombre delle maniche «a nuvola», pieghe sottili a trattini, 2–3 macchie nere di 8–12 px all'orlo (scarto colore medio 4, massimo 28).
- image17: capelli della figura 4 e volti a chiazze, una macchia rosa di ~25×30 px sulla spalla sinistra della figura 4, cilindri con chiazze a bordo netto al posto del degradé.
- image18: spirale piccola a sinistra (scarti fino a 6–10 px), terza spirale rossa/oro con interno ridisegnato e fascia beige di 40×130 px, cunei scuri di 6–10 px nei cerchi.
- Controllo a 4× fatto su ritagli rappresentativi, non su ogni pixel; resa verificata solo con Chromium.

**Nelle slide**: le immagini larghe sono sotto le card a tutta larghezza (1330 px, prima 470 px); il Dis. 4 a destra più grande. Il testo delle card non cambia.

**Ricodifica**: Parte 2 ricodificata una volta (stessa timeline, 1898,5 s, 56953 fotogrammi; audio copiato senza ricodificare, −16,2 LUFS). `controllo_rapido` Parte 2: **ESITO OK** (foglio nuovo allegato). Dispensa e PDF delle mappe rigenerati. Non rifatto: sottotitoli (tempi invariati).
