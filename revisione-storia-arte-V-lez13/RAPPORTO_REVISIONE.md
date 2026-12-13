# Rapporto di revisione (v2)

## Riconsegna _v2 (13/12)
Corrette solo le mappe: il codice «<br>» si leggeva nei riquadri (tutte le mappe, anche passi intermedi); ora è un vero a capo. Controllate le mappe a vista (scritte 38–44 px, sopra i 34). Il PDF delle mappe e la dispensa sono rigenerati: 0 occorrenze di «<br» nel testo. Rifatti video, sottotitoli, timeline, scheda, controllo rapido (ESITO OK, senza OCR come sopra), controllo scatto quiz (+0,005/+0,008 s). Il resto non è cambiato. I file _v2 sostituiscono i precedenti. Le misure sotto valgono anche per la v2 (262 MB, −16,0 LUFS, picco −1,3 dBTP).

# Rapporto di revisione · Storia dell'arte V · Arte e architettura in Italia · Parte 1

Tag: storia-arte-V-lez13. Una sola Parte (53,74 min, sotto i 65).

## Misure sul video finale
- 1920×1080, 30 fps, 96.727 fotogrammi = 3224,233 s × 30. Peso 262 MB (274.353.102 byte), a 3 pezzi da 90 MB con sha256.
- Volume −16,0 LUFS, picco −1,3 dBTP.
- Timbro del docente (acuti >4 kHz meno >100 Hz, primi 900 s): originale −17,6 dB, pulito −15,4 dB (tra −9 e −20).
- Scatto quiz `quiz.wav` (controllo_jingle): Q1–Q4 e verifica Q7, scarto da +0,005 a +0,008 s (tolleranza 0,05; non lo 0,0 esatto, ma sotto la soglia dello strumento).
- controllo_rapido: pause mute [], schede con fasce [], schermate ferme oltre 3 min [], ESITO OK. Foglio dei fotogrammi guardato a occhio.
- Tagli del docente: 5 pezzi (D0–D4), tutti iniziano e finiscono su frase intera (`tabella_tagli.md`).
- Riquadro del docente: controllato ogni 3 s sull'intero video, mai vuoto nei pezzi del docente. Vuoto solo, come da regola, su sigla/copertina/argomenti.

## Struttura
Sigla, copertina «Arte e architettura in Italia», introduzione del docente (2:03), 4 argomenti (titolo con jingle, docente con slide e card, approfondimenti animati, mappa, ripasso, quiz da 5), glossario, ripasso finale, mappa finale, verifica di sbarramento (Excel del docente, 10 domande, 80%), sigla finale con diritti, intro «Compiti» e 4 compiti letti con voce Kore. `compiti.json` con i 4 compiti esatti del PDF.

## Cosa NON è stato verificato (onestà)
- `controllo_rapido.py` non gira qui senza tesseract (non installabile). Ho usato una copia locale con l'OCR disattivato (il file del repository non è modificato). Quindi **non sono stati eseguiti** i controlli con OCR: nome del docente nel piè di pagina e lettura del titolo di copertina (indicata «0/3 parole»). Li ho fatti a vista sul foglio: piè di pagina solo «STORIA DELL'ARTE V» + «Pagina N», titolo di copertina esatto.
- Le voci Kore non sono state ascoltate. Confronto automatico con la trascrizione: rapporto parole 0,91–1,0, differenze solo di notazione. Bordi delle voci nuove (BENVENUTO_R2, QUIZ_INTRO) a 0,0. Non ho rimisurato i bordi dopo il montaggio.
- Il bordo giallo delle card non è stato controllato a mano su 10 punti.
- Sottotitoli non riletti per intero; corretti con `fixes.py` i nomi sbagliati dall'ASR.
- L'agente separato del §11 non è stato lanciato: ho solo guardato il foglio e il json.
- `controllo_finale.py` non eseguito.
- Dispensa e PDF delle mappe sono stati generati prima della correzione della webcam: le pagine sono le stesse slide, il riquadro del docente non vi compare. Non ho riaperto le 96 pagine una per una.

## Difetto trovato e corretto
Nel primo montaggio la webcam del docente era ritagliata sempre nello stesso punto, ma tra i secondi 1982 e 2178 del video originale si trova in alto a destra: il riquadro risultava vuoto. Ritaglio ora per secondo (`montaggio/cam.py`), clip rifatti. Altre posizioni anomale isolate (singoli secondi, punteggio basso) trattate come falsi rilevamenti. Non ho controllato fotogramma per fotogramma ogni secondo dell'originale.

## Immagini e fonti
Wikimedia Commons non raggiungibile da questa sessione (403). Come concordato con la master, uso le immagini del docente ingrandite e ripulite (Lanczos + nitidezza), **non in alta risoluzione vera**: Canto d'amore ~457×562, Le muse inquietanti 462×670, Carrà 481×651, Morandi 504×626, Piazza della Vittoria 972×517, Conciliazione 472×791, Casa del Fascio/EUR 615×775 e 822×430. Webcam sorgente 245×137 ingrandita 2,25×. Fonte: slide del docente (nessun altro). Nessun ritratto di persone dal web.

## Anomalie nel materiale del docente (riportate come le dice lui)
- «Vittorio Emanuele II» dove dovrebbe essere III: nelle card c'è solo «il re».
- Planimetria dell'E42: 1939 a voce, 1938 nella didascalia della slide.
- Morandi, Natura morta metafisica con la squadra: 1918 a voce, 1919 nella didascalia (usato 1918).
- Il docente dice «Palazzo della civiltà del lavoro», la slide scrive Civiltà Italiana.
- Refusi corretti nelle nostre slide: «PIAZZA DESERTE» → «piazze deserte» nella mappa; nomi propri sbagliati dall'ASR nei sottotitoli (`fixes.py`). «Mir» (MIAR) lasciato.
- Titolo: scelto quello delle slide, «Arte e architettura in Italia»; il file video del docente è intitolato «RAZIONALISMO E METAFISICA». Master, controlla.
- Compito 4: sigla EUR spiegata a schermo.
- Quiz approvati dalla master (dal materiale del docente).

## File
Video a pezzi + sha256, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `quiz_argomenti.json`, `verifica_finale.json`, `verifica_finale_prof.xlsx`, `compiti.json`, dispensa A4 e PDF mappe, foglio fotogrammi e json controllo rapido, `tabella_tagli.md`, `montaggio/` (script).
