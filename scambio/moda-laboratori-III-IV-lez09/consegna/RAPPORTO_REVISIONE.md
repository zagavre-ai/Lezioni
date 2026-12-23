# Rapporto di revisione · Sartoria (Laboratori tecnologici ed esercitazioni)

Tag: `moda-laboratori-III-IV-lez09` · una sola Parte · durata 62 min 10 s · 1920×1080, 30 fps · circa 285 MB.
File: `Laboratori_Lez9_Parte1_1080p.mp4` (a pezzi da 90 MB: `cat *.parte_* > video.mp4`; sha256 nel file `.sha256` e nelle parti in `.parti.sha256`).

## Esito dei controlli
- `controllo_rapido.py`: **ESITO OK** sul video finale (riportato in `controllo_rapido_*.json`; foglio dei fotogrammi guardato a occhio).
- Volume: −16 LUFS; picco massimo sotto −1 dBTP (ho aggiunto un limitatore, perché le sigle del kit e i jingle superavano lo zero).
- Pause mute oltre 2,5 s: nessuna. Per ottenerlo ho messo un fondo sonoro molto leggero sotto le schede dei quiz e sulle code delle mappe e delle schede (il tick dei quiz da solo non bastava).
- Fotogrammi = durata × 30 (111 893). Nessuna schermata uguale oltre 3 minuti. Nome della prof solo nella fascia gialla; piè di pagina solo materia e «Pagina N».
- Scatto del jingle dei quiz: scarto +0,03…+0,05 s (richiesto 0,0 s; tolleranza dello strumento 0,05 s): **non è a 0,0 s**.
- Timbro della voce della prof, misurato come livello sopra 4 kHz meno livello sopra 100 Hz: originale −16,9 dB; nel video −17,6 / −17,8 / −17,8 dB (tre tratti). Dentro −9…−20 dB.

## Tagli e pause della prof
Pause oltre 1,2 s accorciate a 0,6 s solo tra due frasi: 14 pause, 13,1 s tolti. Nessun altro taglio.
Tabella della fine di ogni pezzo (tutti su frase finita):

| Pezzo | Fine nel video (min:s) | Fine nell'originale (min:s) | Ultime parole | Frase finita |
|---|---|---|---|---|
| P0 | 3:06.6 | 2:36.7 | …noi riusciamo ad ampliare o restringere determinati capi. | sì |
| T1 | 11:40.8 | 10:40.3 | …a cerchio. a rettangolo e a triangolo invertito. | sì |
| T2a | 20:36.8 | 16:03.5 | …altrimenti andremo sempre incontro. a delle situazioni errate. | sì |
| T2b | 24:59.0 | 19:40.0 | …abbiamo una sovrapposizione, in questo caso, di piegatura. | sì |
| T2c | 33:09.6 | 27:02.0 | …che riusciamo a realizzare il nostro capo tridimensionale. | sì |
| T3a | 38:00.9 | 29:14.0 | …queste cuciture permanenti ci rifacciamo al capo completo. | sì |
| T3b | 43:39.0 | 33:54.5 | …momento in cui. Parliamo della produzione tessile manuale. | sì |
| T4a | 51:09.0 | 38:56.6 | …a formare delle pieghe antistetiche nella parte dietro. | sì |
| T4b | 54:04.8 | 40:54.1 | …delle conformazioni date dalle posizioni o dall'andamento stesso. | sì |


**Proposte di taglio per Sara (non applicate):** la prof ripete la stessa frase («Al contrario, nel portamento rovesciato, il davanti appare corto…») due volte di seguito, a circa 38:43 e 38:57 dell'originale (a cavallo tra i pezzi T4a e T4b): si potrebbe togliere una delle due. Allo stesso modo ripete «rapporto diretto con il cliente» all'inizio (0:53) e alla fine (40:07). Decide Sara; non ho tolto niente. La prof ha inizio introduttivo di 155 s (sotto i 3 minuti).

## Cose da sapere (decisioni mie, da far controllare)
1. **Domande-titolo delle mappe**: le mappe della prof non hanno la domanda come titolo. Le ho scritte io con le parole dei compiti della prof. Mappa finale della lezione: costruita con i quattro titoli delle mappe della prof.
2. **Mappe 3 e 4 scambiate** rispetto all'ordine degli argomenti: la mappa «Scheda anagrafica sartoriale» (4 della prof) sta nell'argomento 3 e «Confezione, prove e sdifettamento» (3 della prof) nell'argomento 4.
3. **Colori BES** assegnati da me (pesca = concetto centrale, celeste, giallo, menta, lilla) con legenda in alto a destra.
4. **Quiz** (20 domande) scritti da me sul materiale della prof: vanno approvati dalla master. La **verifica** usa le 9 domande del test Excel (il file ne ha 9, non 10).
5. **Sottofondo dei quiz**: tick e rintocco sintetici, più un fondo sonoro leggerissimo.
6. **Schemi delle piegature** (1A, 1B, 2A, 2B, 2C) e delle lunghezze: sono illustrativi, con numeri sintetici non in scala. Non sono cartamodelli: non ho rifatto cartamodelli vettoriali del materiale della prof. **Il controllo a 4× con una sessione diversa (rette 1,5 px, curve 2 px) non è stato fatto**.
7. Nel PDF della prof manca la definizione di PLAT (la mappa dice «Schizzo tecnico o PLAT»): nel glossario l'ho definito come «lo schizzo tecnico», come nella mappa.
8. La card finale di T4b ripete la frase sul «rapporto diretto» con il cliente, già vista nell'introduzione.

