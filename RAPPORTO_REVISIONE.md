# RAPPORTO DI REVISIONE · Ideazione, progettazione e industrializzazione dei prodotti di moda · «Il ’500 italiano» · Parte 1 (unica)

Tag: moda-ideazione-III-IV-lez14 · Video 55:30 (3330,0 s), 99901 fotogrammi = durata × 30, 1920×1080 a 30 fps, 215 MB (tre pezzi da 90 MB + sha256, ricomposti e confrontati con l'originale: identici).
Titolo: nel prompt «Il Cinquecento italiano»; nei compiti e nelle slide della prof «Il ’500 italiano». Ho usato **«Il ’500 italiano»**.

## Cosa è stato misurato (OK = controllo arrivato in fondo)
| Controllo | Esito |
|---|---|
| `controllo_rapido.py` sul video finale | **ESITO OK**: −16,3 LUFS, picco −2,2 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, titolo 2/2 parole, nessuna schermata ferma oltre 3 min |
| `controllo_finale.py` | fotogrammi, peso, formato, volume prof (−16,0 LUFS) OK. **DA GUARDARE 3 punti** (vedi `controllo_finale_Parte1.txt`): quiz (lo strumento cerca un file che qui non c'è: rifatto a parte, scarto +0,002 s su Q1–Q6, OK), un fermo di 1,3 s a 1386 s nel tondo della prof (webcam quasi immobile, non fotogramma duplicato), attacco dei sottotitoli 50% di 14 (soglia fissa del controllo; 2 attacchi controllati a mano, giusti) |
| Sincronia audio/video del montaggio | Misurata con lo scatto di Q1–Q6: +0,002 s da inizio a fine (ho trovato e corretto una deriva di quasi 1 s dovuta alle dissolvenze). Labbra/voce della prof: audio e video vengono dallo stesso file con gli stessi tagli, **non misurato a parte** |
| Timbro (>4 kHz / >100 Hz), tutti i pezzi della prof | originale −9,0 dB → finale −10,4 dB: nei limiti (−9…−20) |
| Schermata più lunga senza novità (prof, eventi: card, immagini, slide) | 50 s (D5c): sotto i 90 s di Caputi; nessuna card sola oltre 60 s |
| Foglio dei fotogrammi | guardato (24): fondo bianco, piè di pagina solo materia e «Pagina N», tondo con fascia gialla, mappa con legenda BES, schede blu, ripasso, compiti |
| Voci Kore | tutte e 23 trascritte con Parakeet e confrontate parola per parola (`confronto_voci.json`, somiglianza 0,84–1,00): le differenze sono errori del riconoscimento su nomi rari (sivigliana, braghesse, giuppone); **numeri e anni identici**. Bordi (<0,03) e confronto della master: suoi (`controllo_voci.json`). **Non le ho ascoltate**; pronuncia dei nomi stranieri da controllare |
| Agente separato (§11, leggero) | eseguito su foglio, json, vtt, PDF. Bloccanti trovati: (1) PDF dispensa e mappe con una sola pagina → **corretto** (ora 83 e 6 pagine, strato di testo presente, copertina solo materia e titolo, «MAPPE» sulle mappe); (2) verifica con 5 risposte sbagliate: sono quelle del suo xlsx e come nell'altra consegna, lasciate. Non bloccante corretto: «detti anche i baragoni» |

## Fini dei pezzi della prof (nessuno tagliato a metà frase)
Tabella completa in `tabella_fini_docente.json` (minuto, ultime 8 parole, frase finita). Tutti i 10 pezzi (D0–D6) finiscono su frase intera: sì. Le fini cadono nel punto più silenzioso della pausa; dissolvenze 0,4 s sempre su silenzio o scheda Kore.
Trascrizione grezza (ASR): nei campi restano errori di riconoscimento; nel .vtt sono corretti con i termini del suo materiale.

## Modifiche all'audio della prof
Filtro bassi 70 Hz, riduzione leggera del rumore, nessun cambiamento di timbro oltre ai valori sopra. Pause oltre 1,2 s tra due frasi accorciate a 0,6 s (risparmio solo ~15 s: pause lunghe quasi assenti). Limitatore finale a −6 dB per tenere il picco sotto −1 dBTP (l'audio originale della prof sfiorava lo 0).

## Proposte di taglio (decide Sara; nulla è stato tagliato)
Interiezioni e incespicamenti («Um», «Mm», «Okay, uh»), nei tempi dell'originale: segmenti 27, 50, 143, 202, 215, 226, 228 della trascrizione (circa 3–4 s in totale). La lezione dura 55:30 con il solo materiale suo.

## Refusi e anomalie nel materiale della prof (correzioni solo nelle nostre grafiche)
- Titolo: «Il Cinquecento italiano» (master) vs «Il ’500 italiano» (suoi compiti e slide).
- Nel PDF «sopravesti» (nostre slide: «sopravvesti») e «Martin Luther» (scritto così, tenuto).
- Pianelle: a voce «cinquanta o sessanta centimetri» nel PDF; in un punto a voce solo «60 cm»: riportato come dice lei.
- Dice «tra il 1560 e il 1550» (PDF: 1560–1585): la card non riporta le date.
- «La Bella Nanni»: così scritto da lei (il nome noto è «La Bella Nani»): lasciato, da verificare.
- «gusto infantile» nel PDF: non usato.
- Castiglione/Cortegiano 1528: nel PDF e nella mappa, non detto a voce: nessuna card, usato solo nella voce dell'approfondimento 1.
- Mappe: nessuna ha la domanda come titolo: **ho scritto io i 4 titoli con le sue parole** (da ricontrollare). Mappa finale: la prof non l'ha fatta; è costruita con i titoli delle 4 mappe (dichiarata). Argomento 4 senza mappa: chiude con la pillola.
- Compito 3 contiene «costrittive»: così nel suo testo, riportato come lo dice.
- Due ritratti identici (s15_3 e s25_3) restano entrambi dentro l'argomento 5.

## Voci, immagini, mappe
- Acquerelli della master: 10; ritagliati al soggetto intero con margine 3% (erano 1376×768 con ampio bianco; ora grandi e senza coprire il testo). Usati: copertina, T1, T2×2, T3×2, T5 maniche, T6. **Non usati** (nessuna voce li cita): IMG_T5_colletti, IMG_T5_zimarra.
- Immagini della prof: molto piccole nel suo pptx (circa 280×500; solo 3 sono grandi). Ingrandite fino a 4× con ingrandimento di qualità: restano meno nitide di un'immagine nativa. Nessuna immagine da Wikimedia Commons è stata usata (nessuna sostituzione sicura al 100% con la stessa opera).
- Mappe ridisegnate in vettoriale (SVG) con colori BES e legenda, costruite ramo per ramo; la mappa intera resta ferma **3,2 s**, non 4: serve per non avere pause mute oltre 2,5 s (un suono di transizione cade a metà). Segnalo il conflitto con la regola dei 4 s.
- Quiz (6×5), voci e pillole sono miei: **da approvare dalla master**. Quiz non letti a voce.
- Verifica di sbarramento: 8 domande dal suo xlsx (1 giusta + 5 sbagliate), soglia 0,8; scheda di 6,2 s. Compiti: 5, parole esatte dal suo PDF, voce unica COMPITI.
- Dispensa: una pagina per scheda (per le schede che si costruiscono è mostrato lo stato finale), 83 pagine con copertina; Mappe: 6 pagine. Strato di testo invisibile presente.
- Sottotitoli: dal parlato della prof (trascrizione) con termini corretti; **non coprono le voci Kore**; non riletti per intero.

## Residui e cosa NON è stato verificato
- Ascolto delle voci Kore e pronuncia dei nomi stranieri; sincronia labbra entro 0,04 s misurata a parte; bordi delle voci (fa fede la master).
- Il controllo 10 punti di sincronia delle card con la trascrizione non è stato fatto punto per punto (tempi delle card presi dalla trascrizione parola per parola).
- Sottotitoli non letti interamente (515 blocchi, due oltre 8 s); controllo automatico dell'attacco al 50%.
- Nessun controllo vettoriale separato di schemi: le sole figure sono le 5 mappe.
- Glossario e compiti sono su fondo bianco; ripasso/titoli/quiz su blu scuro.
- Fermo di 1,3 s nel tondo a 1386 s (webcam quasi ferma).

## Correzioni 28/12 (v2)
**Difetto BLOCCANTE: nel tondo della prof compare un dipinto fermo al posto del viso (Parte 1, 23:05–23:08 e 23:25–23:34).**
- **Verificato, è vero.** Misurato fotogramma per fotogramma sul video v1: dipinto nel tondo a 1386,03–1387,83 s e a 1405,70–1414,17 s (con fotogrammi di passaggio ai bordi). Controllato anche nella registrazione originale della prof (`Lezione 14 … .mp4`, release `moda-ideazione-III-IV-materiale`): il difetto è già lì, la sua webcam si è spenta per qualche secondo e al suo posto compare lo schermo condiviso (frammento di abito). **Non esiste nessun altro file con il suo viso in quei secondi.**
- **Fatto:** nel tondo, solo nelle finestre 1384,7–1388,9 s e 1404,2–1414,4 s, ho messo i fotogrammi puliti della stessa webcam presi da secondi vicini (1380,2–1384,4 s e 1393,5–1403,7 s, senza cursore né icona), con maschera circolare e dissolvenza di 0,2 s ai bordi. Ricodificato solo il tratto 1380,17–1417,77 s (da keyframe a keyframe), il resto è copiato senza ricodifica; l'audio è quello di v1, identico, non toccato. Nessuna parola della prof tagliata, durata e fotogrammi uguali a v1 (3330,03 s, 99901).
- **Limite, da dire chiaro:** in quei 2,4 s e 8,5 s (più i margini) il viso è un'altra ripresa della prof che parla: **le labbra non sono sincronizzate con la voce** e il viso non è «fermo» ma non corrisponde alle parole. Non c'è modo di ricostruire il viso vero. Alternativa per Sara/master: coprire il tondo con una grafica Kore (non fatto: richiederebbe una voce).
- Tolti di passaggio il cursore e l'icona «espandi» nella finestra 1384,7–1388,9 e 1404,2–1414,4 (migliorie, non richieste). Restano gli altri (1389–1393 s, dopo 1414,4 s): sono nella registrazione originale.
- Non toccato: tutto il resto (nessun altro bloccante in B2 per questa lezione). Non rifatti: migliorie (sigla con parentesi quadre, riga finale dei compiti sullo schermo, ecc.).
- `.vtt`, `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json`: tempi invariati (durata uguale), copie identiche. Nessuna `soste_*.json` necessaria (durata e tempi delle soste non cambiano).
- Video nuovo: `Ideazione_Lez14_Parte1_1080p_v2.mp4` in 3 pezzi da 90 MB + sha256 (i pezzi v1 sono stati tolti dal ramo).
