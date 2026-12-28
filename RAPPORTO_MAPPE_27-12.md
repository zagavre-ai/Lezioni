# Mappe Tecnologie lez04 (Tessitura parte I): rapporto

## Mappa -> argomento
| Mappa | Contenuto | Inserimento | Motivazione |
|---|---|---|---|
| 1 | Tessuti a navetta: struttura e caratteristiche | **Parte 1, argomento 2** «Verso, cimose, altezza, dritto e rovescio» | Copre gli argomenti 1 e 2 (ordito, trama, tessitura + elementi del tessuto, cimose, altezza, dritto/rovescio, verso): dopo l'ultimo dei due. |
| 2 | Armature dei tessuti | **Parte 1, argomento 4** «Le armature: tela, saia, raso, e i tessuti composti» | Tela, saia, raso, tessuti composti, concetti base (rapporto, messa in carta) e classificazione estetica: copre gli argomenti 3 e 4, quindi dopo il 4. |
| 3 | Processo industriale della tessitura a navetta | **Parte 2, argomento 5** «Dal progetto al telaio» | Progettazione, orditura, imbozzimatura, Jacquard (1801), telaio ortogonale, inserzione trama e operazioni finali: nel .vtt Parte 2 sono tutti entro 10:00 (fine arg. 5, quiz a 586 s). |
| 4 | La maglieria e le macchine | **Parte 2, argomento 7** «Le macchine da maglieria» | Struttura della maglia/boccole (arg. 6) e macchine, parametri, produzione (arg. 7): copre 6 e 7, quindi dopo il 7. |
| 5 | Punti maglia e strutture decorative | **Parte 2, argomento 8** «Finezza, punti ed effetti: colore e imbottitura» | Jersey, coste, piqué, intarsio, vanisé, felpa/pile, finitura: nel .vtt dopo 27:20 (arg. 8). |

Dubbio residuo (basso): mappa 1 potrebbe stare anche dopo l'arg. 1; scelto l'arg. 2 perché la mappa contiene anche gli «Elementi del tessuto» (arg. 2). Mappa 3: «sistemi di inserzione trama» sono citati a 8–10 min della Parte 2, cioè ancora in arg. 5.

## Titoli
Nessuna mappa della prof ha una domanda come titolo: **tutti i titoli sono scritti da me** con le sue parole (il suo titolo resta nel riquadro centrale):
1. «Come sono fatti i tessuti a navetta e quali sono le loro caratteristiche?»
2. «Quali sono le armature dei tessuti?»
3. «Come si svolge il processo industriale della tessitura a navetta?»
4. «Che cos'è la maglieria e quali sono le sue macchine?»
5. «Quali sono i punti maglia e le strutture decorative?»

## Scelte di struttura
- In ogni mappa il riquadro-titolo di ramo e il suo riquadro-elenco (due riquadri collegati nell'originale) sono **uniti in un riquadro solo** (titolo in grassetto + voci) per poter tenere il testo a 34 px; parole e rami identici. Frecce: dal centro a ogni ramo (stessa struttura ad albero). Nessun riquadro è stato diviso.
- Colori scelti per significato: elenchi di elementi/esempi = menta; definizioni/parole chiave = paglierino; sequenze/date/passi = celeste; proprietà/effetti = lilla; centro = pesca. Ordine di costruzione: centro, rami in basso da sinistra a destra, poi quelli in alto.
- Nelle schede ho usato «×» in «2×2» e «→» come nell'originale.

## Refusi corretti
Nessun refuso trovato nelle cinque mappe (controllati accenti, maiuscole, nomi propri: Jacquard, Jersey, Cotton, coupé, piqué, vanisé, taffetas, satin). Uniformata solo la maiuscola iniziale delle voci di elenco dove l'originale ha minuscole miste; nessuna parola cambiata.

## Anomalie / dubbi per la master
- **«Metodo grafico R.G.T.»** (mappa 4): la prof non scioglie la sigla né nella mappa né nella lezione (.vtt). Non l'ho inventata: la voce dice «R G T». Se la master la conosce, va spiegata a voce.
- **«CAD tessile»** (mappa 3): la prof dice solo «software CAD», senza sciogliere la sigla; la voce dice «software C A D tessile».
- Mappa 3: il telaio ortogonale e la navetta compaiono nel «processo a navetta» insieme ai sistemi senza navetta (pinza, getti, proiettile): come nell'originale.
- Nessun numero che non torna: «1801» coincide con la lezione.

## Voci (testi_voci_mappe.json, costruito da `costruisci_testi.py`)
MAPPA_1_TESSUTI_NAVETTA (100 parole), MAPPA_2_ARMATURE (90), MAPPA_3_PROCESSO_TESSITURA (97), MAPPA_4_MAGLIERIA_MACCHINE (89), MAPPA_5_PUNTI_MAGLIA (81). Durata stimata 35–45 s a ritmo narrante (circa 2,3 parole/s): al limite basso, la master controlla dopo la generazione. Numeri in lettere («milleottocentouno», «due per due»); «S o Z» letto «esse o zeta»; niente nome del docente. Ordine di lettura = ordine di costruzione (centro, basso sx→dx, alto).

## Controlli
Avvisi dello strumento = **0** in tutte e 5 le mappe; corpo testo 34 px (minimo imposto dallo strumento); nessun riquadro fuori foglio o sovrapposto; titolo su max 2 righe; PNG visionate una per una e confrontate con l'originale (tutte le parole presenti, nessuna aggiunta). Non verificato: ascolto delle voci (le genera la master).

File: mappa1..5.json, m1..m5/ (mappa.png, stato_k.png, pagina.pdf, misure.json), genera_schede.py (sorgente delle schede), costruisci_testi.py, testi_voci_mappe.json.
