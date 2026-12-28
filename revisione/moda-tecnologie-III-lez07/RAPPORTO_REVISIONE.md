# Rapporto di revisione · Tecnologie (Prof.ssa Caputi) · «Nobilitazione, Parte II» · moda-tecnologie-III-lez07

Materiale della prof: video 68,2 min (oltre i 65) → **2 Parti**, tagliate alla fine di un argomento.
Montaggio rifatto da zero nel modello Gonna / grafica del 22/11 (fondo bianco, card intere, schede blu, prof nel tondo ripulito con fascia gialla). Riusati dal 22/11 solo trascrizione, quiz e voci giuste.

> Le misure aggiornate dei file ora consegnati sono in fondo, in «Mappe inserite 27/12». La tabella qui sotto è quella della prima consegna.

## Misure (prima consegna, 12/12)
| | Parte 1 | Parte 2 |
|---|---|---|
| Argomenti | 1–5 | 6–9 |
| Durata | 40,65 min | 41,57 min |
| Fotogrammi (durata×30) | 73164 = attesi | 77076 = attesi |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz | idem |
| Peso | 175 MB | 175 MB |
| Volume | −16,2 LUFS | −16,2 LUFS |
| Picco vero | −1,7 dBTP | −1,7 dBTP |
| Timbro (>4 kHz / >100 Hz), originale −19,1 dB | −19,9 dB | **−20,4 dB** (0,4 dB oltre il −20 indicato; 1,5 dB dall'originale; lontano da −25) |
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Jingle quiz (scarto) | +0,003 s (Q1–Q5) | +0,003 s (Q6–Q9) |

Il foglio dei fotogrammi di entrambe le Parti è stato aperto e guardato: piè di pagina solo materia + «Pagina N», schede titolo/ripasso/glossario/quiz in blu a tutto schermo, card intere a 3 al massimo, bordo giallo sulla card in corso, nessun nome della prof fuori dalla fascia gialla, nessuna pausa muta oltre 2,5 s.
Il controllo del picco ha richiesto un secondo passaggio: il primo montaggio aveva +2 dBTP (limitatore a campioni, non sovracampionato). Ora limitatore a 192 kHz; l'audio è stato rimontato sul video già codificato (video identico, nessun rifacimento).

## Struttura
Sigla → copertina (titolo esatto «Nobilitazione, Parte II», voce di benvenuto) → per argomento: titolo con jingle, prof con slide, approfondimento animato, pillola di ripasso con jingle, scheda quiz (5 s, jingle) → glossario → ripasso finale. La Parte 2 si apre con lo **spiegone** della Parte 1 (voce Kore, acquerelli della Parte 1) e si chiude con la **verifica di sbarramento** (scheda + jingle; le 12 domande del test Excel in `verifica_finale.json`, soglia 80% = 10/12) e la sigla finale con avviso dei diritti.
Argomenti: 1 Trattamenti e sistemi di macchine · 2 Durata e obiettivi delle nobilitazioni · 3 Mercerizzazione, calandratura e lucidatura · 4 Marezzatura, ceratura e stabilità dimensionale · 5 Le nobilitazioni che agiscono sul pelo · 6 Uso del prodotto e mano del tessuto · 7 Solidità del colore e prove · 8 Controlli, sicurezza e norme tecniche · 9 Tutela del consumatore e casi reali.
Quiz (5 domande × 9 argomenti) dal materiale della prof, approvati dalla master: `quiz_argomenti_ParteN.json`.

## Tagli della prof: tabella (fine di ogni pezzo)
Un solo pezzo continuo per argomento; tagli solo su pause tra frasi, ai fotogrammi (1/30 s), audio tagliato in modo identico (sincronia per costruzione). Pause > 1,2 s accorciate a 0,6 s **solo dopo fine frase** (. ? !).
| Arg. | Minuti nel video-prof | Ultime parole | Frase finita |
|---|---|---|---|
| 1 | 0.0 → 3.8 (orig. 0:00–3:48) | …effettuare le lavorazioni richieste sui nostri vari tessuti. | sì |
| 2 | 3.8 → 12.3 (orig. 3:49–12:16) | …sia inoltre rimosso successivamente con un lavaggio adeguato. | sì |
| 3 | 12.3 → 22.1 (orig. 12:16–22:06) | …dei rigati. In questo caso parliamo dei Sears. | sì |
| 4 | 22.1 → 30.2 (orig. 22:06–30:09) | …immesso da dei tubi posti in apposite camera. | sì |
| 5 | 30.2 → 33.1 (orig. 30:09–33:03) | …in qualche modo di migliorare questo processo stesso. | sì |
| 6 | 33.1 → 38.8 (orig. 33:03–38:46) | …ci aiuta a distruggere i batteri sotto l'unica. | sì |
| 7 | 38.8 → 47.4 (orig. 38:46–47:23) | …dei grigi che possiamo vedere appunto qui accanto. | sì |
| 8 | 47.4 → 57.3 (orig. 47:24–57:19) | …stesso che va ad acquistare quel determinato materiale. | sì |
| 9 | 57.3 → 68.2 (orig. 57:19–68:10) | …andare ad ottenere a ciclo di lavorazione ultimato. | sì |
(Le parole «Um», «sotto l'unica», «dei Sears» sono come le trascrive il riconoscimento vocale; l'audio non è modificato.)
Inizio dei pezzi: tutti cominciano su frase intera (controllato sulla trascrizione: es. «Procediamo con il discorso…», «La mercerizzazione invece subentra nel 1791…», «La goffratura…», «In realtà c'è da dire che…»); nella tabella sopra il pezzo 3 mostra «mercizzazione» perché il riconoscimento vocale aveva spezzato la parola «La».

## Proposte di taglio (decide Sara — NON eseguite)
La prof ripete spesso gli stessi concetti e usa riempitivi («diciamo», «Um»). Non ho tagliato nulla oltre alle pause. Se Sara vuole accorciare, le Parti sono già sotto 42 min, quindi non c'è necessità di tagli.

## Cose da sapere / NON conformi (dichiarate)
1. **Parti più corte di 50 min** (40,65 e 41,57): la lezione ha solo 68 min di prof, le schede quiz sono segnaposto di 5 s (quiz sulla piattaforma) e le voci Kore sono brevi. Non allungato (CLAUDE.md §3.6).
2. **Mappe**: ritrovate dalla prof il 27/12 e inserite. Vedi la sezione «Mappe inserite 27/12» in fondo.
3. **Compiti (v2, 16/12)**: la prof li ha mandati dopo la prima consegna. Aggiunti in fondo alla Parte 2, dopo la sigla finale: intro «Compiti» di 3,5 s con jingle, una sola voce Kore `COMPITI` con i 5 compiti (parole esatte di `compiti.json`), un compito alla volta col bordo giallo (tempi dai silenzi della voce: 0, 11,2, 22,9, 34,2, 47,6 s; guardati 3 fotogrammi), riga finale `COMPITI_FINE`. Il resto della Parte 2 è invariato. `compiti.json` consegnato. Il numero di lezione del titolo del PDF della prof non compare nel video.
4. **Pillole con meno di 4 righe**: argomento 1 e argomento 3 hanno 2 righe (voci disponibili).
5. **Approfondimenti animati di 17–32 s** (voci Kore più corte dei 40–60 s richiesti): A1, A2, A3 (lino/prato) e A3b (mercerizzazione), A4 (lana cotta), A5 (cardo), A6 (loto), A7–A9. Sono solo dal materiale; in alcuni non c'è immagine.
6. **Voci della pillola dell'argomento 2**: le voci rifatte `A3_R1_R2` e `A3_R2_R2` sono già nella Parte 1 dal 13/12 (ricontrollato il 27/12 sull'audio del video: corrispondenza 0,995 e 0,997; le vecchie non ci sono più).
7. **Pronuncia dei nomi stranieri** (crock meter, Martindale, Random Tumble Pilling Tester, Solarbox…) NON verificata ascoltando.
8. **Una card sola oltre 60 s** nell'argomento 9 (77,5 s); argomento 1: 47 s. (non bloccante)
9. **Tondo della prof**: 192 px, circa 1,4× il tondino originale; la qualità è limitata dall'origine (62 px di diametro).
10. **Timbro Parte 2** −20,4 dB (vedi tabella).
11. **Sincronia labbra/voce**: garantita dal taglio identico di video e audio, **non misurata** con strumento.
12. **Le 10 verifiche card/trascrizione** (bordo giallo ±1 s): allineamento automatico PDF↔parlato con ancore; non fatte a campione a mano.
13. **Verifica di sbarramento**: nel video solo scheda introduttiva con jingle; le domande sono nel json (come la consegna accettata di Laboratori lez5).
14. Acquerelli non usati: `IMG_T2_calandra`, `chintz`, `marezzato`, `mantella`, `operaio` (inclusi nello spiegone solo alcuni). Fonte immagini: acquerelli generati dalla master; nessuna immagine web, nessuna foto di persone.

## Refusi e anomalie del materiale della prof
- Il PDF è testo; le slide mantengono le sue frasi intere (maiuscola iniziale ripristinata dove l'elenco puntato era minuscolo).
- Sottotitoli: i termini sbagliati dal riconoscimento vocale sono corretti con il vocabolario del PDF (es. «mercerizzazione», «carbonissaggio», «Martindale», «crock-meter»). La prof parla «dei Sears» nel parlato: nei sottotitoli è lasciato come la trascrizione indica; da ricontrollare dalla master.
- Numeri e misure riportati come li dice/scrive la prof, senza calcoli (es. «1791» mercerizzazione, 20%, 40% di resistenza, 20 ore, 5 kg per 4 ore a 37 °C, 7.000 / 14.000 / 20.000 cicli).
- Il test Excel (12 domande) usato tale e quale.

## File consegnati
Video a pezzi da 90 MB con sha256, `.vtt` (544 e 559 cue; spenti all'avvio), `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_argomenti_ParteN.json`, `verifica_finale.json`, fogli dei fotogrammi e `controllo_rapido_*.json`, dispense A4 (`Dispensa_Tecnologie_Lez7_ParteN_A4.pdf`, testo selezionabile, copertina con solo materia e titolo, piè di pagina materia + pagina).


## v2 (16/12)
Solo Parte 2 ricodificata con il pezzo Compiti. Parte 1 invariata. controllo_rapido Parte 2: ESITO OK; jingle quiz +0,003 s; timeline, scheda e vtt rigenerati (i compiti non hanno sottotitoli: voce Kore). La sigla finale ora non è più l'ultimo pezzo: seguono intro e compiti (come CLAUDE.md §3.4).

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
- Il controllo dell'agente separato (§11) è fatto (27/12): vedi sotto.
- Le **dispense A4** sono quelle di prima: non contengono le mappe, che hanno il loro PDF (`Mappe_Tecnologie_Lez7_A4.pdf`).

## Controllo dell'agente separato (§11), 27/12
Esito: **nessun difetto bloccante** sui file della consegna. Controllati OK: sha256 dei pezzi (ricalcolati), formato 1920×1080 30 fps, fotogrammi = durata × 30, peso < 400 MB, controllo rapido ESITO OK su entrambe le Parti, timeline con MAP tra approfondimento e pillola, piè di pagina solo materia e «Pagina N», schede blu, Figtree, card ≤ 3, mappe a 34 px (legenda 28 px), compiti.json = master, quiz e verifica, sottotitoli, PDF delle mappe (6 pagine A4 orizzontali, copertina con «MAPPE», nessun nome del docente né numero di lezione), confronto delle 5 mappe con gli originali (stessi riquadri, collegamenti e parole).
Difetti non bloccanti: (1) Glossario Parte 2 a 43:24: la card «Degrado» tocca il fondo di «Mano del tessuto», leggibile, fuori dalle scene nuove; (2) dispense A4: contenuto su due terzi della pagina e bianco dell'acquerello sul bordo di alcune card (Parte 1); (3) sottotitoli: mancano su approfondimento 5, pillola 5, glossario e ripasso finale (Parte 1) e su verifica e compiti (Parte 2); (4) `titolo` nelle schede di pubblicazione «Nobilitazione · Parte 1/2», non il titolo esatto; la copertina del PDF mappe riporta anche «Tecnico Sistema Moda · III anno» come la dispensa.
Non verificato: pronuncia dei nomi stranieri (nessun ascolto), sincronia labbra/voce non rimisurata, bordo giallo su 10 punti non fatto a campione, timbro con il metodo del 12/12 (Parte 2 a −20,4 dB, appena oltre il limite −20), schermate ferme oltre 90 s (il json non lo copre).

## Correzioni 28/12
**Difetto (BLOCCANTE):** le soste di quiz e verifica della pagina cadevano su scene sbagliate (Q2–Q5 in Parte 1, Q6–Q9 e VF in Parte 2), perché i tempi della pagina non erano stati aggiornati dopo l'inserimento delle mappe del 27/12.
- Durata della pagina vecchia (dal controllo B): Parte 1 = 2441,07 s, Parte 2 = 2569,2 s. Durata dei video finali, misurata dopo aver ricomposto i pezzi (sha256 uguali a quelli in consegna): **Parte 1 = 2539,93 s, Parte 2 = 2777,73 s**. La pagina va quindi aggiornata dalla master (non toccata da me).
- **Tempi giusti** in `soste_moda-tecnologie-III-lez07-p1.json` e `-p2.json` (inizio della scheda blu + 1,8 s):
  - Parte 1: Q1 319,13 · Q2 955,63 · Q3 1622,83 · Q4 2219,77 · Q5 2448,03
  - Parte 2: Q6 559,53 · Q7 1134,13 · Q8 1794,50 · Q9 2584,00 · VF 2691,77
- **Verifica:** per ciascuno dei 10 tempi ho estratto un fotogramma dal video finale: al secondo indicato c'è la scheda blu giusta («Quiz 1…9», «Verifica finale»). VF (2691,77) e Q9 (2584,00) sono due schede diverse: il dubbio sulla «top» uguale era un errore del CFG della pagina.
- `timeline_Parte1_v3.json`, `timeline_Parte2_v4.json`, `scheda_pubblicazione_Parte1_v3.json`, `scheda_pubblicazione_Parte2_v4.json` rigenerati sul video finale (durata misurata col kit): contenuto identico alle versioni precedenti, che erano già coerenti col video; cambia solo il numero di versione. Video **non ricodificato**, nessun pezzo modificato.
- Non verificato: la pagina con i tempi nuovi (la aggiorna la master); nessun altro bloccante cercato oltre a quelli assegnati.
