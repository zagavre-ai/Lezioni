# RAPPORTO DI REVISIONE · «Il ’400 italiano» (moda-ideazione-III-IV-lez12)

Materia: Ideazione, progettazione e industrializzazione dei prodotti di moda · Tecnico Sistema Moda, III-IV anno.
Lezione nuova, grafica del modello «Gonna». Due Parti: **Parte 1** 50:08 (sigla, copertina, argomenti 1-3), **Parte 2** 39:21 (sigla, spiegone, argomenti 4-5, glossario, ripasso finale, mappe, verifica, sigla finale, Compiti).
Parte 2 è sotto i 50 minuti: il materiale della lezione è finito (regola: non si allunga).

## 1. Cosa è stato fatto
- Video 1920×1080, 30 fps, x264 CRF 19, AAC 48 kHz stereo. Fotogrammi = somma dei pezzi (90 230 e 70 840), peso circa 160-170 MB a Parte.
- Prof nel tondo ripulito (circa 2×) con fascia gialla, colonna destra, card intere (max 3), Parole chiave dalle parti in grassetto, bordo giallo quando comincia la frase.
- Schede blu animate (titolo, ripasso, quiz, riepilogo, verifica, compiti), mappe del docente ridisegnate in vettoriale e costruite ramo per ramo, glossario, spiegone, quiz da 5 domande (soglia 80%), verifica dell'Excel (13 domande, servono 11 giuste), compiti letti da Kore.
- Sottotitoli `.vtt` fatti sul video finale; dispensa A4 con testo invisibile; PDF delle mappe a parte.

