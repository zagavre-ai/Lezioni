# RAPPORTO DI REVISIONE · alb-cucina-III-IV-lez05 · Parte 1

Materia (scritta come la scrive la prof nel suo PDF e nel video): **Laboratorio dei servizi enogastronomici · Settore Cucina**
Titolo della videolezione: **Made in Italy**
Video: `Laboratorio_enogastronomico_cucina_Lez5_Parte1_1080p.mp4`, a pezzi `.parte_00` e `.parte_01`. Gli `sha256` dei pezzi e del file intero sono nel file `.sha256`. Il file intero si ricompone con `cat`.

Lezione rifatta da zero nel modello approvato «Gonna», con la grafica di oggi. Della vecchia lezione di novembre sono state riusate solo la trascrizione, i tagli, il quiz e le voci Kore giuste.

## 1. Misure sul video finale

| Voce | Esito |
|---|---|
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz |
| Durata | 2422,67 s = **40 min 22 s**. Fotogrammi 72680 = durata × 30 (verificato) |
| Peso | **175 MB**, una sola codifica |
| Volume | **−16,5 LUFS**, picco **−1,7 dBTP** (massimo −1) |
| `controllo_rapido.py` | **ESITO OK**, arrivato in fondo. Pause mute: nessuna. Nome del docente nel piè di pagina: nessuno. Schede con fasce: nessuna. Schermate ferme oltre 3 minuti: nessuna. Titolo in copertina: 2 parole su 2. Json e foglio dei fotogrammi sono in consegna |
| `controllo_jingle.py` | Q1–Q6: scatto del jingle a +0,5 s dall'inizio della scheda, **scarto 0,000 s** su tutte e 6 |
| Foglio dei fotogrammi | Guardato per intero (24 fotogrammi). Difetti trovati e corretti: sezione 6 |

Lezione più corta di 50 minuti: va bene, c'è solo il materiale della prof. Una sola Parte.

## 2. Voce della prof

Le sue parole non sono toccate. Sono tolte solo le pause lunghe: **6 pause**, da 0,67 a 1,03 s, portate a 0,6 s, sempre tra due frasi. Nessun riassunto, nessun riempitivo, nessun taglio dentro una frase. Non propongo altri tagli.

**Timbro.** Rapporto tra acuti sopra 4 kHz e voce sopra 100 Hz, misurato sui tratti con parlato. Deve stare tra −9 e −20 dB; sotto −25 la lezione non si consegna.

| Tratto | Originale | Finale |
|---|---|---|
| Intera registrazione | −17,9 dB | |
| Introduzione (D0) | −20,0 dB | **−22,7 dB** |
| D1 (parte centrale) | | −18,9 dB |
| D2 / D3 / D4 / D5 / D6 | | −19,7 / −19,1 / −18,2 / −19,1 / −18,7 dB |

L'introduzione è 2,7 dB più scura dell'originale e un po' fuori dalla fascia −9/−20, ma molto sopra il limite −25. La master la ricontrolli all'ascolto.

