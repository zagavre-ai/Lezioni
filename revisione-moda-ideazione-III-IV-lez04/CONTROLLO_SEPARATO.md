# Controllo separato (§11) · Il costume egeo

Fatto da un agente separato, che non ha montato la lezione. Ha lavorato su foglio dei fotogrammi, json del controllo rapido e file di consegna, senza ricodificare il video. Non ha ascoltato il video e non ha guardato altri fotogrammi oltre al foglio.

## Esito sintetico
- **Foglio dei fotogrammi: OK.** Fondo bianco, piè di pagina solo materia e pagina, tondo con fascia gialla, schede di ripasso in blu scuro a tutto schermo, card intere (max 3), bordo giallo, legenda BES sulle mappe, intro Compiti.
- **Controllo rapido: ESITO OK**, nessun errore.
- **File video: OK.** sha256 dei pezzi e del file ricomposto coincidono; 1920×1080, 30 fps, 2663,067 s, 79 892 fotogrammi = durata × 30, 163 MB.
- **Timeline e scheda: OK** (4 argomenti, ordine come da §3). **Json di quiz, verifica e compiti: OK nel formato.**
- **Dispensa e Mappe: OK** (A4 orizzontale, testo invisibile, copertina senza numero di lezione né nome del docente, piè di pagina senza nome del docente).

## Difetti trovati e cosa ne è stato fatto
| # | Difetto segnalato | Gravità | Esito |
|---|---|---|---|
| 1 | Ripasso finale: mappa rimpicciolita (scritte sotto 34 px) | non bloccante/da verificare | **Corretto**: la mappa ora occupa tutto lo schermo (come nelle schede mappa), video rimontato e ricontrollato |
| 2 | `.vtt` solo sul docente, fino a 2310 s su 2663 s; 2 sovrapposizioni | non bloccante | **Corretto**: aggiunte le voci Kore, ultimo cue a 44:21, zero sovrapposizioni |
| 3 | Copertine di dispensa e mappe con anche sottotitolo e elenco argomenti | non bloccante | **Lasciato**: sono identiche alla copertina del video, come chiede §9 («grafica identica alla copertina delle slide»); la master decide se ridurle |
| 4 | Mancano nel rapporto la tabella dei 10 punti card/bordo giallo e questo file | non bloccante | **Aggiunti** (sotto) |
| 5 | Tondo ingrandito 4,2× (regola «max circa 2×»); nella lezione 1 approvata il tondo è circa la metà | da decidere (master) | **Non corretto**: richiederebbe di rifare tutti i pezzi della prof. Dichiarato nel rapporto; se la master lo vuole più piccolo, rifaccio i pezzi |
| 6 | Pronuncia dei nomi stranieri e latini non ascoltata | da decidere (master) | Non verificabile da me; dichiarato |

Non verificabili dall'agente: sincronia labbra e voce, schermo fermo oltre 90 s, parole del docente non tagliate/cambiate, frasi intere sul video, pause fra 2,5 e 5 s (solo json). Per lo schermo fermo la misura è mia: slide più lunga del docente 75,0 s; approfondimenti, mappe e ripassi hanno animazioni continue.

## Dieci punti card / bordo giallo (confronto con la trascrizione)
| Pezzo/slide | Card (prime parole) | Accensione (originale) | Inizio frase trascritta | Scarto | Frase della prof (trascrizione) |
|---|---|---|---|---|---|
| D1 slide 1 card 1 | «La lezione analizza l'evoluzione storica, sociale…» | 0:01.3 | 0:01.3 | +0.0 s | «Passiamo quindi all'evoluzione storica e sociale e di…» |
| D1 slide 4 card 2 | «L'economia non utilizza la moneta ma…» | 2:40.7 | 2:40.7 | +0.0 s | «Non utilizza la moneta ma utilizza il baratto…» |
| D2a slide 3 card 1 | «Nelle cerimonie religiose, si indossano lunghe…» | 6:55.8 | 6:55.8 | +0.0 s | «Durante le cerimonie religiose invece vengono utilizzate delle…» |
| D2a slide 7 card 2 | «Le donne portano capelli molto lunghi…» | 11:07.5 | 11:07.5 | -0.0 s | «Infatti i cappelli utilizzati dalle donne cretesi sono…» |
| D2b slide 4 card 1 | «La testa è sormontata da un'alta…» | 16:41.6 | 16:41.6 | -0.0 s | «sul vestito.…» |
| D2c slide 3 card 1 | «Gli accessori comprendono un'alta cintura concava…» | 20:23.8 | 20:23.8 | -0.0 s | «Tra gli accessori utilizzati, diciamo, in questo abito…» |
| D3 slide 2 card 2 | «Al vertice si trova il principe,…» | 22:40.3 | 22:29.6 | +10.7 s | «Per quanto riguarda la struttura sociale micenea, invece…» |
| D3 slide 6 card 1 | «Il costume femminile continua ad adottare…» | 24:47.2 | 24:47.2 | +0.0 s | «Per quanto riguarda invece il costume femminile,…» |
| D4a slide 2 card 1 | «Elmi di cuoio ricoperti da zanne…» | 26:06.2 | 26:06.2 | -0.0 s | «con al di sopra questi dischetti metallici.…» |
| D4a slide 5 card 1 | «Corazza a cotta di maglia a…» | 27:05.1 | 27:05.1 | -0.0 s | «In questo caso, appunto, possiamo riscontrare l'utilizzo, come…» |

Lettura: in 8 casi su 10 la card si accende nell'istante in cui inizia la frase trascritta e il contenuto corrisponde a ciò che dice la prof. Due casi da guardare: «D2b slide 4 card 1», dove il segmento trascritto è un frammento («sul vestito.») e non l'inizio della frase; «D3 slide 2 card 2», dove la card si accende 10,7 s dopo l'inizio di un segmento molto lungo (la frase della card sta in mezzo): scarto oltre ±1 s possibile. L'allineamento delle card è fatto sulla trascrizione automatica e il controllo qui è quindi in parte circolare: non è stato verificato ascoltando.
