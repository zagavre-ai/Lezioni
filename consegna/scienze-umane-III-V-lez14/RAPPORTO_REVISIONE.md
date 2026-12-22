# Rapporto di revisione · Scienze umane · «L'industria culturale e la comunicazione di massa» · Parte 1

Video: `Scienze-umane_Lez14_Parte1_1080p.mp4` (4 pezzi da 90 MB + sha256), 43 min 9 s, 1920×1080, 30 fps, 344 MB, x264 veryfast CRF 19, AAC 192k 48 kHz. Una sola Parte (sotto i 65 minuti; la lezione con il solo materiale del prof è più corta di 50 minuti e non è stata allungata).

## Misure
- `controllo_rapido.py`: **ESITO OK** (nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 4/4). Foglio dei fotogrammi e json in questa cartella.
- `controllo_finale.py`: fotogrammi 77679 (attesi 77680) OK · peso OK · 1920×1080 OK · nessun fermo immagine del docente · volume del parlato −15,7 LUFS (intero video −15,8) · picco ≈ −2 dBTP · scatto dei 4 quiz tra −0,015 e −0,004 s (OK).
- Sincronia labbra/voce: audio del docente in ritardo di 5,6–6,6 ms rispetto all'originale (misurato su D1, D2b, D4), limite 40 ms.
- Timbro: rapporto sopra 4 kHz / sopra 100 Hz −19,6 dB (originale −19,1 dB): dentro −9/−20, ma vicino al limite basso, come l'originale.
- Controllo di un agente separato (che non ha montato): nessun difetto bloccante; non ha potuto verificare dal solo foglio mappe, sigle, tagli, voci.

## Tagli del docente (fine di ogni pezzo)
| pezzo | minuto sorgente | ultime parole | frase finita |
|---|---|---|---|
| D0 | 0:16,5 | «…particolarmente interessanti.» | sì |
| D1 | 3:34 | «…accessibile a livello sociale.» | sì |
| D2a | 6:38 | «…unitario diciamo» | sì (chiude il periodo) |
| D2b | 8:55 | «…banalizzare il gusto artistico.» | sì |
| D2c | 11:16 | «…elaborazione individuale.» | sì |
| D3a | 16:07 | «…consumi e soprattutto stimoli all'acquisto.» | sì |
| D3b | 19:09 | «…rassicurazione durante gli anni della crisi economica.» | sì |
| D3c | 21:11 | «…elaborazione individuale.» (fine di «esperienza individuale») | sì |
| D4 | 28:29 | «…se si riesce non esserne travolti.» | sì |
Pause oltre 2,5 s accorciate a circa 1 s; tagli sempre nelle pause. Le parole del prof non sono toccate.

## Struttura
Sigla Scienze umane · copertina con voce · intro del prof sopra la copertina (16 s, riquadro solo dopo l'inizio della voce) · slide degli argomenti · 4 argomenti (titolo con jingle, prof con slide sincronizzate, approfondimenti animati con voce Kore, mappa, pillola con jingle, quiz da 5 domande) · glossario · ripasso finale · mappa finale · verifica (test Excel del prof, 10 domande, soglia 80%, in `verifica.json`) · sigla finale con avviso dei diritti · intro Compiti con jingle · compiti letti da Kore (`compiti.json`).

## Mappe
Usate solo le pagine 1 e 2 del PDF del prof (industria culturale; società di massa), ridisegnate in vettoriale, colori BES con legenda in alto a destra, costruite ramo per ramo con la voce. **Le pagine 3 e 4 del PDF (globalizzazione) sono di un'altra lezione e non sono usate** (indicazione della master). Argomenti 2 e 4: il prof non ha fatto una mappa, chiusi con la pillola di ripasso. Titoli = domande del prof.

## Refusi e anomalie (da portare alla master / a Sara)
- Slide del prof: «anni Novanta del **Novecento**» per i fratelli Lumière (sono gli anni Novanta dell'**Ottocento**; il prof lo dice giusto a voce). Lasciato come lo scrive il prof.
- Slide del prof: «l'sovraccarico informativo» corretto in «il sovraccarico informativo».
- Aggiunta nelle nostre slide: «serie TV (televisione)» (sigla rispiegata).
- Nomi corretti nei sottotitoli e nelle schede (la trascrizione automatica sbaglia): Horkheimer, Blumer (il prof dice «Bloomer»), Outcault, Welles, Morin, Lasswell, Lumière, Méliès, feuilleton, bullet theory.
- Il prof dice «Wells» per Welles e «Mélier» per Méliès: lasciato a voce com'è (parole del docente), corretto sullo schermo.
- Sigle spiegate sia a voce sia sullo schermo: BBC (British Broadcasting Corporation), RAI (Radiotelevisione italiana).

## Cosa NON è verificato / limiti
- **Sottotitoli**: fatti dalla trascrizione automatica con correzione dei nomi propri; restano parole sbagliate del riconoscimento (es. «Pete già.» a 0:38). L'attacco sulla voce è entro 0,3 s per il 78% dei blocchi verificabili dallo strumento (sotto la soglia dell'80%). Da rivedere a mano se serve.
- **Approfondimenti**: A1 62 s, A3 (1) 64 s, A4 77 s: sopra i 60 s. Gli altri 40–55 s. Non rigenerati per non consumare voci.
- **Immagini d'archivio (Wikimedia)**: non inserite; gli approfondimenti sono grafici animati di testo. Nessuna foto di persone reali usata.
- Sincronia card/voce: i bordi gialli seguono i tempi delle parole della trascrizione (±1 s); controllati sul foglio, non uno per uno con 10 punti.
- Dispensa: stesse slide bianche del video con riquadro del prof (un fotogramma) e strato di testo invisibile; non include schede blu né quiz. Copertina solo materia e titolo.
- Quiz (4×5) scritti da me dal materiale del prof: **da approvare dalla master**.
- Nome della materia nei file: «Scienze umane». I nomi dei file contengono «Lez14» come richiesto dal formato di consegna.
