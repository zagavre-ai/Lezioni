# RAPPORTO DI REVISIONE · moda-tecnologie-III-lez01
Tecnologie dei materiali e dei processi produttivi e organizzativi della moda · Preparazione · III anno (Prof.ssa Caputi). Modello grafico «Gonna».

## Esito in breve
Consegnate le 3 Parti (Parte 3 rifatta il 16/12 con la voce `COMPITI`; Parti 1 e 2 invariate). **Il controllo rapido dà DA CORREGGERE su tutte e tre per un solo motivo: le pause mute oltre 2,5 s dentro le schede quiz** (vedi «Difetti noti»). Per il resto nessun errore segnalato dal programma. Non è stato fatto nessun ritocco dopo l'ultimo controllo.

## Misure (sui file consegnati)
| Parte | Durata | Peso | LUFS | Picco | Formato |
|---|---|---|---|---|---|
| 1 | 56,6 min (3393,1 s) | 174 MB | −16,5 | −1,8 dBTP | 1920×1080, 30 fps |
| 2 | 52,6 min (3156,4 s) | 178 MB | −16,5 | −1,3 dBTP | 1920×1080, 30 fps |
| 3 | 52,9 min (3176,3 s) | 176 MB | −16,8 | −1,2 dBTP | 1920×1080, 30 fps |

