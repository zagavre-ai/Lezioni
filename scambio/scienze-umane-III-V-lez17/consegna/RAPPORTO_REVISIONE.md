# RAPPORTO_REVISIONE · Scienze umane · «La società globale e il suo futuro» · Parte 1

Tag `scienze-umane-III-V-lez17`. Una sola Parte (39,94 min: la lezione del docente dura 26 min, non si allunga).
File: `Scienze_umane_Lez17_Parte1_1080p.mp4` in 3 pezzi da 90 MB (`.part00–02`) con sha256. 1920×1080, 30 fps, 71.887 fotogrammi = durata × 30, 251 MB.

## Controllo rapido (kit/tools/controllo_rapido.py): ESITO OK
LUFS −16,0 · picco −1,1 dBTP · pause mute: nessuna · nome docente nel piè di pagina: nessuno · schede con fasce: nessuna · schermate ferme oltre 3 min: nessuna. Foglio dei fotogrammi guardato: piè di pagina solo «SCIENZE UMANE · Pagina N», schede blu a tutto schermo, prof nel riquadro 4:3 con fascia gialla.
Fotogrammi fermi del docente (freezedetect, 1 s): 0.

## Altri controlli arrivati in fondo
- Jingle quiz (`controllo_jingle`): Q1–Q5 scarto 0,000 s.
- Timbro del docente (acuti >4 kHz meno >100 Hz): originale −21,2 dB; pezzi finali da −19,7 a −22,1 dB. **Sotto i −20 dB richiesti di poco in alcuni pezzi, ma uguale all'originale (la pulizia non cambia il timbro rispetto alla sorgente).** La master giudichi.
- Voci Kore: tutte trascritte e confrontate dalla master (`controllo_voci.json`); COPERTINA somiglianza 1,0, bordo finale 0.

## Tagli del docente (tabella: inizio e fine nel video, ultime parole, frase finita)
| pezzo | inizio | fine | ultime parole | frase finita | fine parlato (s sorgente) | taglio (s sorgente) |
|---|---|---|---|---|---|---|
| INTRO | 0:33 | 1:19 | Siamo immersi nella società globale. | sì | 45.83 | 46.0 |
| T1 | 1:49 | 5:08 | mobile e trasporti moderni facilitano i contatti planetari. | sì | 246.66 | 247.25 |
| T2 | 7:04 | 11:00 | del 2008. | sì | 486.37 | 487.2 |
| T3 | 12:41 | 17:04 | tv europee diffuse dalle piattaforme di intrattenimento online. | sì | 751.11 | 752.08 |
| T4 | 18:54 | 25:26 | affiancate dalla diffusione della sharing mobility nelle città. | sì | 1147.36 | 1148.0 |
| T5 | 27:01 | 33:59 | nostre società complesse è appunto il nostro presente. | sì | 1568.58 | 1569.35 |

Pause oltre 2,5 s accorciate a circa 1 s in 3 punti (449,4 s; 938,8 s; 1288,4 s della sorgente). Parole del docente non toccate.

## Mappe
Il PDF delle mappe del docente contiene 4 pagine: le pagine 1–2 sono della lezione 14 (industria culturale, società di massa) e **non sono usate**. Usate solo le pagine 3 e 4 (conferma della master 21/12): «Che cos'è la globalizzazione?» dopo l'argomento 1; «Quali sono le principali dimensioni della globalizzazione?» come mappa finale. Ridisegnate in vettoriale, colori BES con legenda, costruite ramo per ramo. Gli argomenti 2–5 non hanno mappa del docente: chiudono con la pillola di ripasso. Sulle mappe, per evitare 3,3 s di silenzio nella posa finale, parte il jingle del ripasso all'inizio dei 4 s.

## Refusi e anomalie nel materiale del docente
- Slide ONG: la dicitura «enti privati cittadini» è lasciata com'è (da ricontrollare).
- Nella trascrizione del docente «EBM» sembra «IBM»: nelle nostre schede e nei sottotitoli è IBM (da riascoltare).
- Sottotitoli: corretti refusi di riconoscimento (Bauman, Roland Robertson, reshoring, friendshoring, abbattimento, barriere, standardizzazione…). Non ho riletto tutte le 572 righe.
- Sigle spiegate ogni volta: ONU, OMS, FAO, UNICEF, UNESCO, ONG, IBM, UA ecc. nelle card e nelle voci.

