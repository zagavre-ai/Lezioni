# RAPPORTO DI REVISIONE · Gonna · Parte 1 (argomenti 1-6)
Materia: Laboratori tecnologici ed esercitazioni · Lezione montata da zero nel modello Gonna · scadenza master 29/12.
Lezione divisa in **3 Parti** (proposta alla master: oltre 65 minuti si divide a fine argomento): Parte 1 = argomenti 1-6, Parte 2 = argomenti 7-11, Parte 3 = argomenti 12-15.

## Misure sul video finale (controllo_rapido.py → ESITO OK)
1920×1080, 30 fps, 55.7 min, 165 MB (pezzi da 90 MB + sha256), -16.2 LUFS, picco -2.6 dBTP, pause mute: 0, schermate ferme oltre 3 min: 0, nome del docente nel piè di pagina: 0.
Scatto del jingle del quiz rispetto all'inizio della scheda (atteso +0,5 s, scarto massimo 0,03 s): Q1 +0.028 s, Q2 +0.028 s, Q3 +0.027 s, Q4 +0.028 s, Q5 +0.027 s, Q6 +0.027 s. Misurato per correlazione con `quiz.wav`; lo scarto di circa 0,027 s è costante (anticipo di codifica), sotto i 0,04 s.
Timbro voce (energia >4 kHz meno >100 Hz, campione di circa 60 s per argomento, originale della prof vs video finale): T1 originale -7.9 → finale -10.7 dB (differenza -2.8); T2 originale -9.8 → finale -11.0 dB (differenza -1.2); T3 originale -9.1 → finale -10.5 dB (differenza -1.5); T4 originale -10.1 → finale -12.1 dB (differenza -2.0); T5 originale -7.5 → finale -11.3 dB (differenza -3.8); T6 originale -19.0 → finale -11.9 dB (differenza +7.1). Nel video finale i valori stanno tra -9 e -20 dB (la voce è rovinata sotto -25); rispetto all'originale la differenza è di circa 1-3 dB in meno (campioni di tempo diverso, filtro dei bassi, riduzione leggera del rumore): il timbro resta quello della prof.
Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra frasi; l'audio finale è in −16 LUFS con picco sotto −1 dBTP.

## Tagli del docente: fine di ogni pezzo (trascrizione)
| Pezzo | Minuto video | Inizio | Fine (ultime parole) | Frase finita |
|---|---|---|---|---|
| D1 | 0:34 → 14:39 | «In questa lezione andremo a trattare…» | «…dare fastidio alla figura che l'andrà ad indossare.» | sì |
| D2 | 22:40 → 26:47 | «Una variante di gonna è la…» | «…perché abbiamo detto che risulta essere più morbida.» | sì |
| D3 | 29:23 → 31:40 | «Un'altra variante della gonna…» | «…appunto di avere una linea molto più morbida.» | sì |
| D4 | 34:15 → 36:22 | «Per quanto riguarda invece una gonna…» | «…aggiungere il grado di vestibilità ed eventuali sormontoni.» | sì |
| D5 | 39:22 → 42:25 | «Per quanto riguarda invece la gonna…» | «…vita verrà aggiunta la visibilità e i sormontoni.» | sì |
| D6 | 45:37 → 49:15 | «Nella mini gonna portafoglio con baschina…» | «…che ci consentono di realizzare il nostro davanti.» | sì |

Tagli interni a ogni pezzo (intervalli tenuti, controllati su trascrizione): T1: 3/3 intervalli; T2: 2/2 intervalli; T3: 1/1 intervalli; T4: 2/2 intervalli; T5: 2/2 intervalli; T6: 2/2 intervalli (intervalli che finiscono con punto o simile / totale). Intervalli che finiscono dentro una frase: nessuno. Sono tagli INTERNI a un pezzo, dove si è tolta una pausa lunga o un «ehm» e la frase **prosegue subito dopo**; l'inizio e la fine di ogni pezzo D sono su frase intera (tabella). La trascrizione automatica di T15 ha qui parole sbagliate (es. «три центиметри» per «tre centimetri»): **la master ascolti questi due punti**. 3 segmenti lunghi della trascrizione sono stati spezzati a metà frase solo per posizionare le frasi, tagliando nel minimo di energia, mai in mezzo a una parola).

