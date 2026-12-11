# RAPPORTO DI REVISIONE · Storia dell'arte V · Lezione 17
Titolo: **Le ricerche minimaliste e concettuali** (titolo delle slide del docente). Una sola Parte, 51,65 minuti.
Ripresa del lavoro del 22–23/11, rifatto con il modello approvato. Dalle versioni vecchie ho riusato solo trascrizione, tagli, quiz, testi e voci già generate.

## Misure (controllo rapido: ESITO OK, arrivato in fondo)
- Formato 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz. Peso 234 MB.
- Volume −16,5 LUFS, picco −1,7 dBTP.
- Pause mute oltre 2,5 s: nessuna. Schermate ferme oltre 3 minuti: nessuna. Nome del docente nel piè di pagina: nessuno. Schede con fasce: nessuna. Titolo in copertina: 3/3 parole.
- Scatto jingle `quiz.wav` (Q1–Q6): scarto +0,010 s, OK.
- Timbro (acuti > 4 kHz rispetto a > 100 Hz) per pezzo del docente: −20,0 / −17,6 / −19,2 / −18,7 / −19,4 / −19,6 dB. Originale intero: −18,7 dB. Tutti dentro −9…−20 dB (il primo è al limite, −20,0).
- Foglio dei fotogrammi guardato a occhio. Controllo §11 fatto da un agente separato sul foglio, sul json e sui file.

## Struttura
Sigla · copertina · argomenti · 6 argomenti (titolo, docente 4:3 con fascia gialla, approfondimento, pillola, quiz da 5 domande) · mappe del docente per gli argomenti 4–6 · glossario · ripasso finale · mappa finale · verifica di sbarramento (10 domande, soglia 80%) · sigla finale con diritti · intro «Compiti» · compiti letti dalla voce Kore.

## Cosa manca (da dire chiaro)
- **Argomento 1: manca l'approfondimento animato.** La voce `A1_APPROF` l'ho chiesta alla master (testo sul ramo `voci-storia-arte-V-lez17`, commit «aggiunta A1_APPROF») ma non è arrivata. Il resto dell'argomento 1 è completo. Quando arriva la voce, si ricostruisce solo la scena AP1 e si riconsegna.
- Mappe: il docente ha fatto mappe solo per gli argomenti 4–6 e per il quadro finale; per gli argomenti 1–3 quell'argomento si chiude con pillola e quiz (regola §6). Le tre mappe sono quelle del docente, ridisegnate in vettoriale con colori BES e legenda, costruite ramo per ramo.

