
## Mappe inserite 27/12
Le 5 mappe della prof, ritrovate il 27/12, sono state ridisegnate in vettoriale (colori BES, legenda in alto a destra, testo 34 px, titoli dei rami 38 px) e inserite nelle due Parti. Supera il punto 2 delle «Cose da sapere» («Nessuna mappa»).

| Mappa | Titolo (domanda) | Posizione | Perché |
|---|---|---|---|
| 1 | Quali sono gli scopi, le tecnologie e la durata della nobilitazione? | Parte 1, argomento 2 (`MAP2`) | copre gli argomenti 1 e 2 |
| 2 | Quali sono le nobilitazioni estetiche? | Parte 1, argomento 4 (`MAP4`) | copre gli argomenti 2 (candeggio, carbonissaggio), 3 e 4 |
| 3 | Quali sono i trattamenti per antirestringimento, pelo e mano? | Parte 2, argomento 6 (`MAP6`) | copre gli argomenti 4, 5 e 6 |
| 4 | Quali sono i finissaggi funzionali? | Parte 2, argomento 6 (`MAP6b`) | argomento 6 |
| 5 | Come si fanno il controllo qualità e la sicurezza? | Parte 2, argomento 9 (`MAP9`) | copre gli argomenti 7, 8 e 9 (coloranti azoici, silice e Martindale sono spiegati nel 9) |

Ogni mappa sta dopo l'approfondimento e prima della pillola. Gli argomenti 1, 3, 5, 7 e 8 non hanno una mappa che si chiude lì: restano come prima.

**Mappa finale e spiegone (scelta nostra, da confermare).** La lezione non ha una mappa unica della prof, quindi non ne è stata inventata una:
- `MAPF`, dopo il ripasso finale e prima della verifica: scheda con le 5 domande, poi le 5 mappe intere una dopo l'altra;
- `MAPS`, in fondo allo spiegone della Parte 2: le mappe 1 e 2 della Parte 1.

**Scritto da noi, non dalla prof:**
- i 5 titoli in forma di domanda (le mappe hanno solo il riquadro centrale), con le parole del riquadro centrale;
- le sigle rispiegate (regola BES): UNI (Italia), DIN (Germania), ISO (internazionale), EN ISO (europea e internazionale), con le parole della lezione; «DPI, cioè dispositivi di protezione individuale» e «PVC (polivinilcloruro)» sono lo scioglimento normale della sigla, **non presente nel PDF della prof**.

**Refusi e forma:** «Crepon» → «Crépon»; «Froissé» → «froissé»; nella mappa 5 «Valuta:» era una voce dell'elenco e ora lo introduce; i titoli in maiuscolo sono in maiuscolo e minuscolo.

**Disposizione:** stessi riquadri e stessi collegamenti (centro → titolo del ramo → elenco). Nei rami in alto l'elenco sta sopra il titolo; le linee della prof hanno la punta di freccia verso l'esterno; tre elenchi lunghi sono su due colonne. I colori della prof (uno per ramo) sono sostituiti dai ruoli BES.

**Montaggio:** taglio 0,4 s prima della scheda seguente, nel silenzio. Le parti non toccate del video sono copiate senza ricodifica; ricodificati solo le giunzioni e le scene. L'audio è ricodificato una volta in AAC 192k con limitatore. Nei 4 s di mappa ferma c'è un soffio leggero di `trans.wav`, così non c'è silenzio oltre 2,5 s. Sottotitoli della prof spostati senza ritrascriverli, più quelli della voce delle mappe; corrette 4 sovrapposizioni di pochi decimi già presenti.

**Trovato nella consegna precedente, NON corretto:** nelle dispense A4 il contenuto occupa solo i due terzi della pagina, in alto a sinistra, e nella copertina della Parte 1 il fondo bianco dell'acquerello copre il bordo di tre card (§9: a tutta larghezza). L'acquerello di copertina ha scritte in inglese.

### Misure
| | Parte 1 (`_1080p_v2.mp4`) | Parte 2 (`_1080p_v3.mp4`) |
|---|---|---|
| Durata | 42,33 min (prima 40,68) | 46,30 min (prima 42,82) |
| Fotogrammi (durata × 30) | 76198 = attesi | 83332 = attesi |
| Peso | 179 MB | 200 MB |
| Volume / picco vero | −16,3 LUFS / −1,6 dBTP | −16,3 LUFS / −1,7 dBTP |
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| Jingle dei quiz | +0,002 / +0,003 s (Q1–Q5) | +0,003 s (Q6–Q9) |
| Timbro (>4 kHz meno >100 Hz) | −10,5 dB (prima −10,4) | −11,2 dB (prima −11,1) |

Il timbro è misurato con `volumedetect` (livello medio) e serve solo per il confronto prima/dopo: non è lo stesso metodo della tabella del 12/12.

- **Prof invariata:** fotogrammi e audio confrontati prima e dopo l'inserimento in due punti di ogni pezzo: audio allineato al campione, nessuna differenza oltre la ricodifica (ESITO OK in entrambe le Parti).
- **Voci (7):** nessuna troncata, ultimi 50 ms a 0,000. Trascritte per intero e poi riquadro per riquadro: tutte le parole presenti, tempi dei riquadri presi dalla trascrizione e agganciati alle pause (nessuno stimato). Le differenze rimaste sono di riconoscimento vocale (es. «Riflione e livigatura», «Marizzatura», «Kinz», «sir saccher»).
- **Fogli dei fotogrammi** guardati, più 31 fotogrammi delle scene nuove e delle giunzioni.

### Compiti
Compiti: controllati = master (i 5 testi coincidono con `compiti_cucina_tecnologie.json`). In `compiti.json` il titolo ora è «Nobilitazione parte II» (prima aveva il numero della lezione). Sulla scheda nel video c'è solo «Compiti», senza numero. Nessuna voce nuova.

### NON verificato
- La **pronuncia** dei nomi stranieri non è stata ascoltata da una persona: solo trascritta. Da ascoltare: chintz, seersucker, crêpe, crépon, froissé, «riflessione e levigatura» (Parte 1, da 35:50 circa).
- Il **controllo dell'agente separato (§11)** non è compreso in queste misure, che sono di chi ha montato.
- Le **dispense A4** sono quelle di prima: non contengono le mappe, che hanno il loro PDF (`Mappe_Tecnologie_Lez7_A4.pdf`).
