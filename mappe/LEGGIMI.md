# Mappe della Prof.ssa Caputi ritrovate il 27/12/2026 (66 PNG, originali: non modificarli)

Sara le ha trovate nelle sue cartelle. Le lezioni erano state chiuse con la sola pillola di ripasso perché le mappe mancavano. Ora le mappe vanno **inserite**.

| Materia (cartella) | Lezioni e numero di mappe |
|---|---|
| tecnologie | 2, 3, 4, 7, 8 (5 ciascuna); 5, 6 (4 ciascuna) |
| cucina | 2, 3 (4 ciascuna); 4, 5 (5 ciascuna) |
| laboratori_tecnologici | 1, 2, 5 (5 ciascuna) |

Nome dei file: `Lezione NN - Mappa X.png`, dove X è l'ordine delle mappe nella lezione. La master ha controllato che ogni mappa corrisponde agli argomenti della sua lezione.

Esclusi:
- Laboratori 3, 4, 10, 11, 12 e 13: la prof conferma che le mappe non sono previste;
- Alimentazione 1, 2 e 3: si aspettano dalla prof il 28/12.

## Cosa fare per ogni lezione (CLAUDE.md §6)
1. **Ridisegna ogni mappa in vettoriale**, nitida e grande:
   - stessa struttura, stesse frecce, **stesse parole** della prof;
   - colori BES (pesca, celeste, paglierino, menta, lilla) con la legenda in alto a destra;
   - testo blu notte, almeno 34 px.
   Se la mappa non ha una domanda come titolo, scrivila con le parole della prof e dichiaralo nel rapporto. I refusi si correggono e vanno nel rapporto.
2. **Mettila alla fine del suo argomento**, dopo l'approfondimento e prima della pillola e del quiz (§3.3).
   - Se una mappa copre più argomenti, va dopo l'ultimo di questi.
   - La mappa si costruisce **ramo per ramo** con la voce Kore che la legge, con il riquadro acceso in giallo. Alla fine resta ferma 4 s.
   - Transizioni con `trans.wav`. Nessuna scheda muta oltre 2,5 s.
3. **Mappa finale** della lezione prima della verifica, se non c'è già. Le mappe vanno anche nello **spiegone** delle Parti successive, se la lezione ha più Parti.
4. **Voci:** scrivi i testi in `testi_voci.json` sul ramo `voci-<tag>` (nomi `MAPPA_<n>_...`), solo con le parole della mappa. Poi avvisa con `stato.py --serve_master`. Le voci le genera la master.
5. **PDF delle mappe:** A4 orizzontale. Copertina identica a quella delle slide, con la scritta «MAPPE».
6. Ricodifica solo le Parti toccate, senza rifare il montaggio: si inseriscono le scene delle mappe.
   - Controllo rapido ESITO OK, con il foglio dei fotogrammi da guardare.
   - Riconsegna su `revisione-<tag>` con il RAPPORTO aggiornato (sezione «Mappe inserite 27/12»).
7. Per il §11 lavora sui file della consegna con un agente separato e leggero.

## Compiti della prof (Cucina 1–10, Tecnologie 1–8), aggiunto il 27/12 alle 24
Il testo esatto dei compiti è in `mappe/compiti_cucina_tecnologie.json`, nel formato `tag: [titolo, materia, [domande]]`. Le lezioni consegnate senza compiti ora li hanno. Nella stessa riconsegna:
- metti `compiti.json` sul ramo revisione, nel formato `{"titolo":…, "esercizi":[{"testo":…}]}`;
- in fondo al video, dopo la sigla finale, l'intro «Compiti» con il jingle. Poi i compiti, uno alla volta con il bordo giallo, letti dalla voce Kore con le parole esatte della prof: una sola voce `COMPITI` con tutti i compiti in fila. Chiudi con la riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti».
- Se il video ha già i compiti, controlla che siano questi.

## Alimentazione 1, 2 e 3: mappe arrivate dalla prof il 28/12 (23 PNG)
Sono in `mappe/alimentazione/`: lezione 1 con 12 mappe, lezione 2 con 6, lezione 3 con 5. Il numero X nel nome è l'ordine delle mappe nella lezione. La master ha controllato che corrispondono agli argomenti.
- **Sostituiscono** le mappe che le lezioni 1 e 2 avevano preso dal PDF.
- Si fanno come le altre: ridisegnate in vettoriale BES, costruite ramo per ramo con la voce Kore alla fine del loro argomento, mappa finale, spiegone, PDF delle mappe.
- Nella stessa riconsegna va anche la **coda dei compiti** (testo in `mappe/compiti_altre_lezioni.json`, voce COMPITI già pronta sul ramo voci).
