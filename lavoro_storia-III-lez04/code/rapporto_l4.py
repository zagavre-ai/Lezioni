tab=open('/home/claude/w/consegna/tabella_fine.txt').read().strip().splitlines()
t="\n".join("| %s | %s | %s | %s |"%tuple(l.strip('|').split('|')) for l in tab)
r=f"""# RAPPORTO DI REVISIONE · Storia III · «Mondi in trasformazione»

Tag `storia-III-lez04`. Una sola Parte: `Storia_III_Lez4_Parte1_1080p.mp4`, 64 min 14,7 s, 1920×1080, 30 fps, 115 641 fotogrammi (= durata × 30), 362,8 MB, x264 veryfast CRF 20 (a CRF 19 pesava 408,6 MB), AAC 192k 48 kHz.

## Esito dei controlli
| Controllo | Esito |
|---|---|
| `controllo_rapido.py` («Mondi in trasformazione») | **ESITO OK**: nessuna pausa muta, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min, titolo in copertina 2/2 parole |
| Volume totale | −16,0 LUFS; picco −1,2 dBTP (dopo un limitatore sull'audio: la prima codifica dava −0,8) |
| `controllo_jingle.py` | 6 quiz su 6, scatto a +0,5 s, scarto 0,000 s |
| `controllo_finale.py` | fotogrammi, peso, formato, quiz, fermi immagine del docente (nessuno), sottotitoli (807 blocchi, 0 sovrapposti): OK. **Una nota: volume del parlato del docente (mediana) −18,3 LUFS contro il −16 del totale**: la voce Kore è più forte della sua; non corretto |
| Timbro (acuti >4 kHz rispetto a >100 Hz) | −14,9 dB (tra −9 e −20: OK) |
| Voci Kore (73) | trascritte e confrontate: differenze solo di grafia e di numeri scritti in cifre dalla trascrizione. Un dubbio: in SC5_4 e R5 la trascrizione automatica sente «1850/1855» dove il testo dice «mille ottantacinque» (1085); **la master deve ascoltare queste due voci** |
| Sincronismo audio/video per clip | scarto massimo 0,06 s in 2 clip lunghe (a3_0, a3_2), tutte le altre sotto 0,03 s. Il confronto labbra/voce sull'originale **non è stato rifatto pezzo per pezzo** |

## Struttura
Sigla · copertina con benvenuto · introduzione del docente (1:48, sotto i 3 minuti) · 6 argomenti (titolo con jingle, docente con slide, approfondimento animato, pillola, quiz da 5 domande, soglia 80%) · glossario (8 voci) · ripasso finale · mappa finale · verifica di sbarramento (10 domande dal test Excel, soglia 8/10) · fine lezione · sigla finale con diritti · intro «Compiti» · compiti letti da Kore.

## Tabella dei tagli del docente (fine di ogni pezzo)
Le ultime parole sono quelle della trascrizione automatica, che nel parlato del docente è spesso confusa. La colonna «frase finita» è quella data dal programma dei tagli (ogni taglio cade a fine segmento, in una pausa): **non l'ho riascoltata una per una**.

| Pezzo | Fine (min) | Ultime parole | Frase finita |
|---|---|---|---|
{t}

## Scelte e anomalie da ricontrollare
- **Mappe:** il docente ne ha **una sola** (carta dell'Argomento 5). Mappa «Che cosa è la Reconquista?», ridisegnata in vettoriale con le sue parole e costruita ramo per ramo. Gli altri argomenti chiudono con la pillola. Titolo scritto da me con le parole del docente (la sua non ha la domanda). Refuso corretto: «Leon» → «León».
- **Carte geografiche del docente** (Mediterraneo, Penisola iberica) prese dalle sue slide e ingrandite 3×; sulla carta iberica ho coperto un riquadro con codice QR.
- **Card «Mozarabi/Muladi»** della slide: il docente non la pronuncia (resta spenta); è spiegata nell'approfondimento e nel glossario.
- **Verifica:** i distrattori «Gli Abbassidi» e «I Cordova» sono del docente, lasciati come sono. Nessun refuso corretto nelle domande.
- **Parlato:** conversazionale, con errori di trascrizione. Tolti solo inizi a vuoto e intercalari isolati («Yeah», «So», «Uh», «Okay», «Ecco.» e una falsa partenza). Le parole del docente non sono cambiate.
- **Webcam:** originale 247×139 pixel: ritagliata in 4:3 e ingrandita (Lanczos), quindi morbida.
- **Sigla finale:** quella del kit («Grazie per l'attenzione» con avviso dei diritti e jingle), seguita dall'intro «Compiti».
- **Quiz:** i 6 quiz sono quelli approvati dalla master (`quiz_argomenti.json`).

## Non verificato
- Ascolto integrale delle 73 voci (solo trascrizione e confronto automatico).
- Confronto labbra/voce 0,04 s pezzo per pezzo sull'originale.
- Lettura a mano di tutte le card contro la trascrizione (10 punti): ho guardato il foglio dei fotogrammi (24 fotogrammi), non ogni slide.
- Dispensa e PDF delle mappe: generati, non controllati pagina per pagina.

## File consegnati
Video a pezzi da 90 MB con sha256, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `compiti.json`, `quiz_argomenti.json`, `verifica_sbarramento.json`, dispensa PDF (con strato di testo invisibile), PDF delle mappe, foglio dei fotogrammi, json del controllo rapido, `controlli_Parte1.txt`.
"""
open('/home/claude/w/consegna/RAPPORTO_REVISIONE.md','w').write(r)
