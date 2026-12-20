# Rapporto di revisione · Psicologia · «La statistica: “misurare” i fenomeni» · Parte 1 (unica)

Video `Psicologia_Lez16_Parte1_1080p.mp4` · 43,2 min (2592,5 s) · 1920×1080 · 30 fps · 77.774 fotogrammi (= durata × 30) · 273 MB · AAC 192k 48 kHz.
Una sola Parte: la lezione è più corta di 50 minuti con il solo materiale del docente (consentito, nessun riempitivo).

## Misure (verificate)
- Volume −16,0 LUFS, picco −1,1 dBFS (loudnorm in due passaggi, TP −1,5).
- Pause mute oltre 2,5 s: nessuna. Schede che non riempiono lo schermo: nessuna. Schermate identiche oltre 3 min: nessuna.
- Jingle `quiz.wav` a +0,5 s dall'inizio delle schede quiz: scarto 0,000 s su Q1–Q4 (`controllo_jingle.py`).
- Timbro della voce del docente: rapporto sopra 4 kHz / sopra 100 Hz −17,1 dB nel finale contro −17,2 dB nell'originale (differenza 0,1 dB; limite −9/−20).
- Labbra/voce: webcam e audio escono dagli stessi intervalli dello stesso file, con lo stesso `-ss`/`-t`: sincronismo per costruzione. **Non misurato** con uno strumento a parte.
- Fotogrammi dei pezzi del docente = fotogrammi previsti (P0 4997, PA 11633, PB 13540, PC1 11147, PC2 7181, PE 5985).

## Tagli del docente (tutti in pausa, a fine frase)
| Pezzo | Fine nel video finale (min:s) | Ultime parole | Frase finita |
|---|---|---|---|
| Introduzione sulla copertina (0,45–167,0 s dell'originale) | 3:20 | «…l'oggetto della ricerca statistica.» | sì |
| Argomento 1 | 10:10 | «…i risultati della nostra ricerca.» | sì |
| Argomento 2 (con una pausa lunga accorciata 743,0–744,95 s, tra due frasi) | 19:12 | «…rispetto all'altro» | sì |
| Argomento 3, parte 1 | 27:26 | «…distribuiti e sparpagliati tra loro.» | sì |
| Argomento 3, parte 2 | 32:01 | «…del risultato ottenuto.» | sì |
| Argomento 4 | 37:14 | «…incarnano e illustrano le nostre ricerche sul campo.» | sì |
Le frasi sono controllate sulla trascrizione automatica (non rivista parola per parola).

## Cose da controllare / anomalie (per la master)
1. **Controllo rapido ufficiale NON concluso:** manca `tesseract` su questa macchina (installarlo non è stato consentito) e `controllo_rapido.py` si ferma. Ho eseguito le stesse misure senza OCR con un mio script (`controllo_rapido_*.json`, esito «OK senza OCR»). Piè di pagina (solo «PSICOLOGIA» e «Pagina N», prodotto dal codice) e titolo in copertina sono verificati a vista sul foglio, **non con l'OCR**. Se serve l'esito ufficiale, va lanciato dove c'è tesseract.
2. Il foglio dei fotogrammi è stato guardato sulla versione precedente del montaggio; sulla versione finale ho riguardato a vista solo i punti corretti (titolo pagina 17–18, compiti). Un agente separato dovrebbe riguardare il foglio finale.
3. **Quiz scritti da me** (20 domande, 5 per argomento) a partire dal materiale del docente: la master deve approvarli. La verifica di sbarramento usa le 10 domande del suo Excel (soglia 80%).
4. **Titoli delle mappe 1–3 del PDF** (usate come mappe finali) scritti da me con parole del docente: «I concetti di “carattere” e di “frequenza”: che cosa sono?», «Che cosa sono le distribuzioni di frequenze?», «Quali sono gli indici statistici?». Le mappe 4–6 hanno la sua domanda.
5. Voce Kore della pillola 1: «Una indagine»; sullo schermo «Un'indagine». Voce della mappa 2: «areogrammi»; sullo schermo corretto in «aerogrammi» (refuso del docente, corretto nelle nostre grafiche e nei sottotitoli; «abliogrammi» → «ideogrammi»).
6. Didascalia dell'immagine della mappa dell'Italia: «SARS-CoV-2: il virus che causa il Covid-19», aggiunta da me per rispiegare la sigla che compare nell'immagine del docente. Anche «ISTAT» compare dentro le immagini del docente e non è rispiegata.
7. **Webcam a bassa risoluzione:** il video originale è 1092×614 e il docente è 235×138 px; il riquadro 4:3 è un ingrandimento di 2,24×, ripulito ma morbido.
8. Immagini del docente (≈1000 px di larghezza) mostrate fino a ≈1250 px: leggermente morbide. Non ritoccate.
9. Sottotitoli del docente da riconoscimento automatico, **non riletti parola per parola** (es. «ortogrammi» potrebbe essere stato frainteso).
10. Dispensa: A4 orizzontale, 23 pagine, pagine come nel video senza la colonna del docente; la copertina ha solo materia e titolo. **Strato di testo invisibile non aggiunto a parte**: il testo è selezionabile (generato da HTML), ma le etichette in maiuscolo spaziato (es. «01 · IL CARATTERE…») si leggono lettera per lettera nella sintesi vocale.
11. PDF Mappe: 7 pagine (copertina con «MAPPE» + 6 mappe), vettoriali.
12. Non verificati: pronuncia di ogni voce Kore (ascolto), confronto parola per parola delle voci (fatto dalla master), bordi delle voci (<0,03).
13. Le card delle slide riprendono le frasi del PDF del docente (non il parlato); sulle slide di deviazione standard ho aggiunto i numeri «1 ·»–«4 ·» ai passaggi.

## Consegna
Video in pezzi da 90 MB (`.partNN`, ricomporre con `cat`), `sha256.txt`, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `compiti.json`, `quiz_argomenti.json`, `verifica_finale.json`, dispensa e mappe PDF, foglio fotogrammi e json del controllo.

## Esito del controllo separato (agente leggero, sul foglio e sui file)
Nessun difetto bloccante. Note:
- Compiti: testo a 28 px (minimo della regola); il foglio ha solo 24 istanti, non mostra tutti e 4 i compiti, che invece sono sullo schermo (controllati sul fotogramma a 87 s della scheda).
- Mappa finale in costruzione: nel piè di pagina c'è solo «PSICOLOGIA», senza «Pagina N» (lieve, non bloccante).
- Il foglio non mostra sigla iniziale, sigla finale, quiz e verifica (campionamento largo): sigla finale e «Compiti» non riguardate a grandezza piena sul video finale.
- «Nessuna schermata identica oltre 3 min» e «nessuna pausa mute oltre 2,5 s»: misurati dallo script (silencedetect −45 dB; confronto di miniature ogni 15 s), non a occhio.
- La timeline contiene solo titoli, quiz, verifica e compiti (come richiesto dal kit).
- Scatto del jingle: 0,000 s.