- Codifica unica x264 CRF 19, AAC 192k 48 kHz. Pezzi da 90 MB (`.parte_NN`), sha256 dei pezzi in `SHA256SUMS.txt` e degli interi in `SHA256_interi.txt` (verificati: 6/6 OK, interi ricomposti coincidenti).
- Scatto musicale dei quiz (`controllo_jingle.py`): scarto 0,000 s su Q1–Q10 e sul test finale (QT). Le righe QD*/QT_n del programma non hanno jingle per costruzione del modello e vanno ignorate.
- Timbro della voce della prof: da −10,3 a −11,8 dB sui pezzi misurati delle Parti 1 e 3 (limiti −9/−20). Parte 2 non misurata.
- Sottotitoli: 390, 310 e 283 blocchi; nessuna sovrapposizione, nessun blocco oltre 6 s (controllo dell'agente separato).
- Fine dei pezzi della prof: tutti e 11 terminano a fine frase (tabella in `fine_pezzi.txt`, ricavata dalla trascrizione automatica).

## Difetti noti (NON corretti)
1. **Pause mute oltre 2,5 s**: 28 nella Parte 1, 28 nella Parte 2, 36 nella Parte 3. Sono il tempo per pensare nelle schede quiz (barra gialla di 5 s, misurato come 6 s) e, nella Parte 3, nella verifica finale (circa 9 s, barra di 6 s più voce). Non le ho accorciate: servirebbe rifare le schede quiz e ricodificare le Parti. Decisione alla master.
2. **Titolo della domanda che va su due righe e copre la prima risposta**: P1 9:06; P2 15:14 e 49:19; P3 19:29, 34:13, 49:45, 51:58 (compiti). Da correggere nella scheda `quizq`/`compiti` (spazio sopra le risposte).
3. P1 50:39: l'etichetta in alto della mappa è troncata («…STRUTTURA DELLA FIB»).
4. P2 12:01: la scheda di ripasso riempie tutto lo spazio, l'ultima riga è vicina al piè di pagina.
5. Dispense e PDF mappe: la copertina riporta anche «Tecnico Sistema Moda - III anno» e il piè riporta «Pagina N» (anche nelle mappe, e «Pagina 0» in copertina). Nessun nome del docente.

## Scelte e fedeltà alla prof
- Materiale: trascrizione, tagli e quiz del lavoro del 22/11, rimontati nel modello Gonna di oggi (prof nel tondo ripulito con fascia gialla, colonna destra, card intere, schede blu scuro, mappe costruite ramo per ramo).
- Pause della prof oltre 1,2 s accorciate a 0,6 s. **Tagli oltre le pause: nessuno** (solo proposti: vedi sotto).
- Quiz dal materiale della prof (approvati dalla master): 10 argomenti × 5 domande; verifica finale = 20 domande del suo Excel (`verifica_finale.json`, ordine delle risposte come nell'Excel).
- **Spiegone** (Parti 2 e 3): ripasso animato per argomento con le voci Kore dei ripassi già generate (nessuna voce SPG nuova), con l'acquerello dell'argomento oppure la miniatura della mappa. Limite: dove manca un acquerello compare solo la miniatura della mappa finale, non le mappe costruite ramo per ramo.
- Voci Kore: tutte controllate con trascrizione e confronto parola per parola. Sostituite le voci difettose con le `_R2`/`_R3` della master. In una fase intermedia avevo ritagliato a mano `A04_Q4_R` e `T03_R`; nel montaggio finale sono state usate le voci rigenerate dalla master (`A04_Q4_R_R3` 0,958, `T03_R_R2` 1,0, `P2_COMPITI_FINE` 1,0 di somiglianza col testo). Voci con corrispondenza non perfetta per il confronto automatico (omissioni su numeri): non verificate una per una a orecchio.
- Compiti (aggiornato 16/12): 5 esercizi della prof in `compiti.json`, coincidenti parola per parola con il suo PDF «Lezione 1: Preparazione parte I». Nel video (Parte 3, da 51:11): intro «Compiti», una sola voce Kore `COMPITI` della master con i tempi di ogni compito (uno alla volta con bordo giallo), riga finale «Svolgi i compiti qui sotto e premi Consegna…». La trascrizione automatica della voce `COMPITI` ha somiglianza 0,853 col testo (l'ASR sente «Bread for System» al posto di «Bradford System» e «affollatura» al posto di «follatura»): non verificato a orecchio, da ascoltare. La cartella `compiti/` citata dalla master non era sul ramo voci.

## Refusi del materiale corretti solo nelle nostre grafiche
- «Bombix mori» → **Bombyx mori** (p. 31)
- «sgassatura» → **sgrassatura** (p. 12)
- «ai altoforni» → **agli altoforni** (p. 20)
- «africa», «asia» → **Africa**, **Asia** (p. 26); «turchia», «ankara», «sudafrica», «stati uniti» → **Turchia**, **Ankara**, **Sudafrica**, **Stati Uniti** (p. 28)
Numeri e contenuti lasciati come nel materiale. Il nome esatto della materia è stato copiato dal materiale.

## Anomalie nel pezzo della prof
- Il pezzo dell'argomento 7 era uscito con il video più corto dell'audio (326 s contro 347 s): rifatto sfondo e composizione (357 s); prima della consegna controllato che video e audio dei 10 pezzi coincidano.
- La trascrizione automatica riporta alcune parole errate (es. «cuscitura», «strilliatura»): sono errori dell'ASR nella tabella `fine_pezzi.txt`, non del video.

## Tagli proposti a Sara (non eseguiti)
Nessun taglio oltre le pause è stato applicato e non ho individuato candidati: non ho riascoltato il parlato dell'originale alla ricerca di ripetizioni. Decide Sara.

## Cosa NON è stato verificato
- Ascolto a orecchio delle voci e del parlato.
- Confronto di tutti i numeri e le sigle con l'originale oltre al doppio controllo sulle schede dei pezzi della prof.
- Timbro della Parte 2; controllo severo (`controllo_finale.py`): non eseguito (quello rapido è arrivato in fondo).
- Le immagini acquerello della master sono state usate come arrivate, controllate solo sul foglio dei fotogrammi.

## Controllo separato (§11)
Eseguito da un agente leggero su fogli, json e file di consegna: sha256 OK, forma di `compiti.json`, quiz e verifica OK, sottotitoli OK. Ha confermato i difetti 1–5 sopra.

## Per la master
Se le pause dei quiz e i titoli su due righe vanno corretti, serve rifare le schede quiz e ricodificare (circa 45 minuti); la dispensa e i PDF si rifanno dopo.

## Aggiornamento 16/12
Parte 3 ricodificata solo per la scena compiti. Rifatti su di essa: controllo rapido (52,94 min, −16,8 LUFS, −1,2 dBTP, solo errore pause mute: 36), scatto jingle Q9/Q10/QT a 0,000 s, sottotitoli (283 blocchi), scheda, timeline, dispensa e mappe, pezzi da 90 MB e sha256 (6/6 OK). Il controllo dell'agente separato sulla Parte 3 non è stato ripetuto sul nuovo file.

## Aggiornamento 28/12 · Coda «Compiti» (solo Parte 3)
- **Cosa è cambiato:** dopo l'ultima domanda della verifica ora c'è la **sigla finale del kit** (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i 5 compiti uno alla volta con bordo e pallino gialli (una sola voce Kore `COMPITI`, tempi da `COMPITI_tempi.json`), poi la riga finale a voce e sullo schermo. Tolti la vecchia scheda compiti bianca (la card 2 era tagliata), il «Buon lavoro!» e la vecchia sigla.
- **Testi:** i 5 compiti coincidono parola per parola con `mappe/compiti_cucina_tecnologie.json` (verificato in automatico). Voce `COMPITI` e `P2_COMPITI_FINE` della master, **non riascoltate** da me.
- **Riga finale:** la voce della master dice «arrivano alla docente» (non «al docente»); schermo e sottotitoli coincidono con la voce.
- **Montaggio:** corpo copiato senza ricodifica fino al minuto 51:07,9; da lì in poi ricodificato con gli stessi parametri (x264 veryfast CRF 19, AAC 192k 48 kHz) un solo pezzo. Niente rimontaggio del resto. Durata 52:45,4, fotogrammi 94 961 (= durata × 30), 185 MB, sha256 aggiornati.
- **Controllo rapido:** −16,7 LUFS, −1,2 dBTP, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min. **ESITO DA CORREGGERE per un solo motivo, che c'era già prima e non riguarda la coda: 35 pause mute oltre 2,5 s dentro le schede quiz** (16:19–20:09, 32:53–37:21, 41:37–45:49). Nella coda nuova non c'è nessuna pausa muta. Per correggerle serve toccare le schede quiz (rimontaggio): decide la master.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe **non rigenerati** (le pagine dei compiti della dispensa restano quelle vecchie); controllo dell'agente separato non ripetuto; la coda l'ho guardata sul foglio e su 8 fotogrammi, non ascoltata.
- Sottotitoli: aggiunti i blocchi dei compiti e della riga finale (voce Kore) in fondo al `.vtt`.