## 2. Controlli arrivati in fondo
- `controllo_rapido.py`: vedi sezione 7 (esito sui file finali).
- Volume −16,3 LUFS, picco ≤ −1,9 dBTP su entrambe le Parti. Nessuna pausa muta oltre 2,5 s.
- Timbro (energia sopra 4 kHz / sopra 100 Hz, misurato su ogni pezzo del docente, rispetto all'originale): da −17,8 a −19,5 dB; scarto dall'originale al massimo 0,5 dB. Dentro l'intervallo −9/−20.
- Voci Kore: trascritte con il nostro riconoscimento e confrontate con i testi: tutte uguali tranne A4_APPROF1 (vedi sezione 5). Bordi finali 0,0 (controllo della master).
- Scatto del jingle del quiz: scarto tra −0,03 e −0,02 s (accettato 0,05).
- Mappe: confronto parola per parola con quelle del docente fatto da un agente separato (sezione 6).
- Pezzi del docente: tutti tagliati a fine frase (tabella sezione 3).

## 3. Fine di ogni pezzo del docente

**Parte 1**

| Pezzo | Fine (min:s nel video) | Ultime parole del docente | Frase finita |
|---|---|---|---|
| P1 | 14:09.4 | …molto elevati e molto importanti a livello economico. | sì |
| P2a | 25:03.6 | …questa pigattatura molto elaborata e anche molto raffinata. | sì |
| P2b | 32:20.6 | …di spada, pugnale, partigiana e anche di roncona. | sì |
| P3a | 43:01.6 | …che potevano raggiungere era di ben 50 cm. | sì |
| P3b | 45:19.1 | …dall'oriente e riguardavano il muschio, l'incenso e l'ambra. | sì |

**Parte 2**

| Pezzo | Fine (min:s nel video) | Ultime parole del docente | Frase finita |
|---|---|---|---|
| P4a | 3:39.1 | …della della berretta appunto indossata dalla figura stessa. | sì |
| P4b | 9:30.5 | …è quello che è la realizzazione del fazzettino. | sì |
| P4c | 12:30.4 | …femminile e viene solitamente decorato con le piume. | sì |
| P5a | 18:14.3 | …simbolo di fertilità ma anche della provvidenza divina. | sì |
| P5b | 27:39.1 | …appunto del 400 e quindi dell'inizio del Rinascimento. | sì |
(Le ultime parole sono quelle della nostra trascrizione automatica, che può avere errori di ascolto: es. «pigattatura» per pieghettatura, «fazzettino» per farsettino.)

## 4. Anomalie nel materiale del docente (restano come le dice lei; la master le porta a Sara)
- «Politico di Montefiore» nelle slide: scritto **Polittico** nelle nostre schede e voci.
- Le nozze di Cosimo I ed Eleonora di Toledo sono accostate alla corte di Lorenzo de' Medici (anacronismo): la card è stata tolta perché lei non la dice; nel video non compare.
- «pignolato» e «rensa»: da verificare con il docente (nel video restano come sulle slide).
- Apostrofo di «’400» rovesciato (‘) nel PDF dei compiti e nelle slide: corretto in ’ nelle nostre schede; il testo dei compiti è identico al suo.
- Numeri come li dice lei: il farsetto «12 parti» (4 + 4 + 2 + 2 e in più il brodone); i 50 cm delle pianelle.
- Nel sottotitolo la parola «zuppa» (gamurra o «zuppa») è come la riconosce l'ascolto: da controllare.
- 25 frasi delle slide che lei non pronuncia (similarità sotto 0,15 con la trascrizione) non sono state messe nelle card: es. «A Mantova la raffinata Isabella d'Este…», «L'uso di profumi e lozioni…», «Le calzature assumono un ruolo di rilievo…», le frasi introduttive delle classificazioni. Le slide originali non sono toccate.
- Le card della prima parte di ogni slide restano vuote finché lei non comincia la prima frase (fino a circa 15 s dopo il cambio di slide): da migliorare con le card attenuate fin dall'inizio.

## 5. Cosa è stato aggiustato da noi
- **Voce A4_APPROF1 (Lorenzo de' Medici):** la voce generata legge ad alta voce, nei primi 16 s, istruzioni di stile («dizione italiana cristallina, timbro luminoso…»). Segnalato alla master. Per non fermare la consegna ho tolto solo quel tratto iniziale, in un silenzio tra due frasi, con la dissolvenza: il resto della voce è intatto e uguale al testo. L'approfondimento dura quindi circa 30 s. **Se la master rigenera la voce, basta sostituire quel pezzo.**
- Titoli-domanda delle 5 mappe scritti da noi con parole del docente (non hanno la domanda): 1 «Come cambiano la moda e i tessuti con il Rinascimento?»; 2 «Com'è fatto l'abbigliamento maschile?»; 3 «Com'è fatto l'abbigliamento femminile?»; 4 «Quali copricapi, acconciature e accessori si usavano?»; 5 «Come rivive il costume del Quattrocento nell'arte e oggi?».
- Refusi corretti nelle nostre schede: Polittico, ’400, apostrofi e accenti.
- Immagini: del docente (pptx) ingrandite con lanczos e nitidezza; l'unica immagine di opera usata fuori dal suo materiale è la tavola di Santa Caterina dal suo PowerPoint (nessun file preso dal web). Illustrazioni ad acquerello della master (10).
- Quiz: 25 domande scritte da noi solo dal materiale del docente (da approvare dalla master).

## 6. Mappe (controllo agente separato)
Confronto parola per parola di tutte e 5: nessuna parola mancante o cambiata, stessa struttura. Differenze solo tipografiche (apostrofo). Due difetti di layout trovati (connettore interrotto nella mappa 2, titolo quasi a contatto con la legenda nella mappa 5): **corretti** e ricostruiti prima della consegna.
Nota §8: le mappe sono disegnate in HTML/SVG vettoriale e non sono state sovrapposte a 4× con misure in pixel; il confronto è visivo e per parole.

## 7. Cosa NON è stato verificato
- Sincronia labbra-voce: non misurata con strumento. Video e audio di ogni pezzo sono tagliati insieme con gli stessi tempi e hanno la stessa durata (differenza < 1 ms).
- Il controllo completo di §11 da parte di un agente separato è stato fatto solo sulle mappe; il resto è controllo rapido, foglio dei fotogrammi guardato da me e misure.
- Bordo giallo all'inizio della frase: controllo a campione sul foglio, non i 10 punti con la trascrizione.
- Voci con nomi stranieri (Crivelli, Carpaccio, Lorenzo de' Medici…): ascolto non fatto; controllata la trascrizione.
- Cuts del docente oltre le pause: nessuno proposto.
- Pause del docente oltre 1,2 s accorciate a 0,6 s: 21 pause, circa 17 s risparmiati.
- Schermate ferme: nessuna card resta accesa oltre 60 s (massimo 59 s); le schede mute hanno un tappeto sonoro sotto.

## 8. Esito del controllo rapido (file finali)
- Parte 1: ESITO OK, 50,1 min, −16,3 LUFS, picco −2,0 dBTP, nessuna pausa muta oltre 2,5 s.
- Parte 2: ESITO OK, 39,4 min, −16,3 LUFS, picco −1,1 dBTP, nessuna pausa muta oltre 2,5 s.
- Scatto jingle quiz: scarti da −0,033 a −0,023 s (Q1-Q5).
- Fogli dei fotogrammi e json accanto ai video.

## 9. Come ricomporre il video
`cat Ideazione_Lez12_ParteN_1080p.mp4.part* > Ideazione_Lez12_ParteN_1080p.mp4` e controllo con `SHA256.txt`.
Verifica e quiz: `quiz_argomenti.json`, `verifica_finale.json`; compiti: `compiti.json`.