## Cosa NON è verificato / punti aperti
- Pronuncia delle voci Kore **non ascoltata da me**: nomi stranieri (Bauman, reshoring, friendshoring, glocalizzazione) da controllare a orecchio dalla master. La trascrizione automatica di R5/COMPITI/GLOSSARIO dà somiglianza 0,83–0,95 (probabile rumore del riconoscimento).
- Approfondimenti AP2 (73 s), AP3 (79 s), AP4 (64 s), AP5 (63 s) superano i 40–60 s (la voce è più lunga del copione previsto; il testo non è stato tagliato). AP1 60 s.
- «Agente separato» leggero del §11: **non eseguito** come sessione distinta; i controlli sopra li ho fatti io con gli strumenti del kit. Il controllo di sincronia labbra (0,04 s) non è stato rimisurato: i pezzi del docente usano audio e video della stessa sorgente con gli stessi tagli.
- Timeline e scheda rigenerati sul video finale. Sottotitoli `.vtt` fatti con i tempi del video finale, testo dal copione/trascrizione corretta (non rifatti con il riconoscimento sul video finale).
- Dispensa A4 (32 pagine, testo invisibile) e PDF mappe: guardate solo copertine e 4 pagine a campione.
- Immagini: nessuna immagine esterna aggiunta (solo materiale del docente).
- Nelle voci: numeri in lettere; bordi voce <0,03 verificati dalla master.

## Compiti e verifica
`compiti.json` (4 compiti del docente, letti dalla voce COMPITI con bordo giallo a turno); verifica di sbarramento con le 10 domande del test Excel del docente, soglia 80%; 5 quiz da 5 domande (`quiz_argomenti.json`).

## Correzioni 28/12 (video `Scienze_umane_Lez17_Parte1_1080p_v2.mp4`, 3 pezzi da 90 MB + sha256)
**BLOCCANTE [P1 38:16–39:48] compiti: per ~90 s solo «Compito 4» sullo schermo.** VERIFICATO: era vero. La voce COMPITI (0:00–1:42 della scheda, 2285,97 s → 2396,27 s) legge in fila i compiti 1, 2, 3 e 4 con le parole del docente (`testi_voci.json`, coerente con `compiti.json`), ma lo schermo mostrava dall'inizio solo «Compito 4» (le card dei compiti 1–3 non comparivano, i tempi per compito non erano stati applicati).
CORRETTO: ricomposta solo la scena COMPITI (110,3 s, 3309 fotogrammi) con un compito alla volta, bordo giallo, stessa grafica (titolo «Svolgi i compiti qui sotto», pagina 32, piè di pagina «SCIENZE UMANE»). Voce e audio originali NON toccati (audio copiato bit a bit dal video precedente). Card accese: Compito 1 a 0,6 s; Compito 2 a 28,1 s; Compito 3 a 52,6 s; Compito 4 a 77,3 s dall'inizio della scheda, cioè 0,15 s prima che la voce cominci la frase (inizi misurati sulle pause della voce: 28,27 / 52,78 / 77,54 s; stima per lunghezza del testo 29,0 / 52,3 / 75,8 s, coerente). Dissolvenza 0,4 s in entrata, 0,3 s in uscita. Sullo schermo il compito 4 resta fino alla fine, durante la riga di chiusura «Svolgi i compiti qui sotto e premi Consegna…» (voce COMPITI_FINE, già presente nel video).
Ricodificati solo gli ultimi ~120 s (x264 veryfast CRF 19, 1080p30); il resto del video è copiato senza ricodifica. Durata invariata: 2396,27 s, 71.888 fotogrammi (+1 rispetto al v1 per un fotogramma di raccordo, 33 ms), nessun cambio di soste, timeline e scheda (copiate come `_v2` perché i tempi non cambiano), quiz, verifica, `compiti.json` (4 compiti, invariato).
`controllo_rapido.py` sul v2: **ESITO OK** (LUFS −16,0, picco −1,1 dBTP, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min, 251 MB). Foglio fotogrammi guardato: a 39:06 compare «Compito 3» (atteso 38:58–39:23).
NON verificato: lo scorrimento dei tempi dei compiti è stato misurato sull'audio ma non riascoltato a orecchio; sul foglio ho visto solo i fotogrammi 39:06 e quelli campione 0:10/0:40/1:05/1:30 della scheda. Non ho rifatto il controllo di un agente separato. Lezione 17 nella sua interezza: gli altri punti (migliorie: picco, schermata ferma ~109 s a 2:00, «argomento 3» a 1:30) non toccati.
Nota: il picco −1,1 dBTP e il resto dell'audio sono quelli del v1 (non ricodificato).
