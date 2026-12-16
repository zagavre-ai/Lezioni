# RAPPORTO DI REVISIONE · Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · «Tessuti» (tag moda-tecnologie-III-lez08)

Una sola Parte: `Tecnologie_Lez8_Parte1_1080p.mp4` (a pezzi da 90 MB + sha256). Modello Gonna con la grafica di oggi.

## Misure (sul file finale)
- 1920×1080, 30 fps, 60,78 min (3646,6 s), 242 MB, volume −16,2 LUFS, picco −1,8 dBTP.
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti). Foglio e json in consegna: `foglio_fotogrammi_*.jpg`, `controllo_rapido_*.json`.
- Scatto del jingle dei 7 quiz (`controllo_jingle`): scarto da −0,019 a +0,019 s (tutti OK, tolleranza 0,05).
- Timbro della voce della prof (acuti >4 kHz rispetto a >100 Hz): originale −17,2 dB, finale −17,6 dB (limite −9/−20: OK).
- Pause della prof oltre 1,2 s accorciate a 0,6 s (13 pause, solo tra frasi). Prof: 51,7 min di parlato.

## Struttura
Sigla · copertina (voce di benvenuto, nessun riquadro della prof) · 7 argomenti, ognuno con: titolo + jingle, prof con card sincronizzate (tondo ripulito, fascia gialla, parole chiave, immagini della prof), un approfondimento «Lo sapevi?» con voce Kore e acquerello, pillola di ripasso (jingle), quiz da 5 domande · glossario (6 voci) · ripasso finale · verifica di sbarramento (13 domande, soglia 80%, file `verifica_sbarramento.json`) · sigla finale con avviso diritti. I quiz sono in `quiz_argomenti.json`, la timeline in `timeline_Parte1.json`, la scheda in `scheda_pubblicazione_Parte1.json`.

## Cosa manca di proposito (da regole)
- **Compiti (v2, 16/12):** aggiunti in fondo alla Parte 1, dopo la sigla finale: intro «Compiti» di 3,5 s con jingle, poi i 5 compiti della prof letti dalla voce Kore `L8_COMPITI` (una sola voce), uno alla volta con bordo giallo, e la riga finale «Svolgi i compiti qui sotto e premi Consegna…». Il resto del video non è stato toccato (solo questo pezzo e la ricodifica finale per concat). `compiti.json` consegnato con il testo della prof.
- **Mappe: nessuna.** Nel PDF e nel video della prof non ci sono mappe concettuali (solo testo e campioni): non le ho inventate (CLAUDE.md §6). Ogni argomento si chiude con pillola e quiz. Il «ripasso finale» è un riepilogo a schede (tecnologia, fibra, aspetto, peso, esempio finale), non una mappa e non ripete argomento per argomento: lo fanno le 7 pillole. Non ho usato le voci M1–M7. PDF mappe: non prodotto.
- Spiegone: non serve (una sola Parte).