**Sincronia.** L'audio della prof, confrontato con l'originale (correlazione sull'inviluppo), ha uno scarto di **0,025 s** (massimo 0,04). Questa misura riguarda solo l'audio. Video e audio di ogni pezzo sono tagliati negli stessi istanti dallo stesso file, ma **non ho fatto un'analisi labbra-voce sul video**.

### Fine di ogni pezzo della prof

| Pezzo | Minuto nel video | Ultime parole | Frase finita |
|---|---|---|---|
| D0 introduzione | 1:20 | «…andremo anche a parlare del contrasto dell'Italian sounding.» | sì |
| D1 | 8:02 | «…idoneo ed adeguato ovviamente il nostro prodotto italiano.» | sì |
| D2 | 14:40 | «…panettone di Milano o il torrone di Cremona.» | sì |
| D3 | 19:58 | «…di Ferrara in GP [IGP] e la pinza bolognese.» | sì |
| D4 | 24:29 | «…la coda alla vaccinara e l'abbacchio romano IGP.» | sì |
| D5 | 29:28 | «…in realtà fanno riferimento anche alla cucina salata.» | sì |
| D6 | 34:44 | «…essere effettivamente tutelato sotto un marchio di qualità.» | sì |

Ogni taglio cade in una pausa tra due frasi: la parola successiva comincia da 0,3 a 0,7 s dopo il punto di taglio. Le dissolvenze sono solo nel silenzio. «GP» è come lo ha scritto il riconoscimento vocale; sullo schermo e nei sottotitoli è «IGP».

### Card: 10 punti controllati con la trascrizione
Le 10 card a campione si accendono tra −0,02 e 0,00 s dall'inizio della frase corrispondente della prof (limite ±1 s). L'elenco è in `montaggio/controllo_card.json`. In un caso su dieci la prof dice la stessa cosa con parole diverse dal PDF: la card riporta la frase del PDF.

## 3. Struttura consegnata

Sigla della materia, copertina «Made in Italy» con l'introduzione della prof nel suo tondo (51 s, sotto i 3 minuti), slide degli argomenti. Poi, per ognuno dei 6 argomenti: titolo con jingle, prof con slide e card intere (al massimo 3 per slide), approfondimento animato con voce Kore, pillola di ripasso con jingle, **quiz da 5 domande (30 in tutto)**. In fondo: glossario animato (4 schede), ripasso finale argomento per argomento, verifica di sbarramento (80%), sigla finale con l'avviso dei diritti.

Argomenti: 1 Identità e tutela del Made in Italy · 2 Nord-Ovest · 3 Nord-Est · 4 Centro Italia · 5 Abruzzo, Molise, Campania e Puglia · 6 Basilicata, Calabria, Sicilia e Sardegna.

- **Mappe: nessuna.** La prof non ne ha fatte e non se ne inventano. Ogni argomento si chiude con la pillola di ripasso.
- **Compiti: nessuno.** Nel materiale della prof non ci sono compiti: niente intro «Compiti» e niente `compiti.json`.
- **Verifica di sbarramento.** Il test Excel della prof ha **10 domande** (non 15). Sono tutte e 10 nel video (`verifica_Parte1.json`).

## 4. Dispensa

`..._dispensa.pdf`: 72 pagine A4 orizzontali, stesse schermate e stesso ordine del video, con strato di testo invisibile. La copertina ha solo materia e titolo: niente numero di lezione, niente nome della docente. I numeri di pagina scritti sulle schermate sono quelli del video. Glossario e ripasso finale hanno una pagina per scheda. Non c'è il PDF delle mappe, perché non ci sono mappe.

**Non verificato:** lo strato di testo invisibile è fatto con il riconoscimento del testo sull'immagine. Può avere piccoli errori di lettura e non l'ho riletto pagina per pagina.

## 5. Anomalie nel materiale della prof

- Il PDF ripete l'elenco DOP/IGP/STG dentro il paragrafo del Friuli-Venezia Giulia. La prof non lo dice, quindi la card non c'è.
- La frase sul Monte Bianco e sul caffè alla valdostana è nel PDF ma la prof non la pronuncia: nessuna card. Compare invece nell'approfondimento del Nord-Ovest, nel testo con voce Kore approvato dalla master.
- Nome della materia: la prof scrive «Laboratorio dei servizi enogastronomici - Settore Cucina», l'avvio diceva «Laboratori…». Ho usato la dicitura della prof e ho scritto alla master. Nessuna risposta al momento della consegna.
- «Italian sounding» e gli altri termini inglesi restano come li dice la prof.
- Nessun numero è stato modificato. I testi delle card sono le frasi del PDF.

## 6. Difetti trovati dal controllo e già corretti

- Etichetta della copertina che andava a capo e toccava il titolo: ora su una riga.
- Card dell'elenco DOP/IGP/STG senza «DOP»: corretta.
- Parole chiave troncate nella colonna destra: elenco curato (massimo 5) con le sigle spiegate.
- Pillole di ripasso con 4–5 voci che uscivano dallo schermo e coprivano il piè di pagina: impaginazione adattiva, testo da 36 a 44 px (sempre sopra i 30 px).
- Schede degli approfondimenti con la quarta card sotto il piè di pagina e il titolo su due righe sopra l'etichetta: impaginazione adattiva, testo da 32 a 38 px.
- Disegno della copertina con la linea d'ombra della carta: ritagliato lo spazio intorno al soggetto, che resta intero.
- Picco audio a −0,9 dBTP: mix rifatto, ora −1,7 dBTP.

## 7. Difetti residui (da portare alla master)

1. **Acquerello del Centro Italia (`IMG_A4_centro`)**: dentro l'immagine ci sono scritte in inglese («Black Truffles», «Crispy Olive Ascolane», «Bistecca alla Fiorentina»…) e il bordo della carta. Ho chiesto `IMG_A4_centro_v2` senza scritte, **non ancora arrivata**. Nel video c'è la versione 1. Quando arriva si rifà solo l'approfondimento 4 e si ricodifica.
2. **Acquerello del Nord-Est (`IMG_A3_nordest`)**: è una fila bassa e piccola. Chiesta `IMG_A3_nordest_v2`, non ancora arrivata. Stessa sostituzione.
3. Gli approfondimenti durano 35–40 s invece di 40–60 s: il testo approvato è quello e le pause mute oltre 2,5 s non sono ammesse.
4. Alcune card restano accese oltre 60 s mentre la prof parla a lungo (non bloccante, §12).
5. Timbro dell'introduzione: −22,7 dB (sezione 2).

## 8. Cosa NON è stato verificato

- Analisi labbra-voce sul video (misurato solo l'audio contro l'originale: 0,025 s).
- Pronuncia dei nomi stranieri e latini nelle voci Kore: non posso ascoltare. La master ha segnalato come controllate QZ_INTRO, VER_INTRO e TORNA1. Le altre le ha generate la master e non so se le ha ascoltate tutte.
- Sottotitoli: il `.vtt` ha 588 cue. I termini della prof sono corretti con il vocabolario del suo PDF. I tempi delle parole delle voci Kore sono distribuiti in proporzione, non parola per parola. `sub_finale.py` non è stato usato perché dipende da un percorso che manca nel container.
- Testo invisibile della dispensa (sezione 4).
- Rilettura di tutti i fotogrammi: ho guardato il foglio da 24 fotogrammi, più le schermate di controllo di pillole, approfondimenti e copertina dopo le correzioni.

## 9. Fonti delle immagini

Nessuna immagine presa dal web. Tutti gli acquerelli sono generati dalla master con `immagini.json`. Niente fotografie di persone.

## 10. Cartella `montaggio/`

Script e pagine usati per il montaggio (senza video, senza chiavi), più `controllo_card.json` e `fine_pezzi.json`.

## 11. Controllo dell'agente separato

Eseguito da un agente separato, solo su foglio, json e file di consegna (non ha riscaricato il video). Difetti segnalati e cosa ne ho fatto:

1. Timbro dell'introduzione −22,7 dB: dichiarato in sezione 2, decide la master.
2. Compiti assenti: verificato che non ci sono nel materiale della prof; lo porto alla master.
3. Verifica di sbarramento: nel video c'è la scheda introduttiva con la voce (come per i quiz, 15 s); le 10 domande sono in `verifica_Parte1.json` e le svolge il lettore della lezione. Non c'è un segmento video con le domande.
4. Carattere spurio «§» davanti a «DOP» nel campo `ref` di `quiz_argomenti.json` e della scheda: **corretto**.
5. Strato di testo della dispensa, pagina 1: «Made In Italy» con la I maiuscola (errore del riconoscimento; il testo visibile è giusto). **Non corretto.**
6. Misure senza file di prova: ora in `misure.txt`.
7. Acquerelli e approfondimenti: già in sezione 7.

Non verificabile dall'agente: audio, sincronia, pronuncia, tagli a metà frase (confronto con la trascrizione fatto da me nella tabella della sezione 2), sigla finale (nel foglio non c'è un fotogramma: è nella timeline come SIGF e `controllo_rapido` non segnala errori).