## Voci Kore: due interventi miei sull'audio (da rigenerare)
- `T2_APPROF_A`: la voce ha letto ad alta voce le istruzioni di stile («dato cristallino, timbro luminoso…») e ripetuto la prima frase. Ho **tagliato i primi 15,4 s** dall'audio ricevuto (resta intera la seconda lettura). Originale conservato fuori dal ramo. **Va rigenerata.**
- `VERIFICA_INTRO`: la voce dice «dieci domande», ma il test Excel ne ha **nove**. Ho tolto «dieci domande» dall'audio; sulla scheda c'è scritto «Nove domande». **Va rigenerata dicendo «nove».** (Il testo in `testi_voci.json` sul mio ramo voci diceva dieci: errore mio.)
- Le altre voci: confrontate con il testo, le differenze sono rumore della trascrizione. Dubbi di pronuncia da ascoltare: «premi» in COMPITI, «sdifettamento» in M_FINALE e G_GLOSSARIO, «appiombo» e «imbastitura» in G_GLOSSARIO. Non ho potuto ascoltare l'audio: so solo che la trascrizione automatica li legge in modo strano.

## Anomalie del materiale della prof
- Sirena: a voce dice «cerchio, rettangolo e triangolo invertito», il PDF e il test dicono «cerchio, rettangolo o triangolo». Nelle card ho usato il PDF.
- Il nome della materia ha tre varianti («Laboratori tecnologici», «…ed esercitazioni», «ESERCITAZIONE» nel modello Gonna). Uso «Laboratori tecnologici ed esercitazioni»: da confermare.
- Refusi corretti solo nelle nostre grafiche: «curva» e «rovesciata» (minuscolo nella mappa 3) in maiuscolo.
- Le immagini 13–26 del pptx (difetti) sono piccole (678×407) e **non le ho usate**: i difetti sono spiegati con card e approfondimento.
- Il tondo della prof ha una sorgente di soli 62 px: resta morbido anche dopo l'ingrandimento di qualità.
- Gli acquerelli della master hanno un leggero bordo grigio (copertina) e vanno bene: soggetti interi, senza scritte.
- Nell'argomento 4, una slide ha l'etichetta «Parole chiave» senza parole (frase senza termini da evidenziare).

## Controllo dell'agente separato (non ha montato la lezione)
Su sorgenti, PDF e immagini (non sul video renderizzato). **Nessun difetto bloccante.** Mappe: stesse parole e struttura delle 4 mappe della prof (differenze solo di maiuscole). Card, quiz, test Excel, compiti, misure e sigle: coerenti con il PDF. Dispensa: copertina senza nome della prof.
Difetti minori segnalati e lasciati, da far valutare:
- Card T1 «saper classificare le figure:» (il PDF dice «saper classificare:»): «le figure» aggiunto da me. Card T2a e T2b con frasi ricucite dal PDF (una unisce due frasi).
- Nel test Excel (testo della prof, non toccato) la risposta giusta alla domanda 8 dice «e il fondo risulta panciuto», che non è nel PDF.
- In mappa 3 la sigla PLAT non è spiegata nella mappa (lo è nel glossario e nella pillola).
- Nelle mappe del PDF a parte il piè di pagina porta il numero di pagina del video, non 1–6.
- Nelle mappe 2 e 4 dell'originale il concetto centrale è a metà altezza; nel ridisegno è in alto, con gli stessi rami.
- Ho già corretto il giallo rimasto acceso alla fine delle mappe.

## Non verificato / non fatto
- `controllo_finale.py` non è arrivato in fondo (cerca il jingle in un percorso che qui non esiste): durata, fotogrammi (111 893 = durata × 30) e peso (297 MB) sì; lo scatto dei quiz l'ho misurato con una copia di `controllo_jingle.py` puntata a `kit/suoni/quiz.wav`.

- Sincronia labbra/voce: nessuna misura. Il video della prof è tagliato solo sulle pause e il tondo viene dallo stesso file; non ho misurato lo scarto.
- Dispensa e PDF delle mappe: pagine prese dalle immagini del video (stato finale di ogni schermata) con strato di testo invisibile. **Le schede dei quiz hanno una sola pagina per quiz** (l'ultima domanda), non una per domanda; i pezzi con animazioni sono rappresentati dalla schermata finale.
- Il PDF delle mappe contiene le 4 mappe della prof più la mappa finale; copertina con «MAPPE».
- Il foglio dei fotogrammi è in `foglio_fotogrammi_*.jpg`.
- Sottotitoli `.vtt`: trascrizione automatica del video finale, con termini corretti confrontati con il vocabolario del PDF della prof; non riletti riga per riga.
- Immagini del pptx usate: tabella tessuto e schede anagrafiche in alta risoluzione (≥1920 px); nessuna immagine web.

## File consegnati
Video a pezzi + `.sha256`, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `compiti.json`, `controllo_rapido_*.json`, foglio fotogrammi, `Dispensa_Sartoria.pdf`, `Mappe_Sartoria.pdf`, `testi_quiz.md`.