## Tabella dei pezzi della prof (tagli solo nelle pause)
Vedi `tabella_tagli.md` (12 pezzi, tutti finiscono su frase intera). Le fine sono state cercate nel segnale audio (silenzio più vicino all'inizio della frase seguente) e confrontate con la trascrizione; **non le ho riascoltate una per una**.

## Tagli proposti a Sara (non fatti)
Nessuno consigliato. Il parlato è tutto tenuto. Segnalo solo, senza toglierle, le esitazioni «ehm» e alcune frasi interrotte e riprese: sono già pulite nelle card ma restano nella voce.

## Refusi corretti nelle nostre grafiche (la master ricontrolla)
bourrette→bourette; piquet→piqué; «tessuto sintetica»→«sintetico»; overcheck→over-check; chambray→Chambray; massaua→Massaua; pied-de-poule/pied-de-coq/fil-à-fil→pied de poule/pied de coq/fil à fil; crêpe de Chine→crêpe de chine; gobelin→Gobelin. Tolti i «ehm», le ripetizioni immediate e una parola interrotta. Resta «canneté/cannet» ripetuto nel parlato della prof (frase «il gros o il cannet o il canneté»).

## Anomalie e dubbi sul materiale della prof (non corretti)
- **Xlsx della prof**: domanda sull'organza dice «mano rigida ed elastica» (il PDF dice solo «mano rigida»); domanda sul mollettone dice «garzato e felpato» (il PDF: «pelo su entrambi i lati»). Le ho lasciate come le ha scritte lei.
- Quiz Q6: il distrattore «Solo oblique a 90°» è poco coerente (quiz approvato dalla master).
- Pillola R6 dice «coste diagonali, orizzontali o verticali»; il PDF dice «in diagonale, in trama, in ordito». Pillola R7 usa «elastan»: nel parlato la prof dice «filati elastici». Voci già approvate, riusate: da ricontrollare.
- PDF: «picché» (parlato e nostre card «piqué»), «baiadera» (parlato e card «bayadère»), «Il batista» nel parlato.
- La prof dice «15-40 g», «148/150»: riportati come li dice lei.
- A7 (voce): velo e mussola senza «al metro quadrato» (nel PDF c'è).

## Voci e immagini
- Voci Kore: 7 nuove (`L8_A1–A7`) e 13 già presenti riusate (BEN, R1–R7, GL, RFIN, VER). Confronto con la trascrizione: A1–A7 coincidono al 85–98% (le differenze sono dell'ASR, soprattutto sui nomi francesi); R/GL/RFIN controllati dalla master. **Pronuncia dei nomi stranieri: non ascoltata da me** (il controllo è della master). Bordi delle voci: dissolvenza 20–40 ms nel montaggio; ampiezza dei bordi non misurata.
- Acquerelli: 7 (IMG_L8_A1–A7, della master), 1376×768, mostrati interi con margine.
- Immagini della prof: 43 estratte dal PDF alla risoluzione originale (campioni, alcuni a 1500 px; altri sono piccoli, ~500 px: possibili «immagine piccola», non bloccante), capovolte nel verso giusto. **L'abbinamento tra immagine e frase detta è euristico** (posizione del termine nel PDF → prima frase in cui la prof lo nomina): alcune immagini possono comparire una slide prima o dopo. Due immagini non usate (non agganciate a una frase). Ho tolto i riquadri piccoli di sole didascalie e i loghi.
- Fonti: solo PDF della prof e acquerelli generati dalla master. Nessuna immagine dal web.

## Sottotitoli e dispensa
- `.vtt`: 823 blocchi, spenti all'avvio; sul parlato della prof il testo è quello delle card (trascrizione Gemini, tempi da Parakeet), non una nuova trascrizione.
- Dispensa A4 orizzontale (`Tecnologie_Lez8_Dispensa.pdf`, 146 pagine): le stesse slide e schede del video, copertina con materia e titolo (senza numero né nome della prof), strato di testo invisibile. Una pagina per slide (stato iniziale), pagina unica per ogni approfondimento.

## Controllo dell'agente separato (leggero)
Trovati e **corretti**: trattini di «pied de poule/fil à fil», «Gobelin», «crêpe de chine» (video, sottotitoli, dispensa rifatti). Trovati e **non corretti** (decisione master/Sara): elementi nella sezione «Anomalie». Quiz e verifica: risposte giuste confrontate con il PDF, 13/13 per la verifica e tutte le risposte dei 7 quiz.

## Non verificato
Sincronismo labbra (scarto 0,04 s): per costruzione audio e video del tondo vengono dallo stesso tratto dell'originale, **non misurato**. Nessun riascolto delle voci. Verifica visiva solo sul foglio (24 fotogrammi), non su tutte le slide. Schermate ferme oltre 90 s (Caputi): le card cambiano a ogni frase, ma il controllo automatico misura solo oltre 3 minuti. Qualità degli acquerelli e coerenza immagine/frase: guardata solo a campione. Nelle schede «Lo sapevi?» il fondo è bianco (non blu): scelta fatta perché il soggetto è un acquerello su carta bianca.


## Aggiornamento v2 (compiti, 16/12)
- Durata ora 62,2 min (prima 60,8), 268 MB, 3 parti da 90 MB + sha256. Controllo rapido: **ESITO OK** (LUFS −16,2, picco −1,8 dBTP, nessuna pausa muta, nessuna schermata ferma oltre 3 min). Foglio fotogrammi e json rigenerati; l'ultimo fotogramma mostra la scheda Compiti.
- Scatto del jingle dei quiz rimisurato sul video nuovo: scarto ≤ 0,02 s su tutti e 7.
- Voce `L8_COMPITI` (79,4 s): trascritta e confrontata parola per parola con il testo: coincide (205 parole; differenze solo di trascrizione: «vichy/visci», «batista/abatista», «mussola/musola», «cento/100»). Bordi: ampiezza 0,0 negli ultimi/primi 50 ms. Pronuncia di «fil à fil», «vichy», «Galles»: non riascoltata da me.
- Anomalia nel `compiti.json` del master: nel compito 5 il testo era «2 100𝑔/𝑚» (100 g/m² con l'esponente staccato). Sullo schermo e in `compiti.json` ho scritto «100 g/m²»; la voce dice «cento grammi al metro quadrato». Le altre parole sono quelle della prof. Il titolo del json è «Compiti» (senza numero di lezione, come da regola).
- Sottotitoli, timeline e scheda rigenerati sul video finale (842 blocchi; «100 g/m²» nei sottotitoli).
- **Non fatto:** la dispensa A4 non ha la pagina dei compiti (non richiesta dal master per questo giro): resta com'era, 146 pagine. Aggancio dei tempi dei singoli compiti alla voce: guardato su due fotogrammi, non su tutti i passaggi. Il resto del video è identico alla v1: non ricontrollato oltre il controllo rapido.