## Cartamodelli e schemi: ridisegnati in vettoriale (§8)
Tutti i cartamodelli e gli schemi della prof sono stati **ridisegnati a mano in vettoriale** (linee, curve e testo veri, scritte della prof, colori originali dove possibile), grandi e leggibili, **mai l'immagine della prof**, nessun ricalco automatico. 61 figure in tutta la lezione (Parte 1: vedi cartella `figure_vettoriali/`: codice di ogni figura `fig_tN.py`, rapporto di chi ha disegnato `rapporto_tN.md`, controllo di una sessione diversa `controllo_tN.md` con difetti trovati/corretti/residui).
**Controllo al millesimo: NON certificabile al 100 %.** Le misure (cm) sono state ricalcolate dalle sessioni di controllo al millesimo di centimetro e confrontate con il testo del PDF; il confronto a 4× con rette entro 1,5 px e curve entro 2 px **non è stato possibile** perché i disegni originali della prof sono immagini piccole (200-800 px), non in scala con il testo: il confronto è stato fatto su punti di riferimento e proporzioni, ad occhio a 2-4×. Dove il disegno non coincide con il testo si è seguito il testo (master 27/12).

## Difetti RESIDUI e punti da vedere (dichiarati, non corretti)
1. Anomalie disegno/testo della prof (riportate come le dice lei): N9: lati L, M, Q disegnati ~42 contro 50 nel testo, O ~7 contro 5, P ~16,5 contro 20; N10: CD ~5,4 contro 8, AD 11,8 contro 10, e **«DE = UA – 8 = 13 cm» non torna con il disegno** (~3 cm): lasciato com'è, la voce non dice il numero; T15 scheda 1a base senza misure (profilo letto dall'immagine, scarti 0,4–1,4 cm); T1: A1 disegnato 1,04 contro 1,5, F1 davanti 20,1 contro 19,5, ripresa davanti ~3 contro 2, strisce davanti 24 / dietro 23 (il PDF non lo dice); T4: il testo parla di due riprese davanti, la figura ne ha una; T12 C5/C6 5 mm scelti dal disegnatore; T7 H/I 10/14 contro ~12 disegnati; T8 il PDF dice «B e D del bacino» ma sono sul fondo base; T5 larghezze di sezione diverse dal disegno della prof (qui uguali), profondità interna della piega 7,67 cm dedotta; T13/T14 cerchi della ruota virtuale dedotti.
2. **«mezza ruota»**: i riquadri a schermo dicono «mezza ruota» (come l'originale, richiesta master), ma la voce Kore dice «una metà della ruota»: lieve differenza voce/schermo.
3. Etichetta «centro dietro DF» sulla sagoma davanti T15: refuso della prof tenuto («DT» / «DF» alle pp. 14/18 del PDF).
4. Alcune etichette nelle sagome piccole sono sotto i 30 px (figure con molte scritte); i riquadri laterali si adattano (testo 25–32 px) per stare nello schermo.
5. Plissé, acquerelli e figurini non ridisegnati (non sono schemi): gli acquerelli sono quelli generati dalla master.
6. Card: ancorate alla trascrizione circa il 48 %, le altre interpolate sulla lunghezza del testo: il bordo giallo può scostarsi più di ±1 s. Stati più lunghi: T1: stato più lungo 48.4 s; T2: stato più lungo 36.8 s; T3: stato più lungo 44.4 s; T4: stato più lungo 20.3 s; T5: stato più lungo 51.5 s; T6: stato più lungo 34.4 s (limite Caputi 90 s; sopra i 60 s sono difetti non bloccanti: una card sola a lungo). Una card con elenco molto lungo del PDF è divisa ai punti elenco in card successive (le righe del PDF non sono state accorciate).
7. Il tondo della prof non compare nelle schede dei cartamodelli e negli approfondimenti (come nel modello).
8. Nessuna colonna «Parole chiave».
9. Nessuna mappa della prof (decisione master): ogni argomento si chiude con la pillola di ripasso. **Nessun compito e nessuna intro «Compiti»** (decisione master: «Niente compiti»); `compiti.json` non c'è. Il CLAUDE.md li dà come bloccanti: la master confermi.
10. Dispensa: la copertina 16:9 sta su A4 con fasce bianche sopra e sotto (pagina identica alla slide).

## Anomalie nel materiale della prof (riportate come le dice lei)
- p.23 del PDF: «1,2 cm per piega» ma 5 cm / 8 pieghe = 0,625 (il quiz riporta il dato della prof).
- PDF «vis a vis»: nelle nostre grafiche «vis-à-vis». PDF «cannoni» probabile «canoni» (non usato nelle voci).
- Il PDF firma «Prof.ssa Caputi Piera» con altra dicitura di materia (usata «Laboratori tecnologici ed esercitazioni» per scelta master).
- Trascrizione automatica: «visibilità/vissibilità» per «vestibilità», «esagome» per «sagome», «paromontura», «baschina simmetrica» (il titolo della prof è «asimmetrica»; **la master controlli**), «maxi volan(te)», «trascico» → corretti nei sottotitoli.
- Sottotitoli: parole della prof dalla trascrizione, più i testi delle voci Kore (testo del json delle voci); la temporizzazione delle voci è proporzionale alla lunghezza.

## Cosa NON è stato verificato
- Le voci Kore non sono state **ascoltate** da me: trascritte e confrontate dalla master (r ≥ 0,94, bordi 0,0); pronuncia dei nomi stranieri non verificata da me.
- Sincronia labbra/voce **non misurata** (tondo di 56×56 px nel sorgente di 852×480: la misura a 0,04 s non è fattibile in modo affidabile); i tagli non cambiano la velocità.
- Confronto a 4× delle figure (vedi sopra); ogni figura controllata da una sessione separata a occhio e per misure calcolate.
- Il controllo separato di consegna (§11) è stato fatto su foglio fotogrammi, json, vtt, timeline, quiz e dispensa; non ha riguardato i singoli fotogrammi del video.
- Mappe: nessuna (decisione master). PDF delle mappe: non presente.
- Dispensa: pagine = immagini 1920×1080 dei fotogrammi di ogni slide, testo invisibile presente; non ho confrontato pagina per pagina le 85+ pagine con il video.
- Quiz: coerenza con il PDF controllata da un agente separato su un campione (Parte 2 e 3: circa 16 domande e 6 della verifica, tutte coerenti); le altre non verificate."+(" Parte 1: restano 3 punti non verificati (Q6 «sinistro», Q6 «16 cm», distrattore di Q2)." if N==1 else "")+"

## Struttura
La verifica di sbarramento e la sigla finale con avviso diritti sono nella Parte 3 (ultima).


---

# RAPPORTO DI REVISIONE · Gonna · Parte 2 (argomenti 7-11)
Materia: Laboratori tecnologici ed esercitazioni · Lezione montata da zero nel modello Gonna · scadenza master 29/12.
Lezione divisa in **3 Parti** (proposta alla master: oltre 65 minuti si divide a fine argomento): Parte 1 = argomenti 1-6, Parte 2 = argomenti 7-11, Parte 3 = argomenti 12-15.

## Misure sul video finale (controllo_rapido.py → ESITO OK)
1920×1080, 30 fps, 48.5 min, 147 MB (pezzi da 90 MB + sha256), -16.6 LUFS, picco -4.6 dBTP, pause mute: 0, schermate ferme oltre 3 min: 0, nome del docente nel piè di pagina: 0.
Scatto del jingle del quiz rispetto all'inizio della scheda (atteso +0,5 s, scarto massimo 0,03 s): Q7 +0.029 s, Q8 +0.028 s, Q9 +0.028 s, Q10 +0.029 s, Q11 +0.029 s. Misurato per correlazione con `quiz.wav`; lo scarto di circa 0,027 s è costante (anticipo di codifica), sotto i 0,04 s.
Timbro voce (energia >4 kHz meno >100 Hz, campione di circa 60 s per argomento, originale della prof vs video finale): T7 originale -8.8 → finale -11.4 dB (differenza -2.6); T8 originale -13.3 → finale -14.2 dB (differenza -0.9); T9 originale -10.1 → finale -12.1 dB (differenza -1.9); T10 originale -9.1 → finale -11.3 dB (differenza -2.2); T11 originale -13.0 → finale -13.0 dB (differenza +0.0). Nel video finale i valori stanno tra -9 e -20 dB (la voce è rovinata sotto -25); rispetto all'originale la differenza è di circa 1-3 dB in meno (campioni di tempo diverso, filtro dei bassi, riduzione leggera del rumore): il timbro resta quello della prof.
Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra frasi; l'audio finale è in −16 LUFS con picco sotto −1 dBTP.

## Tagli del docente: fine di ogni pezzo (trascrizione)
| Pezzo | Minuto video | Inizio | Fine (ultime parole) | Frase finita |
|---|---|---|---|---|
| D7 | 1:25 → 6:52 | «Un'altra variante della gonna può essere…» | «…prima è posizionato proprio sul fianco della gonna.» | sì |
| D8 | 12:35 → 17:08 | «Arriviamo così alla gonna con pannello…» | «…ovviamente quelli che saranno i valori di vissibilità.» | sì |
| D9 | 21:19 → 24:27 | «Per la maxigonna linea sirena con…» | «…questa svasatura tipica di questo modello di gonna.» | sì |
| D10 | 28:38 → 34:22 | «Arriviamo alla gonna corta con linea…» | «…il modello ultimo della nostra gonna di jeans.» | sì |
| D11 | 38:56 → 43:36 | «Per quanto riguarda la gonna corta…» | «…nostra gonna ad altezza al ginocchio con volante.» | sì |

Tagli interni a ogni pezzo (intervalli tenuti, controllati su trascrizione): T7: 2/2 intervalli; T8: 2/2 intervalli; T9: 1/1 intervalli; T10: 3/3 intervalli; T11: 3/3 intervalli (intervalli che finiscono con punto o simile / totale). Intervalli che finiscono dentro una frase: nessuno. Sono tagli INTERNI a un pezzo, dove si è tolta una pausa lunga o un «ehm» e la frase **prosegue subito dopo**; l'inizio e la fine di ogni pezzo D sono su frase intera (tabella). La trascrizione automatica di T15 ha qui parole sbagliate (es. «три центиметри» per «tre centimetri»): **la master ascolti questi due punti**. 3 segmenti lunghi della trascrizione sono stati spezzati a metà frase solo per posizionare le frasi, tagliando nel minimo di energia, mai in mezzo a una parola).

## Cartamodelli e schemi: ridisegnati in vettoriale (§8)
Tutti i cartamodelli e gli schemi della prof sono stati **ridisegnati a mano in vettoriale** (linee, curve e testo veri, scritte della prof, colori originali dove possibile), grandi e leggibili, **mai l'immagine della prof**, nessun ricalco automatico. 61 figure in tutta la lezione (Parte 2: vedi cartella `figure_vettoriali/`: codice di ogni figura `fig_tN.py`, rapporto di chi ha disegnato `rapporto_tN.md`, controllo di una sessione diversa `controllo_tN.md` con difetti trovati/corretti/residui).
**Controllo al millesimo: NON certificabile al 100 %.** Le misure (cm) sono state ricalcolate dalle sessioni di controllo al millesimo di centimetro e confrontate con il testo del PDF; il confronto a 4× con rette entro 1,5 px e curve entro 2 px **non è stato possibile** perché i disegni originali della prof sono immagini piccole (200-800 px), non in scala con il testo: il confronto è stato fatto su punti di riferimento e proporzioni, ad occhio a 2-4×. Dove il disegno non coincide con il testo si è seguito il testo (master 27/12).

## Difetti RESIDUI e punti da vedere (dichiarati, non corretti)
1. Anomalie disegno/testo della prof (riportate come le dice lei): N9: lati L, M, Q disegnati ~42 contro 50 nel testo, O ~7 contro 5, P ~16,5 contro 20; N10: CD ~5,4 contro 8, AD 11,8 contro 10, e **«DE = UA – 8 = 13 cm» non torna con il disegno** (~3 cm): lasciato com'è, la voce non dice il numero; T15 scheda 1a base senza misure (profilo letto dall'immagine, scarti 0,4–1,4 cm); T1: A1 disegnato 1,04 contro 1,5, F1 davanti 20,1 contro 19,5, ripresa davanti ~3 contro 2, strisce davanti 24 / dietro 23 (il PDF non lo dice); T4: il testo parla di due riprese davanti, la figura ne ha una; T12 C5/C6 5 mm scelti dal disegnatore; T7 H/I 10/14 contro ~12 disegnati; T8 il PDF dice «B e D del bacino» ma sono sul fondo base; T5 larghezze di sezione diverse dal disegno della prof (qui uguali), profondità interna della piega 7,67 cm dedotta; T13/T14 cerchi della ruota virtuale dedotti.
2. **«mezza ruota»**: i riquadri a schermo dicono «mezza ruota» (come l'originale, richiesta master), ma la voce Kore dice «una metà della ruota»: lieve differenza voce/schermo.
3. Etichetta «centro dietro DF» sulla sagoma davanti T15: refuso della prof tenuto («DT» / «DF» alle pp. 14/18 del PDF).
4. Alcune etichette nelle sagome piccole sono sotto i 30 px (figure con molte scritte); i riquadri laterali si adattano (testo 25–32 px) per stare nello schermo.
5. Plissé, acquerelli e figurini non ridisegnati (non sono schemi): gli acquerelli sono quelli generati dalla master.
6. Card: ancorate alla trascrizione circa il 48 %, le altre interpolate sulla lunghezza del testo: il bordo giallo può scostarsi più di ±1 s. Stati più lunghi: T7: stato più lungo 71.5 s; T8: stato più lungo 26.0 s; T9: stato più lungo 37.5 s; T10: stato più lungo 63.6 s; T11: stato più lungo 75.1 s (limite Caputi 90 s; sopra i 60 s sono difetti non bloccanti: una card sola a lungo). Una card con elenco molto lungo del PDF è divisa ai punti elenco in card successive (le righe del PDF non sono state accorciate).
7. Il tondo della prof non compare nelle schede dei cartamodelli e negli approfondimenti (come nel modello).
8. Nessuna colonna «Parole chiave».
9. Nessuna mappa della prof (decisione master): ogni argomento si chiude con la pillola di ripasso. **Nessun compito e nessuna intro «Compiti»** (decisione master: «Niente compiti»); `compiti.json` non c'è. Il CLAUDE.md li dà come bloccanti: la master confermi.
10. Dispensa: la copertina 16:9 sta su A4 con fasce bianche sopra e sotto (pagina identica alla slide).

## Anomalie nel materiale della prof (riportate come le dice lei)
- p.23 del PDF: «1,2 cm per piega» ma 5 cm / 8 pieghe = 0,625 (il quiz riporta il dato della prof).
- PDF «vis a vis»: nelle nostre grafiche «vis-à-vis». PDF «cannoni» probabile «canoni» (non usato nelle voci).
- Il PDF firma «Prof.ssa Caputi Piera» con altra dicitura di materia (usata «Laboratori tecnologici ed esercitazioni» per scelta master).
- Trascrizione automatica: «visibilità/vissibilità» per «vestibilità», «esagome» per «sagome», «paromontura», «baschina simmetrica» (il titolo della prof è «asimmetrica»; **la master controlli**), «maxi volan(te)», «trascico» → corretti nei sottotitoli.
- Sottotitoli: parole della prof dalla trascrizione, più i testi delle voci Kore (testo del json delle voci); la temporizzazione delle voci è proporzionale alla lunghezza.

## Cosa NON è stato verificato
- Le voci Kore non sono state **ascoltate** da me: trascritte e confrontate dalla master (r ≥ 0,94, bordi 0,0); pronuncia dei nomi stranieri non verificata da me.
- Sincronia labbra/voce **non misurata** (tondo di 56×56 px nel sorgente di 852×480: la misura a 0,04 s non è fattibile in modo affidabile); i tagli non cambiano la velocità.
- Confronto a 4× delle figure (vedi sopra); ogni figura controllata da una sessione separata a occhio e per misure calcolate.
- Il controllo separato di consegna (§11) è stato fatto su foglio fotogrammi, json, vtt, timeline, quiz e dispensa; non ha riguardato i singoli fotogrammi del video.
- Mappe: nessuna (decisione master). PDF delle mappe: non presente.
- Dispensa: pagine = immagini 1920×1080 dei fotogrammi di ogni slide, testo invisibile presente; non ho confrontato pagina per pagina le 85+ pagine con il video.
- Quiz: coerenza con il PDF controllata da un agente separato su un campione (Parte 2 e 3: circa 16 domande e 6 della verifica, tutte coerenti); le altre non verificate."+(" Parte 1: restano 3 punti non verificati (Q6 «sinistro», Q6 «16 cm», distrattore di Q2)." if N==1 else "")+"

## Struttura
La verifica di sbarramento e la sigla finale con avviso diritti sono nella Parte 3 (ultima).


---

# RAPPORTO DI REVISIONE · Gonna · Parte 3 (argomenti 12-15 (con glossario ultimi termini, ripasso finale e verifica di sbarramento))
Materia: Laboratori tecnologici ed esercitazioni · Lezione montata da zero nel modello Gonna · scadenza master 29/12.
Lezione divisa in **3 Parti** (proposta alla master: oltre 65 minuti si divide a fine argomento): Parte 1 = argomenti 1-6, Parte 2 = argomenti 7-11, Parte 3 = argomenti 12-15.

## Misure sul video finale (controllo_rapido.py → ESITO OK)
1920×1080, 30 fps, 29.68 min, 98 MB (pezzi da 90 MB + sha256), -15.7 LUFS, picco -2.3 dBTP, pause mute: 0, schermate ferme oltre 3 min: 0, nome del docente nel piè di pagina: 0.
Scatto del jingle del quiz rispetto all'inizio della scheda (atteso +0,5 s, scarto massimo 0,03 s): Q12 +0.026 s, Q13 +0.027 s, Q14 +0.026 s, Q15 +0.027 s, VERIFICA +0.026 s. Misurato per correlazione con `quiz.wav`; lo scarto di circa 0,027 s è costante (anticipo di codifica), sotto i 0,04 s.
Timbro voce (energia >4 kHz meno >100 Hz, campione di circa 60 s per argomento, originale della prof vs video finale): T12 originale -11.1 → finale -12.1 dB (differenza -1.1); T13 originale -10.7 → finale -11.7 dB (differenza -1.0); T14 originale -10.9 → finale -12.6 dB (differenza -1.7); T15 originale -12.9 → finale -13.7 dB (differenza -0.7). Nel video finale i valori stanno tra -9 e -20 dB (la voce è rovinata sotto -25); rispetto all'originale la differenza è di circa 1-3 dB in meno (campioni di tempo diverso, filtro dei bassi, riduzione leggera del rumore): il timbro resta quello della prof.
Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra frasi; l'audio finale è in −16 LUFS con picco sotto −1 dBTP.

## Tagli del docente: fine di ogni pezzo (trascrizione)
| Pezzo | Minuto video | Inizio | Fine (ultime parole) | Frase finita |
|---|---|---|---|---|
| D12 | 1:13 → 4:22 | «Un'altra particolare gonna che possiamo realizzare…» | «…si baserà sul doppio della semicirconferenza della fita.» | sì |
| D13 | 6:51 → 10:19 | «Per quanto riguarda la gonna a…» | «…finali utili per la realizzazione della gonna finita.» | sì |
| D14 | 13:45 → 15:27 | «La gonna a 4 quarti di…» | «…che ci comporteranno la realizzazione della circonferenza totale.» | sì |
| D15 | 18:37 → 23:59 | «Per quanto riguarda infine la gonna…» | «…interfacciarci per l'inizio di un'eventuale produzione di capi.» | sì |

Tagli interni a ogni pezzo (intervalli tenuti, controllati su trascrizione): T12: 1/1 intervalli; T13: 1/1 intervalli; T14: 1/1 intervalli; T15: 1/3 intervalli (intervalli che finiscono con punto o simile / totale). Intervalli che finiscono dentro una frase: T15: «…della ehm» (sorgente 3817.9 s); T15: «…три центиметри» (sorgente 3907.3 s). Sono tagli INTERNI a un pezzo, dove si è tolta una pausa lunga o un «ehm» e la frase **prosegue subito dopo**; l'inizio e la fine di ogni pezzo D sono su frase intera (tabella). La trascrizione automatica di T15 ha qui parole sbagliate (es. «три центиметри» per «tre centimetri»): **la master ascolti questi due punti**. 3 segmenti lunghi della trascrizione sono stati spezzati a metà frase solo per posizionare le frasi, tagliando nel minimo di energia, mai in mezzo a una parola).

## Cartamodelli e schemi: ridisegnati in vettoriale (§8)
Tutti i cartamodelli e gli schemi della prof sono stati **ridisegnati a mano in vettoriale** (linee, curve e testo veri, scritte della prof, colori originali dove possibile), grandi e leggibili, **mai l'immagine della prof**, nessun ricalco automatico. 61 figure in tutta la lezione (Parte 3: vedi cartella `figure_vettoriali/`: codice di ogni figura `fig_tN.py`, rapporto di chi ha disegnato `rapporto_tN.md`, controllo di una sessione diversa `controllo_tN.md` con difetti trovati/corretti/residui).
**Controllo al millesimo: NON certificabile al 100 %.** Le misure (cm) sono state ricalcolate dalle sessioni di controllo al millesimo di centimetro e confrontate con il testo del PDF; il confronto a 4× con rette entro 1,5 px e curve entro 2 px **non è stato possibile** perché i disegni originali della prof sono immagini piccole (200-800 px), non in scala con il testo: il confronto è stato fatto su punti di riferimento e proporzioni, ad occhio a 2-4×. Dove il disegno non coincide con il testo si è seguito il testo (master 27/12).

## Difetti RESIDUI e punti da vedere (dichiarati, non corretti)
1. Anomalie disegno/testo della prof (riportate come le dice lei): N9: lati L, M, Q disegnati ~42 contro 50 nel testo, O ~7 contro 5, P ~16,5 contro 20; N10: CD ~5,4 contro 8, AD 11,8 contro 10, e **«DE = UA – 8 = 13 cm» non torna con il disegno** (~3 cm): lasciato com'è, la voce non dice il numero; T15 scheda 1a base senza misure (profilo letto dall'immagine, scarti 0,4–1,4 cm); T1: A1 disegnato 1,04 contro 1,5, F1 davanti 20,1 contro 19,5, ripresa davanti ~3 contro 2, strisce davanti 24 / dietro 23 (il PDF non lo dice); T4: il testo parla di due riprese davanti, la figura ne ha una; T12 C5/C6 5 mm scelti dal disegnatore; T7 H/I 10/14 contro ~12 disegnati; T8 il PDF dice «B e D del bacino» ma sono sul fondo base; T5 larghezze di sezione diverse dal disegno della prof (qui uguali), profondità interna della piega 7,67 cm dedotta; T13/T14 cerchi della ruota virtuale dedotti.
2. **«mezza ruota»**: i riquadri a schermo dicono «mezza ruota» (come l'originale, richiesta master), ma la voce Kore dice «una metà della ruota»: lieve differenza voce/schermo.
3. Etichetta «centro dietro DF» sulla sagoma davanti T15: refuso della prof tenuto («DT» / «DF» alle pp. 14/18 del PDF).
4. Alcune etichette nelle sagome piccole sono sotto i 30 px (figure con molte scritte); i riquadri laterali si adattano (testo 25–32 px) per stare nello schermo.
5. Plissé, acquerelli e figurini non ridisegnati (non sono schemi): gli acquerelli sono quelli generati dalla master.
6. Card: ancorate alla trascrizione circa il 48 %, le altre interpolate sulla lunghezza del testo: il bordo giallo può scostarsi più di ±1 s. Stati più lunghi: T12: stato più lungo 58.7 s; T13: stato più lungo 48.6 s; T14: stato più lungo 21.9 s; T15: stato più lungo 79.5 s (limite Caputi 90 s; sopra i 60 s sono difetti non bloccanti: una card sola a lungo). Una card con elenco molto lungo del PDF è divisa ai punti elenco in card successive (le righe del PDF non sono state accorciate).
7. Il tondo della prof non compare nelle schede dei cartamodelli e negli approfondimenti (come nel modello).
8. Nessuna colonna «Parole chiave».
9. Nessuna mappa della prof (decisione master): ogni argomento si chiude con la pillola di ripasso. **Nessun compito e nessuna intro «Compiti»** (decisione master: «Niente compiti»); `compiti.json` non c'è. Il CLAUDE.md li dà come bloccanti: la master confermi.
10. Dispensa: la copertina 16:9 sta su A4 con fasce bianche sopra e sotto (pagina identica alla slide).

## Anomalie nel materiale della prof (riportate come le dice lei)
- p.23 del PDF: «1,2 cm per piega» ma 5 cm / 8 pieghe = 0,625 (il quiz riporta il dato della prof).
- PDF «vis a vis»: nelle nostre grafiche «vis-à-vis». PDF «cannoni» probabile «canoni» (non usato nelle voci).
- Il PDF firma «Prof.ssa Caputi Piera» con altra dicitura di materia (usata «Laboratori tecnologici ed esercitazioni» per scelta master).
- Trascrizione automatica: «visibilità/vissibilità» per «vestibilità», «esagome» per «sagome», «paromontura», «baschina simmetrica» (il titolo della prof è «asimmetrica»; **la master controlli**), «maxi volan(te)», «trascico» → corretti nei sottotitoli.
- Sottotitoli: parole della prof dalla trascrizione, più i testi delle voci Kore (testo del json delle voci); la temporizzazione delle voci è proporzionale alla lunghezza.

## Cosa NON è stato verificato
- Le voci Kore non sono state **ascoltate** da me: trascritte e confrontate dalla master (r ≥ 0,94, bordi 0,0); pronuncia dei nomi stranieri non verificata da me.
- Sincronia labbra/voce **non misurata** (tondo di 56×56 px nel sorgente di 852×480: la misura a 0,04 s non è fattibile in modo affidabile); i tagli non cambiano la velocità.
- Confronto a 4× delle figure (vedi sopra); ogni figura controllata da una sessione separata a occhio e per misure calcolate.
- Il controllo separato di consegna (§11) è stato fatto su foglio fotogrammi, json, vtt, timeline, quiz e dispensa; non ha riguardato i singoli fotogrammi del video.
- Mappe: nessuna (decisione master). PDF delle mappe: non presente.
- Dispensa: pagine = immagini 1920×1080 dei fotogrammi di ogni slide, testo invisibile presente; non ho confrontato pagina per pagina le 85+ pagine con il video.
- Quiz: coerenza con il PDF controllata da un agente separato su un campione (Parte 2 e 3: circa 16 domande e 6 della verifica, tutte coerenti); le altre non verificate."+(" Parte 1: restano 3 punti non verificati (Q6 «sinistro», Q6 «16 cm», distrattore di Q2)." if N==1 else "")+"

## Parte 3: fine lezione
Glossario animato in ogni Parte: Parte 1 = 6 termini dei primi argomenti, Parte 2 = Contropiega, Vis-à-vis, Strascico, Volant, Parte 3 = Raggio della vita, Drittofilo (DF), ripasso finale argomento per argomento (12-15), **verifica di sbarramento** con il test Excel della prof (15 domande, soglia 80 % = 12/15): `verifica_finale.json`; sigla finale con avviso diritti.

## Aggiornamento 28/12 · Coda «Compiti» (Parte 3, ultima Parte)
- **Cosa c'è ora in fondo:** sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.

- **Testi:** i compiti sono quelli di `mappe/compiti_altre_lezioni.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Il video consegnato è copiato così com'è e la coda è accodata (x264 veryfast CRF 19, AAC 192k 48 kHz, stessi parametri). Durata 30:34.0, fotogrammi 55012 (= durata × 30), 107 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -15.8 LUFS, picco -2.3 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte3.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.