## Tagli del docente (inizio e fine di ogni pezzo)
Tutti i pezzi finiscono su frase intera, controllata sulla trascrizione. Pause oltre 2,5 s portate a circa 1,1 s.
| Pezzo | Fine (minuto nell'originale) | Ultime parole | Frase finita |
|---|---|---|---|
| D1 | 4:10.2 | «…cioè l'arte è parte di questo cambiamento.» | sì |
| D2 | 9:19.9 | «…le sensazioni anche interne, se vogliamo.» | sì |
| D3 | 11:57.9 | «…Ecco perché è salato il lago, no?» | sì |
| D4 | 17:39.6 | «…della realtà quotidiana.» | sì |
| D5 | 20:11.1 | «…riflettere su tutte queste riflessioni.» (ripetizione del docente) | sì |
| D6 | 27:38.8 | «…violenza e morte, che regolano i rapporti amorosi.» | sì |

Frasi di passaggio lasciate fuori ai tagli: 719,4–725,0 s («Quindi capiamo… E poi l'arte povera») e 1061,4–1063,1 s («approdiamo all'arte concettuale»).

## Riquadro del docente
Dal secondo 1310,77 dell'originale la webcam del docente cambia posto nella registrazione (da x 818, y 336 a x 653, y 452). Da quel punto il ritaglio segue la webcam nel suo nuovo posto, così il riquadro 4:3 non è mai vuoto. La webcam originale è piccola (246×138 px): ingrandita e leggermente nitida, resta un poco morbida.

## Refusi corretti (da ricontrollare)
- Slide: «como» → «come»; «Una e tre sedie» → «One and Three Chairs» (titolo dell'opera).
- Excel della verifica: «Jounis» → «Jannis» (Kounellis).

## Anomalie nel materiale (lasciate come dice il docente, da portare a Sara)
- Il docente dice «Uomo e donna alla balconata» 1962; la didascalia riporta 1966.
- «Venere degli stracci» di Pistoletto: 1967 a voce, 1974 nella didascalia (la didascalia è copiata dal suo libro).
- Kounellis «dodici cavalli» compare solo nell'Excel, non nel video.
- Christo, Kounellis, Merz, Klein, Penone, Kosuth, Gina Pane non sono nominati nel video: compaiono solo nelle sue slide e negli approfondimenti.
- Trascrizione automatica con errori sui nomi stranieri; nei sottotitoli sono corretti con i termini del materiale.

## Testi scritti da me, da approvare
- 30 domande di quiz (5 per argomento), solo dal materiale del docente: `quiz_argomenti.json`.
- Titoli-domanda delle mappe (il docente non li ha): «Come si distinguono Minimal Art, Land Art e Arte Povera?», «Che cosa afferma l'Arte Concettuale?», «Che cosa mette al centro la Body Art?». Scritti con parole del docente.
- Testi di approfondimenti, pillole, glossario, ripasso, compiti: quelli delle voci Kore già generate.

## Immagini e fonti
Wikimedia Commons non è raggiungibile da questa sessione e sul ramo `opere-storia-arte-V` non c'è una cartella per la lezione 17. Tutte le opere vengono dalle slide del docente, ritagliate dal suo PDF, ingrandite ×3 (Lanczos) con nitidezza. Risoluzione originale 396–976 px di larghezza: a schermo intero restano un po' morbide. Il nastro segnalibro sull'immagine di Judd è stato ripulito. **Se la master vuole immagini migliori, servono file da Wikimedia.**

## Voci
Voci Kore dalla master (20), tutte confrontate con il testo (trascrizione automatica, rapporto 0,82–1,0; le differenze sono solo errori di riconoscimento sui nomi stranieri). Bordi sotto 0,03, dissolvenza 30 ms. ESITI.txt della master segnava «DA CONTROLLARE» P2, A4, P4, GLOSSARIO, COMPITI e durata M2: il testo risulta uguale, non le ho rigenerate.
Sotto le schede scure e le mappe ferme c'è un leggero sottofondo sonoro per evitare pause mute.

## Sottotitoli
`.vtt` fatto sulla trascrizione del video finale, con i termini corretti. Non riletto per intero.

## Consegna
Video a pezzi da 90 MB con sha256 · `.vtt` · `timeline_Parte1.json` · `scheda_pubblicazione_Parte1.json` · `quiz_argomenti.json` · `verifica_sbarramento.json` · `compiti.json` · dispensa PDF (invisibile testo) · PDF mappe · foglio fotogrammi e json controllo rapido.

## NON verificato
- Sincronismo labbra-voce: non misurato (l'audio e il video del docente restano agganciati, nessun ritardo introdotto, ma lo scarto in secondi non è stato calcolato).
- Pronuncia dei nomi stranieri nelle voci Kore: non ascoltata, solo confrontata in trascrizione.
- Ascolto dell'intero video: no.
- Sottotitoli non riletti tutti; dispensa non riletta pagina per pagina.

## Controllo separato (§11)
Un agente separato ha controllato foglio, json e file: nessun difetto bloccante. Il foglio non copriva pillole, glossario, ripasso e sigla finale: ho aggiunto `foglio_aggiuntivo_pillola_glossario_ripasso_sigla.png` (guardato: schede blu scuro a tutto schermo, piè di pagina solo materia, avviso diritti presente nella sigla finale, poi «Compiti»). Le mappe MP1–3 e il corpo dei testi a 40 px non sono stati misurati.
