# RAPPORTO MAPPE · fase 1 · alb-cucina-III-IV-lez04 (Gastronomia internazionale 1)

Cinque mappe ridisegnate in vettoriale (HTML/SVG → PNG 1920×1080 + PDF), caratteri minimo 34 px, `controllo.json` di tutte: «OK senza problemi» (nessuna sovrapposizione, niente fuori schermo, nulla sotto 34 px). Strumento: `strumenti_mappe/mappa_bes.js`, migliorato (colonne dentro un riquadro, larghezza automatica, posizionamento relativo, legenda su 2 colonne, frecce più grandi, altezza riga più stretta); l'uso resta uguale.

## Collocazione (dettagli in `piano_inserimento.json`)
| Mappa | Titolo | Dopo | Taglio (s) |
|---|---|---|---|
| 1 | Gastronomia europea | AP3 | 1011,233 |
| 5 | Globalizzazione e cultura alimentare | AP4 | 1431,467 |
| 2 | Area slava e mediterranea | AP5 | 1809,600 |
| 3 | Gastronomia asiatica | AP6 | 2258,200 |
| 4 | Gastronomia delle Americhe | AP8 | 2876,367 |
La mappa 5 (religioni, globalizzazione, comunità) è detta dalla prof nell'argomento 4, quindi va prima della 2. I tagli sono misurati sul video consegnato (confine AP→pillola). Mappa finale e spiegone: vedi piano (spiegone no, una sola Parte; mappa finale proposta, decide la master).

## Parole identiche: sì, riquadro per riquadro
Ho confrontato ogni mappa con il PNG originale: tutte le voci presenti, nessuna aggiunta, stessa struttura (centro → rami → elenchi). Differenze volute: titoli dei rami in maiuscolo/minuscolo invece di tutto maiuscolo; elenchi raggruppati in colonne dentro lo stesso riquadro perché a 34 px non entrano in una colonna sola.
Refusi corretti: «Boeuf bourguignon» → «Bœuf bourguignon»; «Cevapcici» → «Ćevapčići».
Titoli scritti da noi (nessuna mappa aveva la domanda; il riquadro centrale resta con le parole della prof):
1. Quali sono le macroaree della gastronomia europea?
2. Quali sono le cucine dell'area slava e mediterranea?
3. Quali sono le cucine della gastronomia asiatica?
4. Come si presenta la gastronomia delle Americhe?
5. Che rapporto c'è tra globalizzazione e cultura alimentare?

## Colori (per significato)
pesca = riquadro centrale; paglierino = titoli dei rami (parole chiave); menta = elenchi di piatti, prodotti, esempi; lilla = «Globalizzazione gastronomica» e le sue voci (mappa 5, conseguenze); paglierino anche per «Il cibo è considerato un dono…» (mappa 5, concetto). Celeste non usato (nessuna data o sequenza).

## Voci Kore
5 voci `MAPPA_1…5` in `testi_voci.json` su `voci-<TAG>`. Parole: 118 / 81 / 93 / 92 / 66 (circa 40-70 s). Ogni riquadro ha nel json il campo `voce` con la frase che lo legge (per i tempi). La domanda si legge insieme al riquadro centrale.

## Anomalie e dubbi
- «BBQ ribs»: sigla non spiegata nella mappa. Sullo schermo resta come la scrive la prof; la voce dice «BBQ cioè barbecue ribs». Decide la master se scrivere «BBQ (barbecue)» anche sullo schermo.
- «Halva» sta sia nella cucina slava sia in quella mediterranea; «Chimichurri» (una salsa) è sotto «Carni»; «Nachos» sotto «Piatti». Riportati come li ha messi la prof.
- Le macroaree della mappa 1 (Penisola iberica, Isole britanniche, Francia, Mitteleuropa, Nord Europa) sono diverse dalla domanda del quiz 1 («Area Iberico-Atlantica…»). Non toccato.
- La mappa intera resta ferma 4 s: il controllo rapido potrebbe segnalare una pausa muta oltre 2,5 s; se succede, mettere `trans.wav` o il jingle in coda.
- Nomi stranieri (Ćevapčići, Bœuf, Smørrebrød, Jamón ibérico, Pastéis de Belém…) da ascoltare dopo la generazione.
- Il PDF di uscita (`mappa_pagina.pdf`) è 16:9 senza copertina: il PDF A4 con copertina «MAPPE» è della fase 2.

## Non verificato
Voci non generate; nessun video montato; i tempi di ogni riquadro non allineati; PDF A4 con copertina non fatto; pronuncia non ascoltata; i tagli sono stati misurati su luminanza e controllati a occhio su 3 punti (1, 4, 6) all'inizio, poi calcolati; riverifica dopo il montaggio.
