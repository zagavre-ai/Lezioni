# Esiti · Controllo finale A · Mazzotti (28/12/2026)

Aggiornato: 28/12 17:39 UTC · lezioni controllate: 93 · PRONTE 6 · MIGLIORIE 65 · BLOCCANTI 22

## Cosa ho verificato e cosa no
**Come ho controllato.** Ogni Parte è stata guardata sul video caricato su Vimeo (quello che vedono gli alunni, `CFG.vimeo` della pagina su `gh-pages`), in versione 720p (non il file 1080p del ramo `revisione`). Quindi il peso del file e i 1080p **non** sono stati misurati; i px delle scritte sono letti dal 720p.

**Verificato su tutte le Parti** (quando manca, lo dice la riga della lezione):
- Pagina: durata del video Vimeo uguale a `CFG.dur` (tolleranza 2 s); presenza delle soste Q/VF; ultima Parte con VF e compiti (`CT.ap`).
- Fotogrammi a `stop.t` e `stop.t + 2` per ogni sosta: scheda quiz/verifica giusta.
- `controllo_rapido.py` (versione del kit, con OCR): volume LUFS, picco, pause mute oltre 2,5 s, nome del docente nel piè di pagina, schede con fasce, schermate identiche oltre 3 min.
- Struttura ricostruita dalle schede scure (OCR del titolo), schede bianche, tratti fermi.
- Foglio di 24 fotogrammi + inizio/coda del video, guardati da un agente: sovrapposizioni, riquadro del docente, fondo bianco, piè di pagina, sigla finale, intro «Compiti».

**NON verificato** (non si vede dai fotogrammi o richiede ore di trascrizione per ogni Parte):
- tagli a metà frase del docente ai punti di giunzione (nessuna trascrizione fatta);
- prime e ultime parole delle voci Kore, nomi stranieri pronunciati bene, nome del docente **detto** dalla voce;
- sincrono labbra e voce; timbro della voce (−9/−20 dB);
- sottotitoli (da istruzione);
- lezioni sul ramo `revisione-<tag>`: non ho confrontato il file del ramo con quello su Vimeo, solo la durata di Vimeo con la pagina;
- le **risposte** dei quiz sono controllate solo sui fotogrammi delle schede quiz alle soste, non su tutto il video;
- mappe «costruite ramo per ramo» solo dove i fotogrammi campione lo mostrano.


---

RIGA: Letteratura V · Lez. 1 · L'età del Naturalismo e del Decadentismo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:15–59:10] MIGLIORIA · nome del docente nel piè di pagina («LETTERATURA ITALIANA V · Prof. Giorgio Mazzotti», 225 fotogrammi, controllo rapido: ERRORI)
- [P1 59:10] MIGLIORIA · nel video c'è solo l'intro «I compiti della lezione» (card di ~3 s con «Rispondi alle domande sulla lezione»); il video finisce subito dopo e i compiti (4 nella pagina) non si vedono né si leggono nel finale
- [P1 58:57] MIGLIORIA · scheda finale intitolata «Grazie per l'attenzione» (CLAUDE.md §11 la vieta come chiusura muta; qui l'audio c'è, nessuna pausa muta, quindi solo titolo non conforme)
- [P1 43:10] MIGLIORIA · la mappa del docente ha come titolo «MAPPA DEL PROFESSORE» (etichetta) e non la domanda del docente; titolo interno «Charles Baudelaire 1821-1867»
VERIFICATO: durata video = pagina (3552,79 vs 3552,74); LUFS −16,4, picco −1,3 dBTP, nessuna pausa muta, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min; 7 soste (Q1–Q6 + VF) tutte sulla scheda blu «QUIZ» col titolo dell'argomento giusto e VF su «Verifica finale» (10 domande, 80%); nessuna risposta/spunta sulle schede; copertina col titolo esatto e argomenti, riquadro del docente assente nell'intro animata e presente quando parla; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco, schede blu scuro a tutto schermo; card ≤3 per slide, bordo giallo; mappa con legenda BES in alto a destra; ripasso finale per argomento, glossario (visto in dissolvenza), sigla finale con avviso diritti, intro Compiti; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase del docente, sincrono labiale, timbro, qualità e pronuncia voci Kore, nome del docente detto dalla voce, esistenza di approfondimento animato e pillola per ogni argomento (il foglio ne campiona solo alcuni), sincronia card/frase, leggibilità precisa dei testi della mappa a 720p, glossario non visto per intero.

---

RIGA: Letteratura V · Lez. 2 · La Scapigliatura · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:45–55:37] MIGLIORIA · nome del docente nel piè di pagina («LETTERATURA ITALIANA V · Prof. Giorgio Mazzotti», 207 fotogrammi)
- [P1 55:14–55:39] MIGLIORIA · manca la sigla finale con l'avviso dei diritti: dopo «Fine della lezione» → «Verifica finale» → «Compiti» il video finisce sulla scheda Compiti (nessun fotogramma della sigla nella coda); l'intro Compiti c'è ma i compiti (4 nella pagina) non si vedono né si leggono nel video
- [P1 55:14] MIGLIORIA · scheda «Fine della lezione» con «Grazie per l'attenzione, e buono studio.» (c'è audio, nessuna pausa muta: solo il testo è fuori modello)
- [P1 52:10] MIGLIORIA · la mappa («mappa 2 di 2») non ha la domanda del docente come titolo in alto: la domanda «Che cos'è la Scapigliatura italiana?» compare solo nel piè di pagina; la mappa 1 di 2 non è nei fotogrammi campionati
- [P1 28:59 e 33:37] MIGLIORIA (da valutare) · la stessa pagina (Pagina 37, «La poesia, che risale al 1864…») ricompare due volte a distanza di 5 minuti, con la Pagina 41 in mezzo: possibile «già visto»
VERIFICATO: durata video = pagina (3339,45 vs 3339,40); LUFS −15,2 (nel limite −16±1), picco −1,2; nessuna pausa muta, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min; 8 soste (Q1–Q7 + VF) tutte sulla scheda QUIZ col titolo dell'argomento giusto, VF su «Verifica finale»; nessuna risposta sulle schede; copertina «La Scapigliatura» con argomenti, riquadro docente assente nell'intro animata e presente poi; riquadro 4:3 + fascia gialla, viso centrato; fondo bianco, schede blu scuro a tutto schermo; max 3 card per slide con bordo giallo; ripassi in blu scuro; mappa con legenda BES in alto a destra, scritte ≈34 px a 1080p (misurate sul ritaglio), colori BES; ripasso finale per argomento; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (qualità/pronuncia/nome del docente), glossario (nessuna scheda glossario identificata in struttura.json né nei fotogrammi: non posso dire se manca o non è campionato), mappa 1 di 2, sincronia card/frase, pillole e approfondimenti di tutti gli argomenti.

---

RIGA: Letteratura V · Lez. 3 · Giosuè Carducci · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 2:00–64:17] MIGLIORIA · nome del docente nel piè di pagina («LETTERATURA ITALIANA V · Prof. Giorgio Mazzotti», 221 fotogrammi)
- [P1 17:51–28:51] MIGLIORIA (da valutare) · le stesse due card («L'evoluzione politica» / «L'anticlericalismo e la ragione») restano sullo schermo, uguali salvo l'evidenziazione delle parole, in 4 slide successive (Pagine 11, 13, 15, 17) per circa 8–11 minuti, con in mezzo solo l'approfondimento delle 26:06: schermata praticamente uguale oltre 3 minuti
- [P1 0:45] MIGLIORIA · nell'introduzione animata, a 0:45 compare in dissolvenza la fascia gialla «Giorgio Mazzotti» (senza la foto) nell'angolo in basso a destra: riquadro vuoto prima che il docente parli; a 1:30 il riquadro è completo
- [P1 61:50] MIGLIORIA · la mappa ha come titolo l'etichetta «MAPPA DEL PROFESSORE» e non la domanda del docente; legenda in alto a destra molto piccola (~9 px a 720p); la mappa è nei fotogrammi solo a metà costruzione
- [P1 42:36, 45:21] MIGLIORIA · card-pagina del commento a «Pianto antico» con molto testo (quasi un muro di testo, riproduzione della pagina del docente)
VERIFICATO: durata video = pagina (3957,91 vs 3957,87); LUFS −16,6, picco −1,6; nessuna pausa muta, nessuna scheda con fasce; 5 soste (Q1–Q4 + VF) tutte sulla scheda QUIZ col titolo giusto, VF su «Verifica finale»; nessuna risposta sulle schede; copertina «Giosuè Carducci» con argomenti; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco, schede e ripassi in blu scuro a tutto schermo; max 3 card per slide con bordo giallo; approfondimento «Perché Carducci è il poeta ufficiale»; ripasso per argomento («Schema di ripasso»); mappa con colori BES, scritte grandi; ripasso finale 4 argomenti; sigla finale con avviso dei diritti; Compiti con 4 compiti scritti sullo schermo uno alla volta con bordo giallo e riga finale «Svolgi i compiti qui sotto e premi Consegna…»; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (lettura dei compiti, pronuncia, nome del docente detto), sincronia card/frase, mappa completa (vista a metà costruzione), glossario (nessuna scheda glossario identificata nei fotogrammi né in struttura.json: non posso dire se manca), approfondimenti degli altri argomenti.

---

RIGA: Letteratura V · Lez. 4 · Naturalismo e Verismo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 38:27] MIGLIORIA (lieve, da valutare) · la mappa del docente («Il Verismo») ha in alto l'etichetta «MAPPA DEL PROFESSORE» al posto della domanda del docente come titolo; la legenda BES è in alto a destra ma piccola; il riquadro paglierino «Concetto di immobilismo sociale (Verga)» appare con testo molto chiaro (forse fotogramma durante la dissolvenza)
VERIFICATO: controllo rapido ESITO OK (LUFS −16,7, picco −2,1, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda con fasce); durata video = pagina (2993,26 vs 2993,20); 5 soste (Q1–Q4 + VF): quiz sulla scheda blu «QUIZ» col titolo giusto, VF sulla scheda «Verifica finale · Naturalismo e Verismo» (10 domande, 80%); nessuna risposta sulle schede; copertina «Naturalismo e Verismo» con argomenti, riquadro docente assente a 0:45 e presente a 1:30; 4:3 con fascia gialla, viso centrato; fondo bianco, schede blu scuro a tutto schermo; max 3 card per slide con bordo giallo; approfondimenti animati per gli argomenti 1, 2, 3; ripassi per argomento; glossario («Le parole chiave»); ripasso finale; sigla finale con avviso dei diritti; Compiti: 4 compiti uno alla volta con bordo giallo + riga «Svolgi i compiti qui sotto e premi Consegna»; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (lettura compiti, pronuncia di nomi francesi come Émile Zola/Rougon-Macquart, nome del docente detto), sincronia card/frase, approfondimento dell'argomento 4 (non nei fotogrammi campionati), glossario completo (visto in dissolvenza), mappa completa.

---

RIGA: Letteratura V · Lez. 5 · Giovanni Verga · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 21:00, 23:29, 25:57, 40:47, 43:15, 45:44, 48:12, 50:40, 53:09] BLOCCANTE · le pagine antologiche del docente (T3 Rosso Malpelo, T5, T8, T12, T9 La roba, T10 Libertà) sono mostrate come immagine di pagina intera dentro una sola card: il testo in corpo piccolo misura, sull'ingrandimento del foglio, circa 12–17 px a 720p (≈18–25 px a 1080p, sotto i 28–30 px richiesti), le note a piè di pagina e le note laterali circa 8–9 px a 720p, praticamente illeggibili; la regola dice che se il testo non entra la slide si divide. Sul fotogramma 21:00 (Pagina 17) l'ultima riga della pagina è tagliata dal bordo della card
- [P1 28:25, 33:22] MIGLIORIA · le schede «Schema di ripasso» (La svolta verso il Verismo; Il «ciclo dei Vinti») sono bianche: solo la scheda-titolo di 5 s è in blu scuro, il contenuto del ripasso è su fondo bianco con il riquadro del docente assente
- [P1 59:04–59:19] MIGLIORIA · nel finale dopo la Verifica finale ci sono solo la scheda «Compiti» (intro «Svolgi gli esercizi della lezione e consegnali») e il video termina: non si vedono né si leggono i compiti (4 nella pagina) e non c'è la sigla finale con l'avviso dei diritti
- [P1 55:37] MIGLIORIA (lieve) · mappa molto compressa: riquadri a contatto uno con l'altro in colonna, frecce tra i riquadri quasi invisibili (monconi), il riquadro in basso quasi a contatto con il piè di pagina; legenda molto piccola; titolo in alto «MAPPA DEL PROFESSORE» e non la domanda del docente
VERIFICATO: controllo rapido OK (LUFS −16,4, picco −1,4, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda con fasce); durata video = pagina (3559,91 vs 3559,87); 6 soste (Q1–Q5 + VF) tutte sulla scheda QUIZ col titolo giusto e VF su «Verifica finale»; nessuna risposta sulle schede; copertina «Giovanni Verga» con argomenti; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco, schede blu scuro a tutto schermo; max 3 card per slide con bordo giallo; «Parole chiave» sotto le card, non sotto il docente; mappa BES con legenda; glossario («Le parole chiave della lezione», tabella); ripasso finale per argomento; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (pronuncia, nome del docente detto), sincronia card/frase, approfondimenti animati e pillola dell'argomento 1 (non nei fotogrammi campionati: tra 1:14 e 10:37 si vedono solo slide con il docente), mappa completa (vista a metà costruzione), eventuale intro del docente oltre 3 minuti.

---

RIGA: Letteratura V · Lez. 6 · Decadentismo e Simbolismo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 1:00–49:59] MIGLIORIA · nome del docente nel piè di pagina («LETTERATURA ITALIANA V · Prof. Giorgio Mazzotti», 124 fotogrammi)
- [P1 50:12–50:14] MIGLIORIA · il video finisce 2 s dopo l'intro «Compiti» («Quattro domande aperte sulla lezione. RISPONDI E PREMI «CONSEGNA»»): i compiti (4 nella pagina) non si vedono né si leggono nel video
- [P1 50:06] MIGLIORIA (da verificare) · la sigla finale «GRAZIE PER L'ATTENZIONE» nel fotogramma a 50:06 non mostra l'avviso dei diritti (nelle altre lezioni c'è sotto la sigla) e dopo 6 s si è già all'intro Compiti: l'avviso potrebbe mancare o essere troppo breve
- [P1 13:36] MIGLIORIA (lieve) · pagina del docente con il testo francese di «Languore» in corpo molto piccolo (≈20 px a 1080p), poco leggibile; la traduzione a 15:41 è invece leggibile
- [P1 47:32] MIGLIORIA (da valutare) · la mappa («MAPPA CONCETTUALE») compare subito dopo il Quiz 5 e nei fotogrammi campionati si vede solo in dissolvenza: struttura e leggibilità non verificabili
VERIFICATO: durata video = pagina (3014,08 vs 3014,03); LUFS −16,6, picco −1,1, nessuna pausa muta, nessuna scheda con fasce; 6 soste (Q1–Q5 + VF) tutte sulla scheda QUIZ col titolo giusto, VF su «Verifica finale» (10 domande, 80%); nessuna risposta sulle schede; copertina «Decadentismo e Simbolismo» con i 5 argomenti, riquadro assente a 0:45 e presente a 1:30; 4:3 con fascia gialla, viso centrato; fondo bianco, schede blu scuro a tutto schermo; max 3 card per slide con bordo giallo; approfondimenti animati (senza docente) per più argomenti; schede «In sintesi» per ogni argomento; glossario («Le parole chiave», 3+3 voci); ripasso finale «I cinque argomenti»; nessun numero di lezione; nomi stranieri (Verlaine, Rimbaud, Mallarmé, Corbière, Huysmans) scritti correttamente.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (pronuncia dei nomi e dei versi francesi, nome del docente detto), sincronia card/frase, mappa, immagine di Rimbaud (ritratto fotografico/ritratto: provenienza e risoluzione non verificabili dal fotogramma).

---

RIGA: Letteratura V · Lez. 7 · Il romanzo nell'Europa e nell'Italia del Decadentismo · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 50:09–51:22] BLOCCANTE · pausa muta di 73,2 s (controllo rapido: ERRORI) per tutta la sezione «Compiti del docente»: i 4 compiti + «Consegna» scorrono sullo schermo (bordo giallo, 50:12–51:20) ma senza voce Kore e senza audio, fino alla fine del video: compiti non letti, scheda muta oltre 5 s
- [P1 49:57–50:12] MIGLIORIA · manca la sigla finale con l'avviso dei diritti: l'avviso compare solo come testo sbiadito in basso sulla scheda «Verifica finale» (49:59) e non c'è l'intro «Compiti» di ~3,5 s con jingle, si passa direttamente a «Compiti del docente (1/2)»
- [P1 7:29, 18:11, 28:53, 31:02, 35:19, 46:01] MIGLIORIA · schede bianche senza docente con una sola card (o nessuna, a 31:02: solo titolo «Il tema del doppio nel Ritratto di Dorian Gray (1/2)» e schermo vuoto) e grande vuoto sotto; titoli con contatori «(1/3)», «(2/4)» tra parentesi
- [P1 0:20–1:04] MIGLIORIA (lieve) · titolo della copertina in tutto maiuscolo («IL ROMANZO NELL'EUROPA E NELL'ITALIA DEL DECADENTISMO»); il controllo rapido riconosce 7 parole su 8 del titolo esatto: da confrontare con il titolo della pagina
VERIFICATO: durata video = pagina (3082,58 vs 3082,67); LUFS −16,1, picco −1,2, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min; 5 soste (Q1–Q4 + VF) tutte sulla scheda QUIZ col titolo giusto e VF su «Verifica finale» (10 domande, 80%); nessuna risposta sulle schede; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco, ripassi («Ripasso: …») e glossario (1/3…) in blu scuro a tutto schermo; max 3 card per slide con bordo giallo; ripasso finale per argomento; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (pronuncia di nomi inglesi/francesi: Oscar Wilde, Huysmans, Des Esseintes, Dorian Gray; nome del docente detto), sincronia card/frase, mappe (nessuna mappa nei fotogrammi campionati: non so se il docente ne ha fatte), approfondimento animato per ogni argomento, comparsa del riquadro del docente nell'intro (a 0:45 il riquadro è già presente: da confrontare con l'inizio del parlato).

---

RIGA: Letteratura V · Lez. 8 · Gabriele d'Annunzio (Parte 1 e Parte 2) · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P1 4:03–9:30] MIGLIORIA · la stessa slide (Pagina 4, «L'esteta e la vita come opera d'arte», card 1 evidenziata) resta identica per oltre 5 minuti (fotogrammi a 4:03, 5:40, 7:18, 8:55 tutti Pagina 4): schermata uguale oltre 3 minuti, una sola card accesa oltre 60 s; lo stesso a 18:39–22:30 (Pagina 9, ~4 min) e, più lieve, a 26:46–28:23 (Pagina 16)
- [P1 13:47] MIGLIORIA (lieve) · la fotografia di d'Annunzio (con didascalia minuscola) è piccola, in un angolo di una card quasi vuota
- [P1 0:48–38:07] MIGLIORIA (da verificare) · nei 20 fotogrammi campionati e in struttura.json non si individua nessun approfondimento animato (40–60 s con voce Kore) per i due argomenti della Parte 1 (solo slide con il docente, schede «Ripasso con voce» e Quiz): può essere sfuggito al campionamento
- [P2 15:11, 16:37, 18:04, 20:58, 22:25, 23:51] BLOCCANTE · pagine antologiche del docente (T6 La sera fiesolana, T7 La pioggia nel pineto) mostrate come immagine di pagina intera nella card: testo in corpo piccolissimo (≈10–14 px a 720p, ≈15–21 px a 1080p, note laterali e QR code illeggibili; a 15:11 e 20:58 la pagina è praticamente illeggibile) contro il minimo di 28–30 px; la regola dice di dividere la slide
- [P2 30:22–34:00] MIGLIORIA (da confrontare con l'originale) · la mappa del docente è presentata come tre mappe («MAPPA 1 DI 3», «2 DI 3», «3 DI 3») che ripetono il riquadro centrale «GABRIELE D'ANNUNZIO 1863-1938»: se il docente aveva una mappa unica la regola dice che resta unica; a 33:32 la mappa 3 è spostata a sinistra, quasi a contatto con il bordo; la legenda è molto piccola; titolo in alto «MAPPA · N DI 3» e non la domanda del docente
- [P2 34:17] MIGLIORIA (lieve) · fotogramma quasi bianco con testi sovrapposti (dissolvenza da «Verifica finale» a «Fine della lezione»): possibile lampo chiaro tra due schede blu scuro
- [P2 34:27–34:42] MIGLIORIA · dopo la sigla «GRAZIE PER L'ATTENZIONE» (avviso dei diritti non visibile nel fotogramma) il video finisce con le schede «Compiti» («Le consegne di questa lezione», «Rispondi e premi Consegna»): i 4 compiti della pagina non si vedono né si leggono nel video
VERIFICATO: P1: durata = pagina (2336,66 vs 2336,60); LUFS −16,5, picco −3,0, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min per il controllo rapido; 2 soste (Q1, Q2) tutte sulla scheda QUIZ col titolo giusto; copertina «Gabriele d'Annunzio» con i 5 argomenti, riquadro assente a 0:48 e presente a 2:26; Parte 1 chiusa con sigla «Grazie per l'attenzione»; compiti 0 (corretto per Parte non finale). P2: durata = pagina (2082,71 vs 2082,73); LUFS −16,8, picco −3,0, nessuna pausa muta, nessun nome docente nel piè di pagina; spiegone della Parte 1 dopo la sigla (ripasso 01 e 02 con voce, 0:30–2:30); 4 soste (Q3, Q4, Q5, VF) sulla scheda QUIZ giusta e VF su «Verifica finale»; glossario, ripasso finale (I cinque argomenti), mappe con legenda BES; fondo bianco, schede blu scuro a tutto schermo, max 3 card per slide con bordo giallo; riquadro 4:3 con fascia gialla, viso centrato; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (pronuncia di nomi/titoli come «Laudi», «Alcyone», «Il fuoco», nome del docente detto), sincronia card/frase, approfondimenti animati, mappe complete (viste in costruzione), risoluzione della fotografia di d'Annunzio.

---

RIGA: Letteratura V · Lez. 9 · Giovanni Pascoli (Parte 1 e Parte 2) · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P1 51:07 (6,2 s), 51:36 (5,9 s)] BLOCCANTE · due pause mute oltre 5 s sulle mappe del docente (mappa 1 e 2 di 3 ferme senza voce); altre 4,9 s a 52:08 (mappa 3), 4,0 s a 50:11 e 3,7 s a 53:22 (MIGLIORIA, 2,5–5 s)
- [P1 17:42, 23:01, 23:05, 42:55] MIGLIORIA · pause mute di 2,6–2,9 s sulle schede QUIZ / titolo argomento (controllo rapido)
- [P1 53:22] BLOCCANTE (da verificare) · dopo «Fine della prima parte» compare una scheda «Verifica finale» («Rispondi alle domande: per continuare serve almeno l'80%») nella Parte 1, ma non c'è nessuna sosta di verifica (soste solo Q1–Q4) e la tappa non è in elenco: la verifica sbarramento va alla fine dell'ultima Parte; qui è una scheda senza test, seguita dalla sigla finale (53:28)
- [P1 23:24, 25:38, 27:52, 30:06, 32:19, 14:29–16:43, 39:01–41:14, 47:56, 52:20] BLOCCANTE · testo troppo piccolo: nelle slide a 3 card («La visione del mondo e Il fanciullino», «I simboli e la poesia «pura»») il corpo misura ≈14–15 px a 720p (≈21–22 px a 1080p, misurato sul ritaglio a 23:24) contro il minimo di 30 px a 1080p, con molto spazio bianco inutilizzato sotto; simile nella pagina antologica T2 a 32:19 (≈16 px a 720p) e, più lieve, nelle card degli approfondimenti e nella tabella del glossario
- [P1 0:44] MIGLIORIA (da valutare) · ordine dell'apertura: la scheda «ARGOMENTO 1 · La vita di Giovanni Pascoli» compare a 0:44, poi si torna alla copertina con il docente (1:06–3:07) e solo a 3:20 «Gli argomenti di oggi»: il titolo dell'argomento precede l'introduzione del docente
- [P1 51:08–52:09] MIGLIORIA (da confrontare con l'originale) · la mappa del docente è divisa in tre mappe (La vita / La poetica / Le opere) che ripetono il riquadro centrale «Giovanni Pascoli · 1855–1912»: se il docente aveva una mappa unica, deve restare unica; titolo «MAPPA DEL PROFESSORE» e non la domanda; legenda molto piccola
- [P1 21:10] MIGLIORIA (lieve, probabile dissolvenza) · titolo doppio sovrapposto («La personalità e la teoria del «nido»» / «Pascoli e le sorelle») con una fotografia sbiadita sopra le card
- [P2 1145–3272 s: 19:05, 33:09, 48:02, 53:55 circa; visibile a 54:14] BLOCCANTE · le quattro schede «Ripasso» (pillole) degli argomenti della Parte 2 portano il contenuto degli argomenti della Parte 1 e un'intestazione numerata sbagliata: struttura.json riporta «-3- X AGOSTO | Ripasso - La vita di Giovanni Pascoli», «-2 - L'ASSIUOLO E TEMPORALE | Ripasso - La teoria del «nido»», «-1- NOVEMBRE, IL LAMPO E IL GELSOMINO NOTTURNO | Ripasso - La poetica del fanciullino», «00 - POEMETTI E LE ULTIME RACCOLTE | Ripasso - Myricae e i Canti di Castelvecchio»; confermato a 54:14 (intestazione «00 · I POEMETTI E LE ULTIME RACCOLTE», titolo «Ripasso · Myricae e i Canti di Castelvecchio»): ripasso di un altro argomento
- [P2 3:44 (6,2 s), 4:14 (5,9 s), 4:45 (5,7 s)] BLOCCANTE · tre pause mute oltre 5 s sulle mappe dello spiegone (mappa 1, 2, 3 ferme senza voce)
- [P2 40:46] BLOCCANTE · pagina antologica «Il gelsomino notturno» a due colonne con testo ≈12–13 px a 720p, illeggibile; (a 5:49 la pagina di «X Agosto» è ≈18 px, al limite)
- [P2 0:26, 19:35, 33:39, 48:37, 48:41, 54:25, 55:37, 55:46, 55:50] MIGLIORIA · pause mute tra 2,7 e 4,5 s (schede quiz, «Verifica finale», «Ora tocca a te», «Compiti»)
- [P2 55:37–55:54] MIGLIORIA · manca la sigla finale con avviso dei diritti: dopo «Verifica finale» → «Ora tocca a te» → «Compiti» («Svolgi gli esercizi della lezione e consegnali») il video termina; i 4 compiti della pagina non si vedono né si leggono nel video (Parte 1 invece chiude con sigla)
- [P2 3:29–4:46] MIGLIORIA (da confrontare con l'originale) · come in Parte 1 la mappa del docente è presentata in tre mappe separate con il riquadro centrale ripetuto
VERIFICATO: P1: durata = pagina (3210,79 vs 3210,73); LUFS −16,4, picco −1,7, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min; 4 soste (Q1–Q4) sulla scheda QUIZ col titolo giusto; copertina «GIOVANNI PASCOLI · PARTE 1»; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco, schede blu scuro a tutto schermo; max 3 card; glossario; ripasso finale «Ricapitoliamo la Parte 1»; sigla finale con avviso dei diritti; compiti 0 (corretto per Parte non finale). P2: durata = pagina (3354,79 vs 3354,73); LUFS −16,0, picco −1,5; spiegone «Ripasso della Parte 1» dopo la sigla, argomento per argomento con le mappe; 5 soste (Q1–Q4 + VF) sulla scheda QUIZ giusta e VF su «Verifica finale»; glossario, ripasso finale «Ricapitoliamo la Parte 2»; nessun numero di lezione (le diciture «Parte 1/2» sono nel titolo della pagina).
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (pronuncia di Myricae, Canti di Castelvecchio, «X Agosto», nome del docente detto), sincronia card/frase, scritte delle mappe a 1080p (≈32 px stimati), risoluzione di eventuali fotografie (fotogramma sbiadito a 21:10 della Parte 1), pillola intermedia e approfondimenti di tutti gli argomenti.

---

RIGA: Letteratura V · Lez. 10 · Il primo Novecento e la lirica italiana · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 11:51–16:09, 26:56–31:15, 20:28–22:37] MIGLIORIA · la stessa slide resta identica per oltre 4 minuti con una sola card accesa alla volta: Pagina 7 «Il contesto internazionale e la Grande Guerra» (fotogrammi 11:51, 14:00, 16:09), Pagina 22 «Il panorama culturale e la crisi delle certezze» (26:56, 29:05, 31:15), meno di 3 minuti ma sempre uguale Pagina 17 (20:28, 22:37): schermata uguale oltre 3 minuti
- [P1 0:14–0:20] MIGLIORIA (da verificare) · il riquadro del docente è già presente dal primo fotogramma della copertina (0:14 in dissolvenza dietro la sigla, 0:20 in animazione): non si vede la fase di copertina animata senza riquadro prima che il docente parli
VERIFICATO: durata video = pagina (3103,85 vs 3103,80); LUFS −16,0, picco −2,0, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min per il controllo rapido; 5 soste (Q1–Q4 + VF) tutte sulla scheda QUIZ col titolo giusto e VF su «Verifica finale · Il primo Novecento e la lirica italiana» (10 domande, 80%); nessuna risposta sulle schede; copertina con titolo esatto e 4 argomenti; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco, pillole di ripasso in blu scuro («Pillola di ripasso · 01–04»), approfondimenti senza docente (02, 03), ritratto di Gozzano da materiale del docente; riepilogo finale; sigla finale «Grazie per l'attenzione» con avviso diritti (visibile in dissolvenza sulla scheda VF); Compiti: 4 compiti uno alla volta con bordo giallo + riga «Svolgi i compiti qui sotto e premi Consegna…» (nessuna pausa muta, quindi con voce); max 3 card per slide; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (lettura compiti, pronuncia di Gozzano, Rebora, Viatico, nome del docente detto), sincronia card/frase, glossario (nessuna scheda glossario nei fotogrammi campionati; la finestra 48:40–50:00 non è campionata), mappe (nessuna vista: non so se il docente ne ha fatte), approfondimenti degli argomenti 1 e 4, risoluzione del ritratto di Gozzano.

---

RIGA: Letteratura V · Lez. 11 · Il Futurismo e le avanguardie · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:45–5:30 e per tutta la lezione] MIGLIORIA · il nome «Prof. Giorgio Mazzotti» compare nel piè di pagina delle slide con il docente (controllo rapido: 132 fotogrammi; visibile anche sulla copertina a 1:30); il piè di pagina deve avere solo «LETTERATURA ITALIANA V · Pagina N».
- [P1 ~50:16–51:17] MIGLIORIA · non si individua il glossario animato (tra il quiz 4 e il riepilogo finale passa circa 1 minuto e la struttura non mostra nessuna scheda glossario); da confermare con chi ha il video completo. Non si vede nemmeno una mappa finale (nessuna mappa nella lezione: ok solo se il docente non ne ha fatte).
VERIFICATO: durata video = dur_cfg (3177,3 s); soste Q1–Q4 tutte sulla scheda blu «QUIZ» con il titolo giusto dell'argomento, VF sulla scheda «Verifica finale»; nessuna risposta mostrata sulle schede quiz; LUFS −15,8, picco −1,1, nessuna pausa muta, nessuna scheda con fasce, nessuna scheda bianca vuota, nessuna schermata ferma oltre 3 min (il tratto più lungo è 140 s sull'introduzione 0:56–3:16, entro il limite); sigla iniziale, copertina con titolo esatto e argomenti senza riquadro del docente (compare a 1:30), schede titolo argomento, pillole di ripasso scure per i 4 argomenti, un approfondimento animato (25:22), riepilogo finale, sigla finale con avviso dei diritti, intro «Compiti» e 4 compiti (lo schermo ne mostra 4, uno alla volta con bordo giallo); fondo bianco, riquadro 4:3 con fascia gialla, nessun numero di lezione, card massimo 3 per slide, testo leggibile.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto), approfondimenti degli altri argomenti, riga finale «Svolgi i compiti… Consegna», presenza di una mappa del docente, card sola oltre 60 s (i tratti fermi 61–85 s non si distinguono con certezza dal foglio).

---

RIGA: Letteratura V · Lez. 12 · Narrativa e saggistica del primo Novecento · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 intero video] BLOCCANTE · durata del video Vimeo 3328,2 s (55:28) diversa da quella della pagina 3398,2 s (56:38): mancano circa 70 s (dur_uguale = False). Il video non corrisponde alla pagina.
- [P1 10:29, 18:57, 28:52, 40:19] BLOCCANTE · le soste Q1–Q4 cadono su una slide con il docente (arg. 2 «La nuova narrativa…», arg. 3 «Marcel Proust e la ricerca del tempo perduto», arg. 4 «Franz Kafka e l'assurdo quotidiano», arg. 5 «Virginia Woolf e la soggettività…»), non sulla scheda blu «QUIZ». Le soste sono in ritardo rispetto alle schede, con scarto crescente (circa 7, 21, 35, 49 s): le schede di pillola finiscono a 10:22, 18:36, 28:17, 39:30. Il video è più corto della pagina e le soste sono ancora ai tempi della pagina.
- [P1 53:12] BLOCCANTE · la sosta Q5 cade sulla scheda «Il glossario della lezione» (parole chiave 1 di 2), non sul quiz «Virginia Woolf» che è a 52:04 (scarto circa 68 s).
- [P1 55:26–55:28] BLOCCANTE · i compiti sono tagliati: la scheda «Gli esercizi da svolgere» compare a 55:26 e il video finisce a 55:28, cioè restano 2 s. I 4 compiti non si possono leggere né ascoltare. Manca anche l'intro «Compiti» di circa 3,5 s (dopo la sigla finale si passa direttamente alla scheda). Sulla scheda ci sono titoli riassuntivi («Le certezze positivistiche in crisi…»), non le domande del docente come nella lezione 11 (da controllare).
- [P1 2:25, 10:20, 18:34, 27:32, 28:15, 34:50, 36:47, 37:45, 39:28, 51:14, 52:04] MIGLIORIA · 11 pause mute da 2,5 a 3,1 s (schede «Argomento N», alcune slide con una sola card e la mappa a 51:14, scheda quiz a 52:04). Tutte sotto i 5 s.
- [P1 3:28, 1:09, 54:18] MIGLIORIA · slide con 5 card (3:28 «Il superamento del Positivismo…»; anche la presentazione degli argomenti a 1:09 e il riepilogo finale a 54:18) con testo molto piccolo; il massimo è 3 card per slide e il testo deve essere di almeno 30 px a 1080p. Le schede «Parole chiave» (8:05, 24:16, 26:34, 33:30, 35:49) hanno 5–6 riquadri con testo piccolissimo, da confermare sul video a piena risoluzione (potrebbe essere sotto i 30 px).
- [P1 per tutta la Parte] MIGLIORIA · «Prof. Giorgio Mazzotti» nel piè di pagina (196 fotogrammi).
VERIFICATO: LUFS −16,8 e picco −1,5 OK; copertina con titolo esatto e 5 argomenti, senza riquadro del docente fino a 1:30; sigla iniziale; schede titolo, pillole di ripasso scure, quiz di Virginia Woolf (52:04) e verifica finale (soste VF su «Verifica finale» a 55:13, OK); glossario in 2 schede; riepilogo finale a 5 punti; sigla finale con avviso dei diritti; mappa del docente costruita per rami e ripetuta alla fine di ogni argomento, colori BES con legenda in alto a destra; fondo bianco, nessuna scheda con fasce, nessuna scheda bianca vuota, nessuna schermata ferma oltre 3 minuti; nessun numero di lezione; riquadro 4:3 con fascia gialla; titoli lunghi su 2 righe e non sotto il riquadro.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore e nome del docente detto, pronuncia dei nomi stranieri; presenza delle schede quiz degli argomenti 1–4 (non si vedono nel foglio; dai tempi sembrano mancare o essere fuori posto); contenuto parlato dei compiti; dimensione reale del testo nelle schede «Parole chiave».

---

RIGA: Letteratura V · Lez. 13 · Italo Svevo · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P1 48:36–49:10] MIGLIORIA · la pillola «Schema di ripasso: La coscienza di Zeno» ha le card in due colonne con testo molto piccolo (stimato circa 24 px a 1080p, da verificare sul video a piena risoluzione; se è sotto 30 px diventa bloccante) e mezza scheda vuota; anche la decorazione a onde in alto a destra. Le pillole degli argomenti 1 e 2 (26:06 e 38:54) non si vedono nel foglio.
- [P1 minuto non indicato dal controllo] MIGLIORIA · il nome del docente compare nel piè di pagina in 1 fotogramma (controllo rapido); nel resto della Parte il piè di pagina è corretto.
- [P2 54:36–54:38] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (54:30) compare solo la scheda «I compiti della lezione – Rispondi e premi «Consegna»» e il video finisce 2 s dopo (3278,5 s). Nessuno dei 4 compiti del docente (compiti_ap = 4) è mostrato o letto, e l'intro «Compiti» di circa 3,5 s non c'è. Se i compiti sono previsti solo nella pagina, resta fuori regola (devono stare nel video).
- [P2 54:21] MIGLIORIA · la scheda della verifica finale ha il titolo «Italo Svevo» e «10 domande su tutta la lezione», ma l'etichetta «Verifica finale» è ridotta a una piccola pillola gialla sopra il titolo e c'è la pillola «10 domande · per continuare almeno l'80%» sotto: layout diverso da Parte 1, duplicato. La sosta VF cade comunque su questa scheda.
- [P2 53:13–53:43] MIGLIORIA · etichetta con parentesi quadre «[GLOSSARIO]» sulle schede del glossario; testo delle card piccolo (stimato circa 24 px a 1080p, da verificare); decorazione a onde.
- [P2 0:20–1:30] MIGLIORIA · spiegone debole e fuori ordine: dopo la sigla viene la copertina (0:20), poi un «Ripasso della Parte 1» di 4 card di solo testo (0:45), senza immagini né mappe della Parte 1; piè di pagina con «LETTERATURA ITALIANA V · 1» e «· 1». Le etichette della copertina («PARTE 2 · GLI ARGOMENTI DI OGGI») sembrano in carattere a spaziatura fissa (da confermare).
- [P2 51:21] MIGLIORIA · scheda bianca di circa 3 s (struttura.json: 3081 s, 3 s) subito dopo il quiz, all'inizio della mappa finale.
- [P2 52:58 e sulla scheda a 51:20] MIGLIORIA · nel piè di pagina della mappa si legge «LETTERATURA ITALIANA V · Pr…» tagliato, probabile «Prof. Giorgio Mazzotti» (il controllo rapido non lo segnala).
- [P2 8:00–46:40] MIGLIORIA · le slide con le pagine del libro (T4, T5, T6, T9) mostrano scansioni con testo e note a piè di pagina molto piccoli (note illeggibili a 14:47 e 10:14); lunghi tratti con la stessa pagina (fino a circa 55 s).
VERIFICATO: P1: durata video = pagina (2961,9 s); soste Q1 (27:07), Q2 (39:54), Q3 (49:15) sulla scheda blu «QUIZ» con il titolo giusto; LUFS −16,6, picco −2,1, nessuna pausa muta, nessuna scheda con fasce o bianca; sigla e copertina senza riquadro del docente (compare dopo 0:20); schede titolo, approfondimenti animati (6 inserti scuri), pillole, sigla finale con avviso dei diritti (nessun compito, normale per la Parte 1); fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione. P2: durata video = pagina (3278,5 s); sosta Q4 (51:18) sul quiz «Testi da La coscienza di Zeno», sosta VF (54:21) sulla scheda della verifica; LUFS −16,2, picco −1,5, nessuna pausa muta, nessun nome del docente nel piè di pagina; spiegone presente; approfondimenti; mappa del docente a colori BES con legenda in alto a destra; glossario; riepilogo finale; sigla finale con avviso dei diritti; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto); costruzione ramo per ramo della mappa (si vede solo a mappa finita); pillole degli argomenti 1–2 di P1; titolo esatto della lezione («Italo Svevo» in copertina, «Parte 1/2» solo nel nome Vimeo); mappe per gli argomenti di P1 (non si vedono, forse il docente non le ha fatte); card sola oltre 60 s.

---

RIGA: Letteratura V · Lez. 14 · Luigi Pirandello · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P2 42:12–43:34] BLOCCANTE · la mappa del professore non rispetta il modello: sfondo blu scuro con riquadri scuri e testo chiaro (non pastello pesca/celeste/paglierino/menta/lilla con testo blu notte); legenda a colori minuscola in alto a destra; nella fase di costruzione si legge, ma la mappa intera (43:30, 4,4 s muti) ha le scritte piccolissime e illeggibili (decine di riquadri, circa 4–5 px nel 720p), molto sotto i 34 px richiesti. Titolo «MAPPA CONCETTUALE · LUIGI PIRANDELLO» (non è la domanda del docente: da confermare).
- [P2 0:20–1:30] MIGLIORIA · manca lo «spiegone»: dopo la sigla e la copertina (0:20) si passa direttamente al docente (1:30), senza il ripasso animato con voce Kore della Parte 1 (struttura.json: la prima scheda scura dopo la sigla è il titolo del primo argomento a 78 s).
- [P2 45:26] MIGLIORIA · la scheda «Verifica finale» ha l'etichetta «VERIFICA FINALE» e la pillola «10 domande · per continuare almeno l'80%» in carattere a spaziatura fissa (tipo macchina da scrivere), non in Figtree Bold; il controllo rapido segnala fasce sopra e sotto a 45:30. La sosta VF cade correttamente su questa scheda.
- [P2 43:29 e 45:23] MIGLIORIA · pause mute di 4,4 s e 4,2 s (mappa intera ferma; scheda verifica).
- [P2 24:32] MIGLIORIA · slide del testo con una striscia sottile di tabella a testo piccolissimo (illeggibile, note del libro); altre slide con scansioni di pagine del libro (18:39, 22:34, 28:27–38:16) a testo piccolo e con la prima riga tagliata dal bordo della card (32:23, 38:16): è lo scorrimento della pagina, ma sul fermo immagine risulta tagliato.
- [P2 45:41–45:56] MIGLIORIA · l'intro «Compiti» di circa 3,5 s non si vede (45:41 sigla «Grazie per l'attenzione», 45:56 già «Compito 1») e nella sigla finale a 45:41 non si vede l'avviso dei diritti (da confermare, i fotogrammi non coprono 45:42–45:55).
- [P2 0:20, 0:45] MIGLIORIA · copertina: elenco degli argomenti in due colonne con testo molto piccolo (stimato sotto 30 px a 1080p).
- [P2 per tutta la Parte] MIGLIORIA · «Prof. Giorgio Mazzotti» nel piè di pagina (128 fotogrammi).
- [P1 per tutta la Parte] MIGLIORIA · «Prof. Giorgio Mazzotti» nel piè di pagina (136 fotogrammi, anche sul fotogramma del glossario a 44:35).
- [P1 9:45–14:30, 20:45–27:00, 30:00–34:30] MIGLIORIA · schermate identiche per 4,8, 6,2 e 4,5 minuti (controllo rapido): una slide con 2 card ferma per oltre 4 minuti (10:29–14:17 «La visione del mondo e la «trappola» sociale»; 21:55–25:44 una sola card «L'umorismo come chiave»; 29:33–35:16 «Il fu Mattia Pascal»).
- [P1 10:29–16:12, 21:55–25:44] MIGLIORIA · titoli slide incoerenti con la sezione: a 10:29 e 12:23 il titolo è «La visione del mondo e la «trappola» sociale» sotto l'etichetta «01 · Pirandello e la crisi…»; a 21:55–25:44 il titolo «Luigi Pirandello e la crisi del primo Novecento» è sotto l'etichetta «02 · La visione del mondo e l'umorismo».
- [P1 28:56, 43:40] MIGLIORIA · pause mute di 2,8 s e 2,6 s su transizioni con testi sovrapposti (dissolvenza lunga con titolo «fantasma» sulla pillola a 28:57 e 43:41; le schede quiz hanno lo stesso effetto a +2 s).
- [P1 45:26–45:43] MIGLIORIA · scheda finale «FINE – Fine della prima parte…» con carattere con grazie (serif) e fondo sfocato non del kit; segue una scheda quasi vuota (45:37) e la sigla finale (45:43) in cui l'avviso dei diritti non si vede (il video termina a 45:45).
- [P1 0:20, 0:45] MIGLIORIA · copertina con l'elenco argomenti in due colonne a testo molto piccolo.
VERIFICATO: P1: durata video = pagina (2745,5 s); soste Q1–Q4 (20:31, 29:00, 37:45, 43:44) sulle schede QUIZ giuste; LUFS −16,4, picco −2,8; nessuna scheda bianca; schede titolo, approfondimenti animati, pillole scure per ogni argomento, glossario, ripasso finale; copertina «Luigi Pirandello · Parte 1» senza riquadro del docente prima del parlato. P2: durata video = pagina (2827,0 s); soste Q1–Q6 (4:42, 9:41, 13:00, 20:36, 27:34, 41:25) tutte sulla scheda QUIZ con l'argomento giusto, VF su «Verifica finale»; LUFS −16,8, picco −2,4; nessuna risposta mostrata; 6 argomenti con pillole; glossario; ripasso finale; 4 compiti mostrati uno alla volta con bordo giallo e riga finale «Svolgi i compiti qui sotto e premi Consegna»; fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto), lettura dei compiti a voce; costruzione ramo per ramo della mappa; approfondimenti dei singoli argomenti di P2 oltre ai fotogrammi visti; avviso dei diritti nella sigla finale di P1/P2.

---

RIGA: Letteratura V · Lez. 15 · La narrativa tra le due guerre · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 51:35–51:50] MIGLIORIA · manca la sigla finale del kit con l'avviso dei diritti: dopo la verifica (51:31) compare una scheda scura «Grazie per aver seguito la lezione» (51:35) e poi direttamente i compiti (51:50); l'intro «Compiti» di circa 3,5 s con jingle non si vede (i compiti sono comunque presenti).
- [P1 51:50–52:58] MIGLIORIA · i compiti sono su fondo bianco con le card in tre schermate; i compiti 3 e 4 sono numerati «1» e «2» (52:25–52:52) invece di 3 e 4.
- [P1 32:01–40:51] MIGLIORIA · i ritratti degli autori (Tozzi, Alvaro, Silone, Buzzati) accanto al titolo sono molto piccoli (circa 40 px nel 720p): immagine piccola; da controllare la risoluzione e la provenienza (devono venire dal materiale del docente).
- [P1 12:25, 17:41, 30:13, 49:49] MIGLIORIA · nelle schede quiz, a +2 s dallo scatto c'è una doppia esposizione (titolo «QUIZ DEL VIDEO» e scritte «Rispondi · premi Controlla · poi Continua» sovrapposte al piè di pagina doppio): dissolvenza lunga con testi accavallati.
VERIFICATO: durata video = pagina (3180,6 s); soste Q1 (12:23), Q2 (17:39), Q3 (30:11), Q4 (49:47) sulle schede blu «QUIZ» con l'argomento giusto, VF (51:31) sulla scheda «Verifica finale»; nessuna risposta mostrata; LUFS −16,5, picco −2,5; nessuna pausa muta, nessuna scheda bianca vuota, nessun nome del docente nel piè di pagina, nessuna schermata ferma oltre 3 minuti, nessuna scheda con fasce; copertina con titolo esatto e riquadro del docente non presente prima del parlato; pillole di ripasso scure per i 4 argomenti, approfondimenti animati (linea del tempo, parole chiave, schede autore e opera), glossario, ripasso finale, 4 compiti con riga finale «Svolgi i compiti… Consegna»; fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto), lettura dei compiti a voce; presenza di mappe del docente (non se ne vedono: ok solo se il docente non le ha fatte); card sola oltre 60 s; avviso dei diritti (assente nei fotogrammi visti).

---

RIGA: Letteratura V · Lez. 16 · Umberto Saba · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 53:30–55:05] BLOCCANTE · scheda muta di 94,6 s (controllo rapido, struttura.json 3210 s, 95 s): l'intro «Compiti» («Per la prossima volta») e i 4 compiti scorrono sullo schermo senza alcun audio, senza jingle e senza la lettura a voce Kore dei compiti (regola: compiti letti ad alta voce mentre compaiono). I 4 compiti e la riga finale «Svolgi i compiti qui sotto e premi Consegna» sono presenti a schermo.
- [P1 49:21–51:38] MIGLIORIA · la mappa del docente è spezzata in due schermate separate, «Mappa · 1 di 2» (49:21, solo il ramo «Vita») e «Mappa · 2 di 2» (51:38, rami «Opere»: poesie e prosa), invece di restare unica; titolo «Mappa · N di 2», non la domanda del docente (da confermare). Il testo dei riquadri sembra sotto i 34 px a 1080p nella seconda parte (stimato circa 28 px; da verificare). I colori BES e la legenda in alto a destra ci sono.
- [P1 non individuato] MIGLIORIA · il glossario animato non si trova: struttura.json non ha nessuna scheda «Glossario» (dopo la mappa c'è il riepilogo finale a 51:55 e subito la verifica).
- [P1 14:55, 26:23] MIGLIORIA · gli «Schema di ripasso» di questi argomenti sono su fondo bianco (non scheda blu scura «PILLOLA DI RIPASSO» animata); anche tutte le altre pillole risultano bianche (struttura.json non registra alcuna pillola scura).
- [P1 0:20–0:45] MIGLIORIA · il riquadro del docente è già visibile sulla copertina a 0:20 (introduzione animata con titolo e argomenti): il riquadro deve comparire solo quando il docente comincia a parlare.
- [P1 21:48, 24:06, 26:23, 37:52, 42:27] MIGLIORIA · card con paragrafi lunghi (3–5 righe) e testo piccolo (stimato circa 27 px a 1080p) vicino al muro di testo, in particolare «La capra» a 42:27.
- [P1 48:53] MIGLIORIA · pausa muta di 2,9 s sulla scheda quiz «La produzione in prosa».
VERIFICATO: durata video = pagina (3305,3 s); soste Q1 (15:02), Q2 (26:37), Q3 (44:27), Q4 (48:52) sulle schede blu «QUIZ» con l'argomento giusto e VF (53:21) sulla scheda «Verifica finale»; nessuna risposta mostrata; LUFS −16,6, picco −1,4; nessun nome del docente nel piè di pagina; nessuna schermata ferma oltre 3 min, nessuna scheda con fasce o bianca vuota; titolo di copertina corretto; sigla finale con avviso dei diritti (53:25); fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione; mappa a colori pastello BES con legenda.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto); approfondimenti animati (le slide senza docente a 12:37, 24:06, 40:10 sembrano tali ma non si distinguono dalle slide); ripasso finale (51:55–53:29, non campionato); costruzione ramo per ramo della mappa; risoluzione del ritratto di Saba a 3:26 (sembra accettabile).

---

RIGA: Letteratura V · Lez. 17 · Giuseppe Ungaretti e l'Ermetismo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 per tutta la Parte, anche su schede scure 21:29, 35:04, 52:38, 52:59, 53:08] MIGLIORIA · «Prof. Giorgio Mazzotti» nel piè di pagina (198 fotogrammi), compreso sulla scheda blu della verifica finale, sul riepilogo e su «Fine della lezione».
- [P1 49:50–52:00] MIGLIORIA · il glossario animato non si trova: struttura.json non ha nessuna scheda «Glossario»; dopo il quiz 6 c'è la mappa (50:54) e poi il riepilogo finale «I sei argomenti» (51:56).
- [P1 53:08–53:23] MIGLIORIA · l'intro «Compiti» di circa 3,5 s non si vede: dopo la scheda «Fine della lezione – Grazie per l'attenzione» (53:08) e la sigla finale (53:10) si passa subito a «Per casa – Compiti per la prossima lezione» (53:23); etichetta diversa da «Compiti».
- [P1 52:59] MIGLIORIA · la scheda «Verifica finale» (sosta VF) non riporta la soglia dell'80% né il numero di domande in pillola gialla (solo «10 domande del professore su tutta la lezione»); piccola differenza di modello.
VERIFICATO: durata video = pagina (3258,6 s); soste Q1 (12:21), Q2 (21:36), Q3 (27:52), Q4 (35:09), Q5 (44:07), Q6 (49:50) tutte sulle schede blu «QUIZ» con il titolo giusto; VF (52:59) sulla scheda «Verifica finale»; nessuna risposta mostrata; LUFS −16,9, picco −2,0; nessuna pausa muta, nessuna scheda bianca o con fasce, nessuna schermata ferma oltre 3 min; copertina con titolo esatto, senza riquadro del docente fino al parlato; schede titolo argomento, pillole scure («Schema di ripasso»), mappa del docente su fondo bianco con colori BES e legenda in alto a destra, riepilogo finale, sigla finale con avviso dei diritti (53:10), 4 compiti uno alla volta con bordo giallo e riga finale «Svolgi i compiti… Consegna»; fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto), lettura dei compiti a voce; approfondimento animato di ogni argomento (a 48:39 compare una slide «Approfondimento»); costruzione ramo per ramo della mappa; dimensione esatta del testo delle card (sembra intorno a 28–30 px).

---

RIGA: Letteratura V · Lez. 18 · Eugenio Montale · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 49:49–49:58] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (49:42) compaiono solo «I compiti della lezione – Rispondi · premi Consegna» (49:49) e la scheda «Compiti · Eugenio Montale – Quattro domande aperte sulla lezione» (49:55), poi il video finisce a 49:58. Le 4 domande del docente (compiti_ap = 4) non vengono mostrate né lette e manca la riga finale «Svolgi i compiti qui sotto e premi Consegna…».
- [P1 46:50] MIGLIORIA · la mappa del docente è divisa in più schermate («MAPPA · 3 DI 3» a 46:50): deve restare unica; la schermata vista contiene solo il primo ramo (Eugenio Montale → Opere → raccolte di poesie → Ossi di seppia 1925). Le parti 1 e 2 non si vedono nei fotogrammi campionati. Titolo «MAPPA · N DI 3», non la domanda del docente (da confermare).
- [P1 0:45, 32:16] MIGLIORIA · fotogrammi in piena dissolvenza con scritte accavallate (a 0:45 «Gli argomenti della lezione» sovrapposto a «Eugenio Montale» e al riquadro del docente; a 32:16 «Le occasioni» sovrapposto alla slide precedente); anche le schede quiz a +2 s mostrano doppia esposizione dei titoli (7:11, 13:33, 28:59, 33:31, 39:02, 45:28). Da verificare se la dissolvenza supera 1 s.
- [P1 40:35] MIGLIORIA · il titolo «Ho sceso, dandoti il braccio, almeno un milione di scale» è su una riga fino al bordo del riquadro del docente (possibile sovrapposizione o titolo troppo vicino; da confermare: dovrebbe andare su 2 righe).
VERIFICATO: durata video = pagina (2998,0 s); soste Q1 (7:09), Q2 (13:31), Q3 (28:57), Q4 (33:29), Q5 (39:00), Q6 (45:26) sulle schede blu «QUIZ» con il titolo giusto e VF (49:36) sulla scheda «Verifica finale – Eugenio Montale»; nessuna risposta mostrata; LUFS −16,1, picco −1,4; nessuna pausa muta, nessuna scheda con fasce o bianca, nessuna schermata ferma oltre 3 min, nessun nome del docente nel piè di pagina; copertina con titolo esatto senza riquadro prima del parlato; pillole di ripasso scure per i 6 argomenti, glossario (48:17), riepilogo finale a 6 punti, sigla finale con avviso dei diritti (49:42); fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto); approfondimenti animati per argomento; costruzione ramo per ramo e colori delle mappe 1 e 2 (non campionate); dimensione del testo delle mappe; lettura a voce dei compiti (assenti).

---

RIGA: Letteratura V · Lez. 19 · Dal secondo dopoguerra a oggi · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 50:18–50:20] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (50:12) compare solo la scheda su fondo bianco «Quattro compiti – Svolgili nella pagina della lezione» e il video finisce a 50:20 (2 s). I 4 compiti del docente (compiti_ap = 4) non vengono mostrati né letti, manca l'intro «Compiti» con jingle e la riga finale «Svolgi i compiti qui sotto e premi Consegna…».
- [P1 47:59–48:04] MIGLIORIA · scheda bianca vuota di circa 5 s dopo il quiz 3 (struttura.json: 2879 s, 5 s), all'inizio della mappa; a +2 s dalla sosta Q3 il fotogramma è una dissolvenza grigio chiaro.
- [P1 48:40] MIGLIORIA · mappa del docente su fondo bianco con colori BES e legenda in alto a destra, ma le scritte dei riquadri «Esponenti principali» sono piccole (stimate circa 28–30 px a 1080p, sotto i 34 richiesti); il titolo è «Dal secondo dopoguerra ad oggi» (non la domanda del docente, da confermare).
- [P1 15:44, 17:49] MIGLIORIA · negli approfondimenti «Linea del tempo» le etichette sotto la linea (anni e parole, es. «Repubblica», «Costituente», «Boom economico») sono piccolissime e illeggibili.
- [P1 12:30, 33:50] MIGLIORIA · le schede quiz a +2 s mostrano doppia esposizione dei titoli (l'argomento successivo «ARGOMENTO 2/3» sovrapposto al titolo del quiz).
VERIFICATO: durata video = pagina (3020,8 s); soste Q1 (20:28), Q2 (33:48), Q3 (47:56) sulle schede blu «QUIZ» con il titolo giusto; VF (50:02) sulla scheda «Verifica finale» (blu scura, «10 domande · per continuare almeno l'80%»); nessuna risposta mostrata; LUFS −16,2, picco −1,5; nessuna pausa muta; nessun nome del docente nel piè di pagina; nessuna scheda con fasce, nessuna schermata ferma oltre 3 min; copertina con titolo esatto senza riquadro del docente fino al parlato; pillole di ripasso scure per i 3 argomenti, approfondimenti animati (linea del tempo, schede autore/opera, confronto), mappa unica del docente, glossario (48:55), ripasso finale, sigla finale con avviso dei diritti (50:12); fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto); costruzione ramo per ramo della mappa (si vede solo a mappa finita); presenza di mappe per ogni argomento (c'è una sola mappa finale); lettura dei compiti (assenti).

---

RIGA: Letteratura V · Lez. 20 · Carlo Emilio Gadda · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 47:38–47:46] BLOCCANTE · i compiti non sono nel video: dopo la sigla finale (47:31) compare «I compiti della lezione – 4 domande aperte» in dissolvenza (47:38) e la scheda «Compiti · Carlo Emilio Gadda – Quattro domande aperte sulla lezione. Rispondi e premi «Consegna»» (47:44); il video finisce a 47:46. Le 4 domande del docente (compiti_ap = 4) non sono mostrate né lette e non c'è la riga finale «Svolgi i compiti qui sotto e premi Consegna…».
- [P1 per tutta la Parte, anche su schede scure] MIGLIORIA · «Prof. Giorgio Mazzotti» nel piè di pagina (184 fotogrammi), compreso sulla scheda blu «Verifica finale», sul riepilogo e sulle schede quiz a +2 s.
- [P1 44:18–44:24] MIGLIORIA · scheda bianca vuota di circa 6 s (struttura.json: 2658 s, 6 s) subito dopo il quiz 6, prima della mappa.
- [P1 47:31] MIGLIORIA · nella sigla finale («Grazie per l'attenzione») non si vede l'avviso dei diritti nei fotogrammi campionati (47:31); la sigla dura circa 6 s (da confermare).
- [P1 8:57, 18:54, 34:50, 40:48, 42:48] MIGLIORIA · negli approfondimenti le card sono molto più alte del loro testo (2–3 righe in riquadri alti oltre mezza schermata, con grande spazio vuoto); a 16:55 una slide «Il pasticcio linguistico» ha solo il titolo e il corpo vuoto (probabile inizio animazione, da confermare). Tra 13:04 e 16:52 ci sono quattro tratti quasi consecutivi di schermo fermo da 40–56 s.
- [P1 10:28, 20:22, 25:17, 31:17, 35:28, 44:16] MIGLIORIA · le schede quiz a +2 s sono in dissolvenza grigio chiara con doppia esposizione dei titoli e piè di pagina con «Prof. Giorgio Mazzotti» sovrapposto.
VERIFICATO: durata video = pagina (2866,7 s); soste Q1 (10:26), Q2 (20:20), Q3 (25:15), Q4 (31:15), Q5 (35:26), Q6 (44:14) tutte sulle schede blu «QUIZ» con l'argomento giusto e VF (47:23) sulla scheda «Verifica finale – Carlo Emilio Gadda»; nessuna risposta mostrata; LUFS −16,6, picco −1,1; nessuna pausa muta; nessuna scheda con fasce, nessuna schermata ferma oltre 3 min; copertina con titolo esatto, senza riquadro del docente prima del parlato; schede titolo argomento, pillole di ripasso scure per i 6 argomenti, approfondimenti animati, mappa del docente a colori BES con legenda in alto a destra, glossario (struttura.json 2709 s), riepilogo; fondo bianco, riquadro 4:3 con fascia gialla, max 3 card, nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (testo, pronuncia, nome del docente detto); completezza e costruzione ramo per ramo della mappa (la schermata a 44:47 mostra 5 riquadri, può essere a metà); dimensione del testo delle mappe; lettura dei compiti (assenti).

---

RIGA: Letteratura V · Lez. 21 · Cesare Pavese · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 1:45–6:30 e in tutte le slide col docente] MIGLIORIA · nome del docente nel piè di pagina («LETTERATURA ITALIANA V · Prof. Giorgio Mazzotti», 110 fotogrammi).
- [P1 52:53] MIGLIORIA (al limite del bloccante) · pausa muta di 5,2 s sulla mappa del professore (la regola: mappa intera ferma 4 s; schede mute > 5 s sarebbero bloccanti, qui superato di 0,2 s).
- [P1 31:07 e 40:21] MIGLIORIA · stessa slide dell'argomento 4 («I primi brevi romanzi… / Il compagno 1946») ripetuta a distanza (pagine 31 e 37): «già visto» BES; anche «Il compagno» ricompare nella scheda 38:02.
- [P1 ~33:30–34:40] MIGLIORIA (da confermare) · fermo_oltre_30s indica 72 s quasi fermi a 33:28; dal foglio non si può escludere una sola card oltre 60 s.
- [P1 51:53–53:00] MIGLIORIA (stima) · scritte della mappa del professore, a occhio ~24–26 px a 1080p (sotto i 34 richiesti) e riquadri molto densi di testo.
VERIFICATO: soste Q1–Q5 tutte sulla scheda quiz blu scuro col titolo dell'argomento giusto, VF sulla scheda «Verifica finale»; nessuna risposta/spunta visibile; durata Vimeo = dur_cfg; LUFS −16,6, picco −1,8 OK; copertina con titolo, argomenti e nessun riquadro nei primi 20 s (docente solo dopo); riquadro 4:3 con fascia gialla; fondo bianco; schede titolo/ripasso/quiz blu scuro a tutto schermo; pillole di ripasso per i 5 argomenti; approfondimenti animati; mappa unica con legenda BES; glossario, riepilogo finale, verifica, intro «Compiti» (con 4 compiti nel json), sigla finale con avviso diritti; nessun numero di lezione; max 3 card per slide.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (pronuncia, nome del docente detto), timbro, sottotitoli, accensione card in sincrono, misura esatta del corpo del testo della mappa (solo stimato), costruzione ramo per ramo della mappa.

---

RIGA: Letteratura V · Lez. 22 · Elsa Morante · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 45:43–47:20] MIGLIORIA (stima) · mappa del professore con scritte a occhio ~24–26 px a 1080p (sotto i 34 richiesti) e riquadri molto densi di testo (es. «vita», «opere»); la mappa arriva dopo il quiz dell'argomento 5, come mappa finale unica.
- [P1 47:21–48:20] MIGLIORIA lieve · schede di glossario e ripasso finale usano solo una parte dello schermo (testo piccolo in alto, grande spazio vuoto); nessun difetto di regola, solo resa.
- [P1 48:31] MIGLIORIA lieve · «Fine della lezione» appare su fondo grigio con l'avviso dei diritti sovrapposto (probabile dissolvenza); controllare che non resti grigia a lungo (nel foglio una sola istantanea).
VERIFICATO: soste Q1–Q5 sulla scheda quiz blu scuro col titolo giusto, VF sulla scheda «Verifica finale»; nessuna risposta visibile; durata Vimeo = dur_cfg; LUFS −16,4, picco −1,4, nessuna pausa muta; nessun nome del docente nel piè di pagina; nessuna fascia sulle schede; copertina con titolo «Elsa Morante» e argomenti, nessun riquadro del docente nei primi 45 s, riquadro 4:3 con fascia gialla dopo; pillole di ripasso per i 5 argomenti; mappa con legenda BES costruita per rami (45:43 inizia dal ramo «vita»); glossario, ripasso finale, VF, sigla finale con avviso diritti, intro Compiti (compiti_ap = 4); fondo bianco; max 3 card.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore, timbro, sottotitoli, bordo giallo a inizio frase, lettura dei compiti a voce (nel video restano solo ~4 s di scheda «Compiti»: non si vede lettura), misura esatta del testo delle mappe, eventuali soste >60 s su una sola card (fermo 56 s a 15:04 e 40:04, sotto soglia).

---

RIGA: Letteratura V · Lez. 23 · Primo Levi · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 45:52, 46:36, 47:16, 48:05] BLOCCANTE · le 4 mappe del professore hanno ciascuna una pausa muta di 6,0 / 6,0 / 5,4 / 5,3 s (schede mute oltre 5 s; la regola è mappa intera ferma 4 s).
- [P1 45:08] MIGLIORIA · pausa muta 2,7 s (passaggio quiz 4 → mappa 1; nel fotogramma a +2 s la scheda quiz «La tregua» è sovrapposta alla mappa «Primo Levi · 1919-1987»).
- [P1 49:47, 49:52, 50:06, 50:11] MIGLIORIA · pause mute di 3,6 / 4,6 / 3,5 / 3,8 s sul finale (Fine lezione, Verifica, Compiti).
- [P1 11:28, 21:31, 30:41, 45:09, 49:54, 50:07, 50:13] MIGLIORIA · schede quiz/verifica/compiti con grafica diversa dal modello: fasce blu sopra e sotto (il json le segnala a 50:00), pallino giallo e etichette («5 domande · per continuare almeno l'80%», «VERIFICA FINALE», «COMPITI», «Rispondi e premi «Consegna»») in carattere da macchina da scrivere (DM Mono) e con maiuscole/minuscole diverse; dopo ~2 s dalla sosta il quiz si sovrappone al titolo dell'argomento successivo (doppia scritta a fantasma «La vita… / La sopravvivenza…»).
- [P1 3:15 in poi, 20 fotogrammi] MIGLIORIA · nome del docente nel piè di pagina («Prof. Giorgio Mazzotti»).
- [P1 dopo il quiz 4, 45:52–49:12] MIGLIORIA · le quattro mappe (1 di 4 … 4 di 4) sono messe tutte in fila alla fine, dopo l'ultimo quiz, e non dopo ciascun argomento; manca la mappa finale unica.
- [P1 50:00] MIGLIORIA (da verificare) · nella sigla finale nera («GRAZIE PER L'ATTENZIONE») non si vede l'avviso dei diritti in basso.
- [P1 9:25, 26:10, 38:44] MIGLIORIA (da verificare) · slide di approfondimento con titolo e sottotitolo ma corpo vuoto nei fotogrammi campione (probabile attesa dell'animazione; non verificabile).
- [P1 mappe] MIGLIORIA (stima) · scritte delle mappe a occhio ~24–26 px a 1080p (sotto i 34).
VERIFICATO: soste Q1–Q4 sulla scheda quiz blu scuro col titolo giusto (il quiz ha 4 argomenti → 4 quiz), VF sulla scheda «Verifica finale» Primo Levi; nessuna risposta visibile; durata Vimeo = dur_cfg; LUFS −16,5, picco −2,0; copertina con titolo «Primo Levi» e 4 argomenti, nessun riquadro prima del docente; riquadro 4:3 con fascia gialla; fondo bianco; pillole di ripasso per i 4 argomenti; glossario, ripasso finale, verifica, intro Compiti (compiti_ap = 4); colori BES e legenda nelle mappe; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore, timbro, sottotitoli, accensione card, lettura dei compiti a voce, costruzione ramo per ramo (nelle mappe 2 e 3 si vedono costruzioni parziali), misura esatta del testo delle mappe, scheda titolo degli argomenti 3 e 4 (non campionata).

---

RIGA: Letteratura V · Lez. 24 · Leonardo Sciascia · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 49:46] MIGLIORIA · scheda bianca di 6 s subito dopo il quiz 3 (struttura.json: bianche_oltre_2s = 2986 s, 6 s); probabilmente la mappa «1 di 3» vuota prima della costruzione: nel foglio non si vede, da verificare.
- [P1 49:46–53:00] MIGLIORIA · le tre mappe («1 di 3 … 3 di 3») sono tutte in fila alla fine, dopo l'ultimo quiz, non dopo ciascun argomento; manca la mappa finale unica.
- [P1 54:28] MIGLIORIA · la scheda «Compiti» con «Leonardo Sciascia / Quattro domande aperte sulla lezione» è su fondo bianco (la scheda precedente 54:22 è blu scuro).
- [P1 28:23] MIGLIORIA lieve · slide con 4 riquadri (una card larga + tre piccole): oltre il massimo di 3 card.
- [P1 Q1/Q2/Q3, +2 s dalla sosta] MIGLIORIA lieve · ~2 s dopo l'inizio del quiz la scheda blu si dissolve in una sovrapposizione grigio-chiaro con doppia scritta del titolo (dissolvenza lenta); sulla scheda VF la pillola gialla copre la riga «10 domande su tutta la lezione».
- [P1 vari] MIGLIORIA lieve · nelle slide di approfondimento il testo delle card piccole sembra vicino al limite (~28 px a 1080p, stima) e metà schermo resta vuota.
VERIFICATO: soste Q1–Q3 sulla scheda quiz col titolo giusto (3 argomenti → 3 quiz), VF sulla scheda «Verifica finale»; nessuna risposta visibile; durata Vimeo = dur_cfg; LUFS −16,6, picco −2,4, nessuna pausa muta; nessun nome del docente nel piè di pagina; nessuna fascia; copertina con titolo e 3 argomenti, nessun riquadro del docente prima del parlato (compare a ~1:08); riquadro 4:3 con fascia gialla; fondo bianco; schede titolo di ogni argomento; «Ripasso con voce» + schema di ripasso per i 3 argomenti; mappe con legenda BES (2 di 3 e 3 di 3 viste); glossario, ripasso finale, verifica, intro Compiti (compiti_ap = 4), «Fine della lezione»/«Grazie per l'attenzione» (struttura.json, 15 s).
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore, timbro, sottotitoli, accensione card, lettura dei compiti, avviso dei diritti nella sigla finale (frame non campionato), mappa 1 di 3, misura esatta del testo delle mappe, ramo per ramo.

---

RIGA: Letteratura V · Lez. 25 · Pier Paolo Pasolini · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 38:37–39:38] BLOCCANTE · pausa muta di 60,7 s: le schede dei compiti (compito 1 di 4 … 4 di 4 e «Svolgi i compiti qui sotto e premi Consegna…») restano sullo schermo senza alcuna voce né jingle fino alla fine del video; i compiti non sono letti dalla voce Kore e non c'è l'intro «Compiti» di ~3,5 s con jingle.
- [P1 38:31–38:43] MIGLIORIA · sigla finale con avviso dei diritti non visibile: dopo la scheda «Verifica finale» (38:29) c'è solo un fotogramma nero con una linea (38:31) e subito dopo i compiti; nel campione 38:43 non compare né «Grazie per l'attenzione» né l'avviso dei diritti.
- [P1 35:30] MIGLIORIA (stima) · mappa del professore con riquadri molto densi di testo (es. «vita», «poesie»), scritte a occhio ~22–26 px a 1080p (sotto i 34 richiesti); arriva dopo il quiz 6 come mappa unica.
- [P1 6:54, 10:41, 17:16, 24:21, 30:14] MIGLIORIA lieve · dopo ogni quiz la scheda del titolo del nuovo argomento compare con doppia scritta sfocata/a fantasma (dissolvenza che si sovrappone), e al quiz 6 la mappa «Pier Paolo Pasolini» si sovrappone al quiz (34:31).
VERIFICATO: soste Q1–Q6 sulla scheda quiz blu scuro col titolo giusto (6 argomenti → 6 quiz), VF sulla scheda «Verifica finale»; nessuna risposta visibile; durata Vimeo = dur_cfg; LUFS −16,7, picco −2,1; nessun nome del docente nel piè di pagina; nessuna fascia; copertina con titolo «Pier Paolo Pasolini» e 6 argomenti, nessun riquadro prima del parlato; riquadro 4:3 con fascia gialla; fondo bianco; approfondimenti animati (5 schede, voce narrante presumibile); schema di ripasso visto per l'argomento 4 (23:57); mappa con legenda BES; glossario; ripasso finale; 4 compiti scritti (compiti_ap = 4); nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore, timbro, sottotitoli, accensione card, pillole di ripasso degli altri argomenti (non campionate: il json unisce le schede scure), ripasso finale degli argomenti 1–3, costruzione ramo per ramo della mappa, misura esatta del testo delle mappe.

---

RIGA: Letteratura V · Lez. 26 · Italo Calvino · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:15 in poi, 20 fotogrammi (compresi i compiti 51:37–52:54)] MIGLIORIA · nome del docente nel piè di pagina («LETTERATURA ITALIANA V · Prof. Giorgio Mazzotti»).
- [P1 49:31] MIGLIORIA · pausa muta di 4,6 s sulla mappa del professore.
- [P1 18:47 e 38:40] MIGLIORIA · le schede di ripasso («RIPASSO · 02», «RIPASSO · 04») sono su fondo bianco con righe sbiadite, non blu scuro come richiesto (le schede 600 s/635 s sono invece blu).
- [P1 3:18–7:30 circa] MIGLIORIA (da confermare) · struttura.json dà tre tratti consecutivi quasi fermi di 90 s (176, 267, 359 s) sulla slide «La vita»: card 1 accesa a 3:18 e ancora a 5:31, cioè una card sola oltre 60 s e schermata quasi uguale per ~4 minuti (si muove solo il docente). Altri tratti fermi 50–94 s a 12:10, 23:40, 40:20, 43:00.
- [P1 49:43–51:22] MIGLIORIA (da verificare) · dopo la mappa c'è il glossario (tabella su fondo chiaro con intestazione scura) e poi subito la Verifica finale: ripasso finale argomento per argomento non individuato in struttura.json né nei fotogrammi; il glossario ha righe grigie sbiadite in animazione.
- [P1 9:56] MIGLIORIA lieve · slide di confronto «Calvino e Pavese» con 6 riquadri (2 colonne × 3), oltre il massimo di 3 card; stessa cosa a 16:34 (4 riquadri).
- [P1 47:31–49:43] MIGLIORIA (stima) · mappa unica molto densa; scritte a occhio ~22–26 px a 1080p (sotto 34), riquadri «vita», «pensiero» pieni di testo.
VERIFICATO: soste Q1–Q5 sulla scheda quiz blu scuro col titolo giusto, VF sulla scheda «Verifica finale · Italo Calvino»; nessuna risposta visibile; durata Vimeo = dur_cfg; LUFS −16,0, picco −1,0 (al limite ma entro); copertina con titolo e 5 argomenti; nessun riquadro prima del parlato; riquadro 4:3 con fascia gialla; fondo bianco; schede titolo degli argomenti (struttura.json); mappa con legenda BES, colori peach/celeste/paglierino/menta/lilla; 4 compiti scritti per intero (e letti: nessuna pausa muta oltre 4,6 s), sigla finale con avviso dei diritti a 53:00; nessuna fascia sulle schede; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore, timbro, sottotitoli, accensione card, intro «Compiti» di ~3,5 s e jingle (nei campioni i compiti iniziano a 51:37 senza scheda introduttiva distinta), costruzione ramo per ramo della mappa, misura esatta del testo delle mappe.

---

RIGA: Storia III · Lez. 1 · Le forme del potere tra il X e l’XI secolo e la rinascita del Sacro Romano Impero · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 4:14–7:07] MIGLIORIA · struttura.json segnala 173 s quasi fermi e il foglio mostra la stessa card 1 accesa a 5:03 e 7:04: una card sola oltre 60 s (schermata quasi uguale ~3 min, ma muove il docente). Altri tratti fermi di 50–88 s a 9:00, 12:00 ecc.
- [P1 11:07, 21:13, 43:27] MIGLIORIA lieve · le slide «Approfondimento Argomento N» sono slide di testo con la stessa grafica delle slide del docente (etichetta scura al posto del riquadro), non animazioni con immagini; nessuna immagine in tutta la Parte 1.
- [P2 25:36–30:50] MIGLIORIA · la stessa card («Poiché i vescovi avevano l'obbligo del celibato…», pagina 22) resta accesa a 25:36, 27:49 e 30:03: ~5 minuti con lo stesso schermo (card sola oltre 60 s e schermata uguale oltre 3 min). Altri tratti simili 34:30–38:00 e 26:00.
- [P2 34:30, 36:44] MIGLIORIA · asterischi visibili nel testo della card: «sognò la *renovatio imperii*» (resto di markup); da correggere (corsivo o virgolette).
- [P2 45:38] MIGLIORIA (da verificare) · fotogramma quasi vuoto: solo sfondo blu senza testo (dopo il quiz 8, durante la scheda del glossario «2 di 3»); fermi_oltre_30s indica 63 s da 43:13.
- [P2 53:24 e fine] MIGLIORIA · nella scheda dei compiti l'ultima riga «Svolgi i compiti qui sotto e premi Consegna…» esce dal bordo inferiore (tagliata); i quattro compiti riempiono lo schermo con testo piccolo (~24 px a 1080p, stima).
- [P2 fine] MIGLIORIA · sigla finale con «Grazie per l'attenzione» e avviso dei diritti non presente in coda (dopo «Fine della lezione» 51:46 e «Compiti» si arriva alla fine del video 53:26); in P1 invece c'è.
- [P2 0:45–2:20] MIGLIORIA (da verificare) · lo «spiegone» della Parte 1: nei campioni si vedono argomento 1 (slide con carta dell'Europa piccola, testo ~12 px nel 720p) e argomento 2; argomenti 3 e 4 non individuati.
- [P2 3:20–38:57] MIGLIORIA (da verificare) · in Parte 2 non si vedono approfondimenti animati negli argomenti 5–8 (campioni ogni ~2 min); in P1 ci sono (slide «Approfondimento»).
- [P2 50:05] MIGLIORIA (da verificare) · le 10 domande della verifica di sbarramento sono mostrate nel video dopo la sosta VF; nel fotogramma campionato (domanda 6) nessuna risposta è segnata, ma in lezione 4 le stesse schede mostrano «✓ giusta»: controllare le altre domande.
VERIFICATO: P1: soste Q1–Q4 sulla scheda quiz col titolo giusto; durata Vimeo = dur_cfg; LUFS −16,0 / picco −1,7; sigla ~15 s, copertina animata blu senza riquadro, copertina bianca con titolo esatto e 4 argomenti, riquadro 4:3 con fascia gialla «PROF. DI STORIA» dopo l'inizio del parlato; intro docente ~2:54; pillole di ripasso scure per gli argomenti visti; mappa «Che cos'è il sistema feudale?» (domanda come titolo) con legenda; «Fine della prima parte» + sigla finale con avviso dei diritti; compiti_ap = 0 (normale). P2: soste Q5–Q8 sulle schede quiz e VF sulla scheda «Verifica di sbarramento»; durata Vimeo = dur_cfg; LUFS −15,9 / picco −1,9; apertura con «Ripasso della prima parte» dopo la sigla; mappa con la domanda del docente come titolo; glossario («2 di 3»), ripasso finale («2 di 2»), verifica di sbarramento con 10 domande (domanda 6 e 9 viste, senza risposte segnate), intro «Compiti» con 4 compiti; max 3 card per slide; nessun nome del docente nel piè di pagina («STORIA III · Pagina N»); nessuna pausa muta; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (pronuncia di nomi latini come Constitutio de feudis, Privilegium Othonis, renovatio imperii), timbro, sottotitoli, accensione card in sincrono, lettura dei compiti, costruzione ramo per ramo delle mappe (viste solo all'inizio), maiuscole nei titoli («Vescovi-Conti» vs «vescovi-conti»).

---

RIGA: Storia III · Lez. 2 · La crisi della Chiesa. I regni normanni · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 4:56–8:30] MIGLIORIA · il controllo rapido segnala schermata ferma «3:30 per 5.0 min»: sulla slide dell'argomento 1 (pagina 4) a 4:56 e 6:54 nessuna card è accesa (tutte e tre attenuate) e lo schermo resta uguale per oltre 3 minuti (si muove solo il docente); altri tratti simili 12:49–23:00 (slide pagina 4 con card diverse accese a distanza di 2 minuti).
- [P2 12:37–17:30] MIGLIORIA · schermata uguale oltre 3 minuti: la stessa card («Gregorio VII e il Dictatus papae…», pagina 9) resta accesa a 12:37, 14:54 e 17:12 (≥ 5 min); lo stesso a 21:47–26:30 («Concordato di Worms», pagina 13). Il controllo rapido dà «10:30 per 6.0 min».
- [P2 fine] MIGLIORIA · sigla finale con «Grazie per l'attenzione» e avviso dei diritti non presente: dopo «Fine della lezione» (53:23) e i compiti (53:38–55:01) il video termina senza la sigla (in P1 c'è).
- [P2 0:45] MIGLIORIA · nello spiegone l'immagine del monastero è piccola (circa un quarto dello schermo, testo della didascalia ~12 px nel 720p) e porta la scritta/filigrana «beniculturalionline.it» ben visibile nell'immagine.
- [P2 50:10 e VF] MIGLIORIA lieve · ortografia latina incoerente tra lezioni: la risposta D della verifica porta «Privilegium Otonis» mentre in lezione 1 le parole chiave riportano «Privilegium Othonis».
- [P2 53:53–55:01] MIGLIORIA (stima) · testo dei 4 compiti piccolo (~22–24 px a 1080p) in schede molto piene; in P2 l'intro «Compiti» a 53:38 è solo l'etichetta in alto a sinistra con schermo vuoto.
- [P1 intera] MIGLIORIA lieve · nelle slide «Approfondimento Argomento 1» (8:52, 10:51, 18:44) il testo è su pochi riquadri con ampio spazio vuoto; nessuna immagine in tutta la Parte 1.
- [P2 51:37] MIGLIORIA (da verificare) · le 10 domande della verifica di sbarramento sono mostrate nel video dopo la sosta VF; nel fotogramma campionato (domanda 5) nessuna risposta è segnata, ma in lezione 4 le stesse schede mostrano «✓ giusta»: controllare le altre domande.
VERIFICATO: P1: soste Q1–Q2 sulla scheda quiz col titolo giusto; durata Vimeo = dur_cfg; LUFS −16,0, picco −1,0; sigla ~15 s; copertina animata blu senza riquadro; copertina bianca con titolo e 2 argomenti; riquadro 4:3 con fascia gialla dopo l'inizio del parlato; intro del docente ~2:47; schede ripasso scure; «Fine della prima parte» + sigla finale con diritti; compiti_ap = 0 (normale). P2: soste Q3, Q4 e VF sulla scheda corretta («Verifica di sbarramento · Quiz»); durata Vimeo = dur_cfg; LUFS −16,0, picco −1,3; apertura con «Ripasso della prima parte» (argomenti 1 e 2) dopo la sigla; approfondimento (10:19, 19:30), ripasso, glossario («1 di 2»), ripasso finale («2 di 2»), verifica con domande senza risposte segnate, intro compiti e 4 compiti; nessuna pausa muta; nessun nome del docente nel piè di pagina; max 3 card per slide; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore (pronuncia di nomi latini), timbro, sottotitoli, accensione card, lettura dei compiti, mappe (nessuna mappa vista in P1 né in P2: non si sa se il docente le ha fatte), approfondimento animato dell'argomento 4 (non campionato), titoli degli argomenti 3 e 4.

---

RIGA: Storia III · Lez. 3 · L'Occidente in espansione · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 52:37 fine] MIGLIORIA · la Parte 1 finisce 2 s dopo la sosta Q5, sulla scheda quiz: manca «Fine della prima parte» e la sigla finale con «Grazie per l'attenzione» e avviso dei diritti (in lezione 1 e 2 le Parti 1 li hanno).
- [P1 33:31–36:24] MIGLIORIA · la stessa card («Le corporazioni (o Arti)», pagina 20) resta accesa a 33:59 e 36:10: una card sola oltre 60 s (173 s, tratto fermo da struttura.json); altri tratti 135–163 s a 11:16 e 5:19.
- [P1 9:52] MIGLIORIA lieve · slide di approfondimento «Dalla ripresa demografica ai polders» con una sola card piccola in mezzo e il resto vuoto (forse animazione in corso).
- [P2 15:09–18:40] MIGLIORIA · schermata uguale per ~3 minuti e mezzo: la card «La lettera di cambio» (pagina 41) a 15:09, 16:11, 17:14 e 18:17 (da 17:14 senza bordo giallo, con riquadro azzurro).
- [P2 23:24–25:04] MIGLIORIA · intro «I compiti» blu, ma le schede con i 4 compiti sono su fondo bianco con testo piccolo (stima ~26–28 px a 1080p) e schede non attive grigie sbiadite (in lezione 1 e 2 sono blu scuro).
- [P2 fine 25:04] MIGLIORIA · nessuna sigla finale con avviso dei diritti: dopo i compiti il video termina (nessun «Fine della lezione» né «Grazie per l'attenzione»).
- [P2 0:20–3:00] MIGLIORIA lieve · spiegone della Parte 1 solo di testo su fondo blu (ripasso argomenti 1, 3, 5 visti; 2 e 4 non campionati): nessuna immagine né mappa della Parte precedente.
VERIFICATO: P1: soste Q1–Q5 sulla scheda quiz col titolo giusto; durata Vimeo = dur_cfg; LUFS −16,1, picco −1,2; sigla ~15 s; copertina con titolo e 7 argomenti (anche quelli della P2), riquadro del docente non presente nei primi 20 s, poi 4:3 con fascia gialla; pillole scure per i 5 argomenti; approfondimenti (9:52, 51:31); mappa «Quali sono i caratteri originali delle città nel Basso Medioevo?» (domanda come titolo, legenda, costruita ramo per ramo, nodo evidenziato in giallo, testo leggibile); compiti_ap = 0 (normale). P2: soste Q6, Q7 e VF («Verifica di sbarramento») corrette; durata Vimeo = dur_cfg; LUFS −16,1, picco −1,3; apertura con «Che cosa abbiamo visto · Parte precedente» (3 min) dopo la sigla; approfondimenti (7:50, 19:20), glossario, ripasso finale, verifica, 4 compiti; nessuna pausa muta; nessuna fascia; nessun nome del docente nel piè di pagina; max 3 card; nessun numero di lezione.
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore, timbro, sottotitoli, accensione card in sincrono, lettura dei compiti, argomenti 2 e 4 dello spiegone, assenza di mappe in P2 (non si sa se il docente le ha fatte), ghost delle transizioni quiz a +2 s (dissolvenza «QUIZ · ARGOMENTO N» sovrapposta al titolo, solo transitoria).

---

RIGA: Storia III · Lez. 4 · Mondi in trasformazione · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 60:13 (verifica, domanda 2 di 10)] BLOCCANTE · nella verifica di sbarramento mostrata nel video la risposta corretta è segnata: «C · Il Regno dei Fatimidi ✓ giusta» con le altre opzioni attenuate. Le domande 1–10 compaiono in sequenza dopo la sosta VF (59:37) e probabilmente tutte con la soluzione; il brief vieta spunte/«giusta» sulle schede verifica. Da controllare le altre domande (solo 2 e 10 campionate: la 10 a 62:34 è senza segno).
- [P1 25:25] MIGLIORIA (da verificare) · fotogramma con solo sfondo blu e nessun testo, subito prima del quiz 3 (ripasso/quiz 24:41–26:48): scheda vuota o attesa dell'animazione.
- [P1 12:02] MIGLIORIA lieve · nella slide «Approfondimento Argomento 2» la terza card (5 righe) arriva fino al piè di pagina e sfiora/si sovrappone a «Pagina 12».
- [P1 28:06–30:47] MIGLIORIA lieve · slide dell'argomento 4 (pagina 25) con nessuna card accesa e stessa schermata per ~2,7 minuti (struttura.json: tratto fermo 157 s da 26:53).
VERIFICATO: soste Q1–Q6 sulla scheda quiz blu scuro col titolo giusto, VF sulla scheda «Verifica di sbarramento · Quiz»; durata Vimeo = dur_cfg; LUFS −16,0, picco −1,3; sigla ~15 s; copertina animata blu senza riquadro, poi copertina bianca con riquadro 4:3 e fascia gialla «PROF. DI STORIA»; titolo e 6 argomenti; approfondimenti per gli argomenti 2–6; pillole di ripasso; glossario («1 di 2»), ripasso finale («1 di 2»), «Fine della lezione», sigla finale con avviso dei diritti (62:54), intro «Compiti» e 4 compiti più riga finale; nessuna pausa muta, nessuna fascia, nessun nome del docente nel piè di pagina; max 3 card per slide; nessun numero di lezione; durata 64,2 min (una sola Parte, sotto i 65).
NON VERIFICATO: tagli a metà frase, sincrono labiale, voci Kore, timbro, sottotitoli, accensione card, lettura dei compiti, assenza di mappe (nessuna mappa vista: non si sa se il docente le ha fatte), pillola e approfondimento dell'argomento 1, le altre 8 domande della verifica.

---

RIGA: Storia III · Lez. 5 · L’espansione cristiana in Medio Oriente e nell’Europa nord-orientale · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 intera] MIGLIORIA · Glossario animato non rilevato: tra le mappe (~45:15) e il ripasso finale (45:44) non c'è nessuna scheda scura «Glossario» (struttura.json non ne elenca, nel foglio non compare).
- [P1 argomenti 1-3] MIGLIORIA · Non risulta nessuna «Pillola di ripasso» prima dei quiz: le schede scure sono solo sigla, titolo arg. 1, 3 approfondimenti (che confluiscono direttamente nel quiz), ripasso finale. Mancano anche le schede titolo degli argomenti 2 e 3 (rilevata solo quella dell'arg. 1 a 2:35). Da riconfermare, vedi NON VERIFICATO.
- [P1 45:15] MIGLIORIA · Le mappe (1 di 2…) sono tutte dopo il quiz 3, non dopo ogni argomento; l'intera sequenza mappe sta in ~29 s prima del ripasso finale: verificare che la mappa 2 di 2 ci sia e sia costruita ramo per ramo (nel foglio si vede solo la 1 di 2).
- [P1 46:51-48:16] MIGLIORIA · Sigla finale con avviso dei diritti non presente: dopo «Fine della lezione» (47:06) c'è l'intro «Compiti» e i 4 compiti, ma nessuna sigla finale kit (ultimi 100 s in estremi.jpg).
- [P1 0:46, 6:39, 8:54, 11:37, 13:52, 22:09, 30:07, 37:22] MIGLIORIA · Una card sola ferma oltre 60 s (85-107 s, da fermi_oltre_30s; confermato nel foglio a 9:03 e 23:08).
- [P1 28:48, 40:21, 44:54] MIGLIORIA · Sulle schede quiz, a +2 s dalla sosta, il titolo appare sdoppiato/accavallato («Le cause e la Prima CrociataCrociata», «Nord-EstNord-Est»): glitch di animazione del titolo, lieve.
- [P1 27:09, 43:15] MIGLIORIA · Immagini/carte del docente piccole (circa un terzo della slide): testo della carta illeggibile.
- [P1 17:05-19:06] MIGLIORIA · Numerazione «Pagina N» non progressiva (Pagina 8 a 17:05, Pagina 7 a 19:06; 12 a 23:08, 11 a 25:08), lieve.
VERIFICATO: sosta Q1/Q2/Q3 sulla scheda blu «QUIZ» con titolo dell'argomento giusto; VF sulla scheda «Verifica di sbarramento» (10 domande, 80%); nessuna risposta/spunta visibile; durata Vimeo = pagina (2896,85 vs 2896,8); LUFS −16,0, picco −1,5 dBTP, nessuna pausa muta, nessuna schermata ferma oltre 3 min, nome del docente solo nella fascia gialla, nessun numero di lezione, piè di pagina «STORIA III · Pagina N»; fondo bianco; riquadro 4:3 con fascia gialla e viso centrato; copertina con titolo esatto (10/10 parole) e senza riquadro prima che il docente parli (compare a 0:45); intro entro 3 min; slide con max 2-3 card, bordo giallo sulla card in corso; mappa con legenda BES in alto a destra e titolo-domanda; compiti 4 (compiti_ap=4) letti uno alla volta con bordo giallo e riga finale «Svolgi i compiti…Consegna»; ripasso finale argomento per argomento; schede in blu scuro a tutto schermo senza fasce.
NON VERIFICATO: voci Kore (qualità, pronuncia, nome del docente detto), tagli a metà frase, sincrono labiale, timbro; presenza di schede brevi (titolo arg. 2/3, pillole) non campionate dal foglio; colori BES e dimensione scritte delle mappe (troppo piccole nel foglio); sottotitoli.

---

RIGA: Storia III · Lez. 6 · I Comuni e lo scontro con l'Impero · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:40-3:19] MIGLIORIA · La copertina con l'elenco argomenti resta ferma 159 s (fermi_oltre_30s) senza il riquadro del docente (0:45, 1:13, 1:30 senza riquadro; compare solo a 3:41). 159 s è molto lungo per il solo benvenuto Kore: se in questo tratto parla il docente, il riquadro manca.
- [P1 argomenti 1-4] MIGLIORIA · Nessun «Approfondimento animato» rilevato: struttura.json non ha schede scure di approfondimento (solo titolo, pillola+quiz, sigla); nel foglio non se ne vede nessuno. Mancano anche le schede titolo degli argomenti 2, 3 e 4 (rilevata solo quella dell'arg. 1 a 3:20, 7 s).
- [P1 15:31, 26:38, 38:27, 57:32 · P2 18:40] MIGLIORIA · Dopo la sosta la scheda QUIZ resta identica nel video per circa 70-90 s (quiz scheda scura 118-127 s in struttura.json; a Q4 visibile 57:36→58:36 sempre uguale). In Lez. 5 invece dura ~6 s. Probabile tempo morto del montaggio: da confermare (audio non verificabile).
- [P1 9:40-12:06 e 13:07-14:41] MIGLIORIA · Una card sola (Obiettivo, Pagina 6) resta accesa oltre 60 s (146 s e 94 s; stessa slide a 11:04 e 13:31). Altre card sole oltre 60 s: 5:19 (104 s), 28:04 (119 s), 40:59 (172 s), 55:01 (78 s).
- [P1 28:04-30:03] MIGLIORIA · Slide Pagina 20 con nessuna card accesa a 28:17 mentre lo schermo è fermo 119 s: la card in corso non risulta accesa all'inizio della frase (da confermare con la trascrizione).
- [P1 35:39, 47:57 · P2 0:33] MIGLIORIA · Immagini del docente piccole (ritratto di Barbarossa, carta della Lega Lombarda, vedute dei Comuni): testo della carta illeggibile.
- [P2 0:20-1:17] MIGLIORIA · Spiegone di ~57 s: nei fotogrammi si vedono solo l'argomento 1 (0:33) e la mappa «Come nascono i comuni in Italia?» (0:45); non si vede nulla sugli argomenti 3 e 4 (Federico I, Lega Lombarda e pace di Costanza). Dovrebbe riassumere la Parte precedente argomento per argomento.
- [P2 16:19-17:27] MIGLIORIA · L'«Approfondimento Argomento 5» è una slide bianca con 3 card (riquadro del docente sostituito da una targhetta «APPROFONDIMENTO Argomento 5»), non un inserto animato a schermo scuro con voce Kore. Prima card con frase senza verbo principale: «I Comuni italiani estendendo il controllo sul contado…» (probabile refuso).
- [P2 20:49] MIGLIORIA · Glossario «2 DI 2» visto con tutte le voci molto sbiadite (testo quasi illeggibile in quel fotogramma); probabile dissolvenza, ma da ricontrollare. Il «1 DI 2» non si vede nel foglio.
- [P2 25:19] MIGLIORIA · «Grazie per l'attenzione» senza l'avviso dei diritti in basso (in Parte 1, 58:59, c'è); manca la sigla finale con avviso dei diritti. Intro «Compiti» di ~3,5 s non campionata (25:21 sigla in dissolvenza, 25:36 già compito 1).
- [P2 mancante] MIGLIORIA · Non risulta il «ripasso finale argomento per argomento» della lezione: dopo glossario c'è solo la mappa (21:57) e la verifica; c'è solo la pillola dell'arg. 5.
- [P2 25:36-27:01] MIGLIORIA · Testo dei compiti piccolo (circa 20 px a 720p, ~27-30 px a 1080p, al limite); i 4 compiti ci sono.
VERIFICATO: P1: Q1-Q4 sulla scheda QUIZ col titolo dell'argomento giusto; P2: Q5 sulla scheda QUIZ «Dal Comune podestarile al Comune di popolo», VF sulla scheda «Verifica di sbarramento · Quiz» (almeno 8 su 10; domande 4/8/9 nel video senza risposte segnate); nessuna spunta/«Risposta A»; durate Vimeo = pagina (3541,65/3541,6; 1621,23/1621,2); LUFS −16,1/−16,1, picco −2,0/−1,8, nessuna pausa muta, nessuna schermata ferma oltre 3 min, nome del docente solo nella fascia gialla, nessun numero di lezione, piè di pagina «STORIA III · Pagina N»; fondo bianco, schede blu scuro a tutto schermo; copertina con titolo esatto; riquadro 4:3 con fascia gialla e viso centrato; max 3 card, parole chiave ≤5; pillole di ripasso presenti (arg. 3 a 38:07, 4 a 57:21, 5 a 18:34; per arg. 1 e 2 incluse nei tratti scuri); mappe BES con legenda in alto a destra e titolo-domanda; P1 chiude con «Fine della prima parte» + «Grazie per l'attenzione» con diritti; P2 si apre dopo la sigla con scheda «Ripasso della prima parte» e copertina senza riquadro; P2 compiti 4 letti uno alla volta con bordo giallo + riga finale «Consegna».
NON VERIFICATO: voci Kore (qualità, pronuncia, nome del docente detto), tagli a metà frase, sincrono labiale, timbro; sincronia card/frase (10 punti); colori BES e dimensione scritte delle mappe nel dettaglio; contenuto audio durante la scheda quiz lunga; sottotitoli.

---

RIGA: Storia III · Lez. 7 · Le monarchie feudali e i poteri “universali” tra XI e XII secolo · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 7:53-12:24, 17:00-21:25, 23:41-28:11, 37:13-41:44, 43:59-48:30] MIGLIORIA · Schermata identica oltre 3 minuti (stessa slide, stessa card accesa, cambia solo il docente): il controllo rapido ne segnala 3 (7:30 per 3,8 min; 17:45 per 4,2 min; 25:00 per 5,0 min = slide della carta di Francia a 23:41/25:56/28:11), nel foglio se ne vedono altre due (card 1 «Regno dopo la conquista normanna» a 37:13/39:28/41:44; card 1 «Magna Charta» a 43:59/46:14/48:30). Sono anche card sole oltre 60 s.
- [P2 2:50-6:30 e 8:55-13:00] MIGLIORIA · Stessa slide e stessa card accesa a lungo: «Il progetto teocratico di Innocenzo III» a 3:11/4:28/5:45 (~3,7 min) e «La repressione» a 9:35/10:52/12:08 (≥ 2,6 min, probabilmente oltre 3): schermata uguale oltre 3 minuti, card sola oltre 60 s.
- [P1 intera · P2 intera] MIGLIORIA · Materia scritta «STORIA» e non «STORIA III» nella copertina («STORIA · VIDEOLEZIONE») e nel piè di pagina («STORIA · Pagina N») di tutte le slide bianche, compiti e spiegone; le schede quiz hanno invece «STORIA III».
- [P1 34:58, 52:43-53:23 · P2 13:25, 26:12] MIGLIORIA · Gli «Approfondimenti» sono slide bianche con 2-5 card e una targhetta «APPROFONDIMENTO» (senza riquadro del docente), non inserti animati a schermo scuro; l'immagine/carta dentro è piccola (34:58, 13:25, 26:12) e illeggibile.
- [P1 53:43-53:53 · P2 mancante] MIGLIORIA · Il ripasso dell'argomento 2 (P1) è una tabella su scheda bianca «RIPASSO» dopo la scheda scura «PILLOLA DI STORIA» (53:33): scheda di ripasso bianca. Ripasso dell'arg. 1 a 35:26 solo di 5 s.
- [P1 23:41-28:11, 32:42 · P2 17:15, 24:55] MIGLIORIA · Carte del docente incluse nella slide piccole: testo e legenda illeggibili.
- [P2 29:01] MIGLIORIA · La scheda della verifica usa un grafico diverso dal resto (fondo stellato con punto interrogativo e pulsante «play» non cliccabile) e la scritta «Rispondi · premi Check · poi Continua» contiene una parola inglese («Check»); nelle altre lezioni è «Controlla».
- [P2 29:01-30:40] MIGLIORIA · Sigla finale con l'avviso dei diritti assente: dopo la verifica si passa direttamente ai compiti (29:15), senza «Grazie per l'attenzione»; intro «Compiti» di ~3,5 s non vista (29:15 è già il compito 1). I 4 compiti e la riga «Consegna» ci sono.
- [P2 27:29, 29:15-30:38] MIGLIORIA · Elemento sbiadito/illeggibile in alto a destra (riga azzurra con testo quasi invisibile) su scheda Glossario e su scheda Compiti.
- [P2 24:55-27:29] MIGLIORIA · Numerazione pagina non progressiva (Pagina 12 a 17:15 e 24:55, Pagina 9 a 18:32, Pagina 11 a 26:12, Pagina 12 a 27:29), lieve.
VERIFICATO: P1: Q1 e Q2 sulla scheda QUIZ col titolo giusto (Regno di Francia; monarchia inglese); P2: Q3, Q4 sulla scheda QUIZ giusta, VF sulla scheda «Verifica» (10 domande, 80%); nessuna risposta/spunta visibile; durate Vimeo = pagina (3248,62/3248,57; 1840,98/1840,93); LUFS −16,0/−16,0, picchi −3,4/−3,1, nessuna pausa muta, nome del docente solo nella fascia gialla, nessun numero di lezione, nessun nome del docente nel piè di pagina; fondo bianco; riquadro 4:3 con fascia gialla e viso centrato; copertina P1 con titolo esatto senza riquadro prima dei 0:45; intro < 3 min (0:37-3:30); max 3 card, parole chiave ≤ 5; P1 chiude con sigla «Grazie per l'attenzione» con avviso dei diritti; P2 apre dopo la sigla con lo spiegone («Ripasso della parte precedente»: argomento 1 Francia e 2 monarchia inglese, con immagini); P2 ha glossario («Le parole da ricordare»), riepilogo finale (4 argomenti), 4 compiti letti uno per volta con bordo giallo e riga «Svolgi i compiti…Consegna». Nessuna mappa concettuale del docente in questa lezione (solo carte): non applicabile.
NON VERIFICATO: voci Kore (qualità, pronuncia, nome del docente detto), tagli a metà frase, sincrono labiale, timbro; sincronia card/frase; sottotitoli; contenuto della verifica (10 domande); colori BES (nessuna mappa); presenza dell'intro «Compiti» di 3,5 s.

---

RIGA: Storia III · Lez. 8 · La crisi del Trecento · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 3:15-7:00 e 12:45-16:30] MIGLIORIA · Schermata identica oltre 3 minuti (segnalata dal controllo rapido: 3:15 per 3,8 min e 12:45 per 3,8 min); nel foglio stessa slide e stessa card accesa a 3:19 e 5:32 («Il contesto»), e lunga permanenza sulle card di «Instabilità militare» (14:23, 16:36). Sono anche card sole oltre 60 s.
- [P1 intera] MIGLIORIA · Materia scritta «STORIA» e non «STORIA III» nel piè di pagina («STORIA · Pagina N», «STORIA · VIDEOLEZIONE» sulla copertina) di tutte le slide bianche; le schede quiz hanno invece «STORIA III».
- [P1 51:18] MIGLIORIA · Scheda «Verifica finale»: grafica diversa (fondo stellato, punto interrogativo, pulsante «play» non cliccabile, etichetta «PAUSA DEL VIDEO · QUIZ») e testo «Rispondi · premi Check · poi Continua» con la parola inglese «Check».
- [P1 argomento 3 (~38:40)] MIGLIORIA · Nessuna scheda titolo scura per l'argomento 3 «Gli effetti della peste»: si passa direttamente alla slide (38:44); struttura.json ha le schede titolo di arg. 1 (3:05) e arg. 2 (21:01) ma non la terza.
- [P1 29:53] MIGLIORIA · Infografica della diffusione della peste (diffusione del contagio) piccola nella slide: legenda e testo illeggibili.
- [P1 36:31] MIGLIORIA · Mappa dell'argomento 2 vista solo in costruzione (central + 3 riquadri) a 36:31; la pillola parte a 36:47: da confermare che la mappa completa resti ferma 4 s. La mappa ha titolo-domanda «Quali sono gli effetti dell'epidemia di peste?» ma è etichettata «MAPPA · ARGOMENTO 2» mentre tratta gli effetti (argomento 3).
VERIFICATO: Q1, Q2, Q3 sulla scheda QUIZ col titolo giusto (Le cause della crisi; La peste nera; Gli effetti della peste); VF sulla scheda «Verifica finale · La crisi del Trecento» (10 domande, 80%); nessuna risposta/spunta; durata Vimeo = pagina (3188,12/3188,07); LUFS −16,0, picco −1,6, nessuna pausa muta, nome del docente solo nella fascia gialla, nessun numero di lezione, piè di pagina senza il nome del docente; fondo bianco, schede blu scuro a tutto schermo; copertina con titolo esatto (5/5 parole) e senza riquadro all'inizio (compare a 0:45); riquadro 4:3 con fascia gialla e viso centrato; max 3 card, parole chiave ≤5; approfondimenti animati a schermo scuro per tutti e 3 gli argomenti (12:11, 31:38, 41:49) con voce narrante; pillole di ripasso presenti per i 3 argomenti (20:06, 36:47, 47:36); glossario animato («Le parole della lezione», 49:48); sigla finale con avviso dei diritti (51:28); 4 compiti (numerati, bordo giallo) e riga «Consegna».
NON VERIFICATO: voci Kore (qualità, pronuncia, nome del docente detto), tagli a metà frase, sincrono labiale, timbro; sincronia card/frase; sottotitoli; durata dell'intro Compiti (3,5 s); dimensione precisa delle scritte nelle mappe; ripasso finale argomento per argomento e mappa finale della lezione (non ho trovato nessuna scheda «Ripasso finale»; a 47:36-50:57 c'è pillola+quiz+glossario ma non so se contenga il ripasso finale).

---

RIGA: Storia dell'arte V · Lez. 1 · Il Neoclassicismo · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 39:12] MIGLIORIA · nell'approfondimento «Il Teatro alla Scala» la sesta riga («Inaugurazione nel 1778 con L'Europa riconosciuta di Salieri») esce dal fondo della slide e finisce tagliata sotto il piè di pagina.
- [P1 12:29] MIGLIORIA · la card parla delle figure umane di Piranesi ma l'immagine è il dipinto di Hackert (Goethe al Colosseo), già usato a 10:49 e 14:08: immagine non esattamente quella detta dal docente (non è un'opera di altro argomento).
- [P2 38:27] MIGLIORIA (da confermare) · nella mappa finale «Che cos'è il Neoclassicismo?» la freccia grande parte da un punto vuoto sotto il titolo, senza il riquadro di partenza (concetto centrale pesca non visibile); fotogramma a metà costruzione, quindi può essere solo l'animazione: da riguardare a mappa completa. Legenda BES in alto a destra presente.
- [P2 39:36-40:50] MIGLIORIA lieve · i compiti 3 e 4 sono blocchi lunghi (5 righe, caratteri piccoli nel 720p), ma sono le parole del docente lette dalla voce.
VERIFICATO (P1): soste Q1 (19:56), Q2 (28:44), Q3 (39:54) tutte sulla scheda blu QUIZ col titolo giusto; durata video = pagina (2397 s); LUFS −16,5, picco −1,6; nessuna pausa muta, nessuna scheda con fasce, nome docente non nel piè di pagina (solo «STORIA DELL'ARTE V · Pagina N»); fondo bianco; riquadro 4:3 con fascia gialla, viso centrato; copertina senza docente all'inizio, titolo «Il Neoclassicismo»; per ogni argomento approfondimento animato e pillola di ripasso blu scura; nessuna card sola oltre 60 s (fermi max 56 s); nessuna scheda bianca vuota; nessun numero di lezione; immagini delle opere coerenti con gli argomenti (Colosseo, Boullée, Soufflot Pantheon, Piermarini, Kedleston, Brandeburgo, Walhalla).
NON VERIFICATO (P1): durata dell'introduzione del docente sulla copertina (≤3 min: il docente compare tra 0:45 e 1:30, la slide «Argomenti» a 4:09 e il titolo del 1° argomento a 4:59, momento del passaggio non visibile); schede titolo degli argomenti 2 e 3 (struttura.json rileva solo quella a 4:59; nelle altre lezioni compaiono subito dopo il quiz, quindi probabilmente presenti); mappe del docente (nessuna nella Parte, non si sa se il docente ne ha fatte); voci Kore, tagli a metà frase, sincrono, sottotitoli; spiegone (non richiesto in P1).
VERIFICATO (P2): soste Q4 (16:28), Q5 (34:54) sulla scheda QUIZ col titolo giusto; VF (39:07) sulla scheda «Verifica finale · Verifica di sbarramento» (10 domande, 80%); durata video = pagina (2461 s); LUFS −16,4, picco −1,1; nessuna pausa muta, nessuna fascia, nome docente non nel piè di pagina; spiegone «Ripasso della parte precedente» dopo la sigla; schede titolo/pillola/ripasso finale blu; glossario; ripasso finale argomento per argomento; mappa finale con legenda; sigla finale con avviso dei diritti; compiti 1-4 e riga finale «Svolgi i compiti… Consegna»; nessun numero di lezione; immagini coerenti con i titoli (Winckelmann, Canova, David, Ingres); la pagina HTML contiene 2 approfondimenti (non campionati nel foglio).
NON VERIFICATO (P2): mappa finale completa (un solo fotogramma, a metà costruzione); intro «Compiti» di ~3,5 s con jingle (non distinguibile); pillola dell'argomento 5; nome del docente nelle voci Kore; voci, tagli, sincrono, sottotitoli.

---

RIGA: Storia dell'arte V · Lez. 2 · Il Romanticismo · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 3:49] MIGLIORIA (da confermare) · sulla slide «Gli argomenti di oggi» la card «5 Preraffaelliti, Arts and Crafts e Neogotico» compare in alto, sopra il titolo e sotto il logo, mentre il resto dell'elenco non si vede: sembra la lista fotografata a metà animazione o fuori posto.
- [P1 49:44] MIGLIORIA · «I ritratti degli alienati»: l'immagine dei cinque ritratti (Géricault) contiene piccole didascalie incorporate sotto i primi tre quadri, illeggibili: immagine presa da una pagina/schermata, non pulita.
- [P1 54:50-57:23] MIGLIORIA lieve (da confermare) · «Hayez: ritratto e sentimento»: la tela di destra (La meditazione) appare slavata/scolorita rispetto a quella di sinistra.
- [P1 20:03, 32:19, 44:43, 61:00] MIGLIORIA lieve · sulle schede quiz il piè di pagina dice «STORIA DELL'ARTE» e non la materia esatta «Storia dell'arte V» (come nelle slide). Vale anche per P2 (10:26).
- [P2 15:10-16:33] MIGLIORIA · nella scheda dei compiti l'etichetta «COMPITI · IL ROMANTICISMO» in alto a sinistra si sovrappone al logo Telesio; testo dei compiti piccolo rispetto allo spazio vuoto della scheda.
- [P2 fine] MIGLIORIA · manca la sigla finale con l'avviso dei diritti: dopo la verifica (14:51) si passa direttamente ai compiti e il video termina sul compito 4 e sulla riga «Svolgi i compiti…» (l'avviso dei diritti c'è solo alla fine di P1). Intro «Compiti» di ~3,5 s: a 14:55 c'è un fotogramma quasi nero con scritta sfumata, non distinguibile.
VERIFICATO: P1: soste Q1 20:03, Q2 32:19, Q3 44:43, Q4 61:00 tutte su scheda blu QUIZ col titolo giusto; P2: Q5 10:26 su QUIZ giusto, VF 14:49 sulla scheda «VERIFICA FINALE · 10 domande · 80%»; durate video = pagina (P1 3672 s, P2 996 s); LUFS −16,4/−16,3, picchi −1,0/−1,7; nessuna pausa muta, nessuna scheda con fasce, nessun nome docente nel piè di pagina (solo nella fascia gialla); fondo bianco, riquadro 4:3 con viso centrato; copertina animata senza docente, il docente compare a 1:16, elenco argomenti a ≤3:49 (introduzione ≈2,5 min); P1 chiude con «FINE DELLA PARTE 1» e sigla/avviso dei diritti; P2 si apre con lo spiegone «Rivediamo insieme gli argomenti» con le immagini di P1; ogni argomento ha scheda titolo, slide, pillola di ripasso blu e quiz; approfondimenti presenti (Stourhead, Zattera della Medusa, ritratti degli alienati, Libertà, Bacio, Casa rossa); glossario, ripasso finale argomento per argomento, mappa finale del docente con titolo-domanda, legenda in alto a destra e colori BES (pesca, celeste, paglierino, menta) costruita ramo per ramo; compiti 1-4 con riga finale «Consegna»; nessun numero di lezione; immagini coerenti con i titoli (Goethe/Tischbein, Friedrich, Goya, Constable, Turner, Géricault, Delacroix, Hayez, Rossetti/Millais, Westminster); card ≤3 per slide; nessuna card sola oltre 60 s (fermo max 84 s solo sulla copertina dell'introduzione).
NON VERIFICATO: mappa finale completa a riposo e sua durata (4 s); mappe per argomento (non risultano nella pagina); voci Kore e nome del docente detto da Kore, tagli a metà frase, sincrono, sottotitoli; intro «Compiti» di P2.

---

RIGA: Storia dell'arte V · Lez. 3 · Il Realismo · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P1 39:52-41:44] BLOCCANTE · la slide intitolata «La Mole Antonelliana» (e la parola chiave «Mole Antonelliana») mostra la foto di un palazzo neogotico rosa con portico e piccola torre, che sembra il Caffè Pedrocchi/Pedrocchino di Padova, non la Mole di Torino (alta torre con guglia); la card accanto parla di «muratura e tiranti in ferro… altissima guglia». Immagine di un'altra opera rispetto al titolo; la stessa foto compare anche a 42:50 nell'approfondimento «Nell'800 l'Italia cambia». Nessuna didascalia con nome dell'opera.
- [P1 4:38] MIGLIORIA · approfondimento «Il Realismo nasce in un mondo che cambia in fretta»: l'immagine (dipinto di Daumier, a quanto pare) è piccola, in basso a destra, con tutto il resto dello schermo vuoto; immagine piccola/poco leggibile.
- [P1 0:20-1:30] MIGLIORIA lieve · sulla copertina l'elenco ARGOMENTI è in un riquadro con testo molto piccolo (circa 20 px nel 720p) e molto spazio vuoto; titolo cover «Il Realismo» a posto.
- [P1 9:15, 21:43, 44:23; P2 18:22, 31:59] MIGLIORIA lieve · sulle schede quiz il piè di pagina dice «STORIA DELL'ARTE» invece della materia esatta «Storia dell'arte V».
- [P2 33:01] MIGLIORIA · «Ripasso finale della lezione» è su fondo bianco (3 card), non in blu scuro a tutto schermo come le altre schede di ripasso/riepilogo.
- [P2 fine] MIGLIORIA · manca la sigla finale con l'avviso dei diritti dopo la verifica: dopo la scheda «FINE · Il Realismo · Alla fine: i compiti» (33:48) vengono i compiti e il video termina sulla riga «Svolgi i compiti… Consegna» (l'avviso dei diritti c'è solo alla fine di P1, a 44:28).
- [P2 16:52] MIGLIORIA (da confermare) · mappa «Che cos'è il Realismo in Francia?»: scritte al limite del minimo (circa 30 px a 1080p) e miniature delle opere molto piccole dentro la mappa; il resto della mappa è leggibile, con legenda in alto a destra e colori BES.
VERIFICATO: P1: soste Q1 9:15, Q2 21:43, Q3 44:23 su scheda blu QUIZ col titolo giusto; P2: Q4 18:22, Q5 31:59 su QUIZ giusti, VF 33:36 sulla scheda «Verifica finale · Storia dell'arte V · Il Realismo» (80%); durate = pagina (P1 2671 s, P2 2114 s); LUFS −16,3/−16,4, picchi −1,9/−1,9; nessuna pausa muta, nessuna scheda con fasce, nome docente non nel piè di pagina; fondo bianco; riquadro 4:3 con fascia gialla e viso centrato; copertina senza docente fino a 0:20, docente poi dal ≈0:45; P1: pillole di ripasso blu e approfondimenti presenti, termina con quiz e avviso dei diritti; P2: spiegone con gli argomenti 1-3 e immagini di P1, mappe del docente (Francia e Italia) con legenda e colori BES costruite ramo per ramo, compiti 1-4 letti uno alla volta con bordo giallo, riga finale «Consegna», niente numero di lezione, nome del docente non nelle schede; immagini coerenti con i titoli: Crystal Palace, Étoile/Haussmann, Galleria Vittorio Emanuele II, Brighton Pavilion, Opéra Garnier, Millet, Courbet, Daumier, Fattori, Signorini; card ≤3 per slide; nessuna card sola oltre 60 s (massimo 61 s a 2:12 in P2, al limite).
NON VERIFICATO: glossario in P2 (non compare nel foglio; il tratto scuro 32:05-32:44 indicato da struttura.json potrebbe contenerlo); schede titolo degli argomenti 2, 3 e 5 (struttura.json rileva solo la prima di ogni Parte); intro «Compiti» di ~3,5 s con jingle; mappa finale a riposo (a 33:33 sembra con fondo azzurro-grigio, probabilmente una dissolvenza); voci Kore e nome del docente detto da Kore, tagli a metà frase, sincrono, sottotitoli.

---

RIGA: Storia dell'arte V · Lez. 4 · L'Impressionismo · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 2:43-19:03] MIGLIORIA · schermata praticamente ferma per molto tempo: la slide «Parigi, la capitale del cambiamento» (Pagina 4) resta identica da 2:43 a ~10:00 (stessa card «Nuovi spazi di socialità» accesa a 4:32, 6:21 e 8:09 = oltre 3,5 min) e la slide Pagina 7 da 11:47 a 19:03 (card «La rivoluzione della fotografia» accesa a 15:25, 17:14 e 19:03 = oltre 3,5 min). Struttura.json ha segmenti «fermi» di 40-50 s quasi contigui (436→771 s e 784→1187 s) ma il controllo rapido non li somma; nessuna immagine per ~17 minuti nell'argomento 1.
- [P2 47:08-47:23] MIGLIORIA (da confermare) · mappa finale «Che cos'è l'Impressionismo?»: nei due fotogrammi la mappa è ingrandita e tagliata sui bordi (riquadri tagliati a sinistra, in alto e in basso, es. «…ghesia parigina», «…rimateriche»); la mappa intera non si vede in nessun fotogramma, quindi non si può confermare che resti ferma intera 4 s. Legenda BES in alto a destra presente, scritte grandi.
VERIFICATO: P1: soste Q1 23:15 (Parigi) e Q2 43:25 (L'inizio dell'arte moderna e la prima mostra) su scheda blu QUIZ col titolo giusto; P2: Q3 19:35, Q4 26:02, Q5 33:17, Q6 40:13, Q7 44:24 tutte su QUIZ col titolo giusto, VF 47:35 sulla scheda «Verifica finale · Verifica di sbarramento» (10 domande, 80%); durate = pagina (P1 2613 s, P2 2929 s); LUFS −16,4/−16,3, picchi −1,8/−1,9; nessuna pausa muta, nessuna fascia, nome docente non nel piè di pagina; fondo bianco; riquadro 4:3 con fascia gialla e viso centrato; copertina animata senza docente (0:20), docente dopo ≈0:30, introduzione ≈2 min; dopo ogni quiz compare la scheda titolo dell'argomento successivo; pillole di ripasso blu per ogni argomento; approfondimenti animati presenti (Parigi diventa una metropoli, Impressione soleil levant, Gare Saint-Lazare, Degas, Pittrici e italiani); P1 chiude con «Ci vediamo nella seconda parte»; P2 si apre con lo spiegone «Prima di cominciare, ripassiamo» (immagini di P1: Caillebotte, Monet); glossario, ripasso finale, mappa finale, VF, sigla finale con avviso dei diritti, compiti 1-4 e riga «Consegna»; nessun numero di lezione; immagini coerenti con i titoli (Caillebotte, Pissarro, Monet, Manet Colazione/Olympia/Folies-Bergère, Rouen, Gare Saint-Lazare, Renoir canottieri/Moulin de la Galette, Degas, Morisot); piè di pagina quiz con materia esatta «Storia dell'arte V».
NON VERIFICATO: mappa finale completa e costruita ramo per ramo (solo 2 fotogrammi parziali; nessuna mappa per singolo argomento nella pagina); intro «Compiti» di ~3,5 s; nome del docente detto da Kore; voci, tagli a metà frase, sincrono, sottotitoli.

---

RIGA: Storia dell'arte V · Lez. 5 · Oltre l’Impressionismo · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P1 audio] BLOCCANTE (al limite) · il controllo rapido dà ESITO «DA CORREGGERE»: picco −0,5 dBTP contro il massimo −1 dBTP (LUFS −16,0 in regola). Scarto di soli 0,5 dB sul video Vimeo 720p, che potrebbe derivare dalla ricodifica AAC di Vimeo: se sul file originale il picco è ≤ −1 il difetto cade; da riverificare sull'originale prima di decidere.
- [P2 fine] MIGLIORIA · manca la sigla finale con l'avviso dei diritti: dopo la scheda «Verifica finale» (16:47) si passa ai compiti e il video termina sulla riga «Svolgi i compiti… Consegna» (18:42). Intro «Compiti» presente solo come scheda «Il compito per te» a 17:04.
- [P2 16:00] MIGLIORIA · mappa «Che cos'è il Post-Impressionismo?»: legenda BES in alto a destra e colori giusti, ma la mappa usa solo il terzo superiore dello schermo (resto vuoto) e le scritte sono piccole (circa 30 px a 1080p, sotto i 34 px richiesti).
- [P2 14:26] MIGLIORIA (da confermare) · glossario «Le parole da ricordare»: sei voci in due colonne con definizioni in carattere molto piccolo (circa 17-18 px nel 720p), sotto la soglia di 20 px, con molto spazio libero in basso.
- [P1 23:01, 35:04, 44:49, 56:00; P2 8:46, 13:48] MIGLIORIA lieve · sulle schede quiz il piè di pagina dice «STORIA DELL'ARTE» invece della materia esatta «Storia dell'arte V».
VERIFICATO: P1: soste Q1 23:01, Q2 35:04, Q3 44:49, Q4 56:00 su scheda blu QUIZ col titolo giusto; P2: Q5 8:46, Q6 13:48 su QUIZ giusti, VF 16:44 sulla scheda «Verifica finale» (dieci domande, 80%); durate = pagina (P1 3367 s, P2 1125 s); LUFS −16,0/−16,1, picco P2 −1,1; nessuna pausa muta, nessuna scheda con fasce, nome docente non nel piè di pagina; fondo bianco; riquadro 4:3 con fascia gialla e viso centrato; copertina senza docente fino a 0:20, introduzione ≈2,5 min; P1: ogni argomento ha slide, approfondimento animato dark e ripasso, quiz; P2 si apre con lo spiegone «Che cosa abbiamo visto nella Parte precedente» con le immagini di P1 (Béraud, Van Gogh, Seurat); glossario, ripasso finale, mappa del docente, verifica, compiti 1-4 con «Il compito per te» e riga «Consegna»; nessun numero di lezione; immagini coerenti con i titoli (Béraud, Seurat, Gauguin, Van Gogh, Cézanne, Rodin, Medardo Rosso); nessuna schermata ferma oltre 60 s (fermi_oltre_30s vuoto).
NON VERIFICATO: costruzione ramo per ramo della mappa (un solo fotogramma); intro «Compiti» di ~3,5 s con jingle; nome del docente detto da Kore; voci, tagli a metà frase, sincrono, sottotitoli; picco audio sull'originale.

---

RIGA: Storia dell'arte V · Lez. 6 · Simbolismo e Art Nouveau · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 intero] BLOCCANTE · durata del video Vimeo (3505,6 s = 58:25) diversa dalla pagina (3332,5 s = 55:32): +173 s. Le soste non cadono più sulle schede giuste (vedi sotto): video e pagina non sono la stessa versione.
- [P1 11:03, 20:30] BLOCCANTE · le soste Q1 e Q2 cadono sulla scheda «PILLOLA DI RIPASSO» (Il contesto; Francia e Belgio), non sulla scheda blu «QUIZ».
- [P1 31:31, 41:19, 47:59] BLOCCANTE · le soste Q3, Q4, Q5 cadono su slide di approfondimento (Il bacio di Klimt, Sagrada Família, Guaranty Building), non sulla scheda QUIZ.
- [P1 53:51] BLOCCANTE · la sosta VF cade sulla mappa «Che cos'è l'Art Nouveau?», non sulla scheda «Verifica finale / Verifica di sbarramento» (che nel video compare solo a ≈56:32).
- [P1 54:23 e 56:28] BLOCCANTE · le due mappe del docente («Che cos'è l'Art Nouveau?» e «Come si sviluppa l'Art Nouveau?») sono mostrate intere in un unico fotogramma con scritte minuscole (circa 4-6 px nel 720p): illeggibili, ben sotto i 34 px; nel resto della sequenza (52:20, 54:46) la mappa è ingrandita e tagliata sui bordi (riquadri «…ighe», «…bleschule» non completi).
- [P1 54:22 (4,3 s) e 56:27 (3,9 s)] MIGLIORIA · due pause mute tra 2,5 e 5 s sulle mappe (il controllo rapido dà ESITO «DA CORREGGERE»).
- [P1 15:49, 13:23 ecc.] MIGLIORIA lieve · diverse slide con una sola immagine e una didascalia isolata lontano dall'immagine (13:23, 27:59, 30:25); nessun difetto di sovrapposizione.
VERIFICATO: LUFS −16,4, picco −1,0; nessuna scheda con fasce; nome docente non nel piè di pagina; fondo bianco; riquadro 4:3 con fascia gialla; copertina senza docente a 0:20, docente da ≈1:00, slide «Argomenti della lezione» a 3:39 (introduzione <3 min); pillole di ripasso blu; glossario (49:54); sigla finale con avviso dei diritti (56:45); compiti 1-4 letti uno alla volta con bordo giallo e riga finale «Consegna»; nessun numero di lezione; immagini coerenti con i titoli (Bouillon Julien, Moreau, Guimard, Horta, Secessione, Klimt, Beardsley, Gaudí, Sullivan).
NON VERIFICATO: schede QUIZ vere e VF del video (le soste non ci cadono, quindi non si sa dove siano); nome del docente detto da Kore; voci, tagli a metà frase, sincrono, sottotitoli; spiegone non richiesto (una sola Parte).

---

RIGA: Storia dell'arte V · Lez. 7 · Le Avanguardie a Parigi · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 intero] BLOCCANTE · durata del video Vimeo (3339,7 s = 55:40) diversa dalla pagina (3201,8 s = 53:22): +138 s. Video e pagina non sono la stessa versione e le soste sono sfasate.
- [P1 8:51, 17:27, 22:44] BLOCCANTE · le soste Q1, Q2, Q3 cadono sulla scheda «PILLOLA DI RIPASSO» (Il nuovo volto di Parigi; Matisse e i Fauves; L'evoluzione di Matisse), non sulla scheda blu «QUIZ».
- [P1 29:18] BLOCCANTE · la sosta Q4 cade sull'approfondimento «Picasso e Braque».
- [P1 37:11] BLOCCANTE · la sosta Q5 cade sulla mappa «Che cos'è il Cubismo?».
- [P1 41:28, 49:38] BLOCCANTE · le soste Q6 e Q7 cadono su slide del docente (Il Cubismo dei Salons, Fuori dai gruppi), non sulla scheda QUIZ (la scheda QUIZ del Cubismo dei Salons compare più tardi, a ≈42:54, con il testo ancora in dissolvenza).
- [P1 51:53] BLOCCANTE · la sosta VF cade sul glossario («Parole chiave · Glossario»), non sulla scheda «Verifica finale / Verifica di sbarramento».
- [P1 fine] MIGLIORIA · manca la sigla finale con l'avviso dei diritti: dopo la mappa finale (53:59) c'è la scheda «COMPITI» (54:14) e i compiti; il video termina sulla riga «Svolgi i compiti… Consegna» (55:37).
- [P1 42:54] MIGLIORIA lieve · scheda QUIZ con il piè di pagina «STORIA DELL'ARTE» invece di «Storia dell'arte V».
VERIFICATO: LUFS −16,2, picco −1,0; nessuna pausa muta, nessuna scheda con fasce, nome docente non nel piè di pagina; fondo bianco; riquadro 4:3 con fascia gialla e viso centrato; copertina animata senza docente (0:20), docente da ≈0:45, elenco argomenti, introduzione <3 min; pillole di ripasso blu, approfondimenti animati (Petit Palais, Picasso e Braque, fasi del Cubismo), mappe del docente («Che cos'è il Cubismo?» con legenda e colori BES; «Che cosa sono le Avanguardie?» intera e leggibile), glossario, riepilogo finale, compiti 1-4 letti uno alla volta e riga «Consegna»; nessun numero di lezione; immagini coerenti con i titoli (Matisse, Picasso, Braque, Chagall, Petit Palais).
NON VERIFICATO: dove cadano nel video le vere schede QUIZ e VF; mappa costruita ramo per ramo; nome del docente detto da Kore; voci, tagli a metà frase, sincrono, sottotitoli.

---

RIGA: Storia dell'arte V · Lez. 8 · L'Espressionismo nordico · Parti: 2 · ESITO: MIGLIORIE
DIFETTI:
- [P1 17:55-30:57] MIGLIORIA · L'argomento 2 (Vienna, le Secessioni) non ha un approfondimento animato (dopo l'approfondimento «Tante relazioni superficiali» dell'arg. 1 la scheda scura successiva è già la pillola dell'arg. 2, a 30:57). Il foglio mostra 25:19–29:43 solo slide del docente.
- [P2 ~24:14-25:37] MIGLIORIA · La sigla finale con l'avviso dei diritti non si vede: dalla Verifica finale (24:14) si passa direttamente all'intro «Compiti» (24:29); l'ultimo fotogramma è la card «Svolgi i compiti qui sotto…». I compiti ci sono (4, uno alla volta con bordo giallo).
- [P2 22:58-24:03] MIGLIORIA · La mappa «Che cos'è l'Espressionismo?» è divisa in due schermate: a 22:58 il ramo «cos'è/stile/precursori/artisti», a 24:03 solo il ramo «movimenti» (Cavaliere Azzurro / Nuova Oggettività) senza il nodo centrale ESPRESSIONISMO. La mappa intera non resta mai ferma 4 s (anche a 23:59 si vede solo la seconda metà). Da confrontare con la mappa del docente: se è unica, va unita.
- [P2 1:36 circa] MIGLIORIA (da verificare) · Lo «spiegone» iniziale dura circa 1 min 15 s (0:20–1:36); dal foglio si vedono solo Simmel/Freud, «67 milioni» e Cinque donne per la strada: non è chiaro che copra tutti e quattro gli argomenti della Parte 1 con le sue immagini e mappe. Etichetta della scheda «APPROFONDIMENTO · Ripasso» (0:20).
VERIFICATO: Soste P1 (Q1–Q4) tutte sulla scheda QUIZ col titolo giusto; P2 (Q5, Q6 su scheda QUIZ, VF sulla scheda «Verifica finale/Sbarramento»). Nessuna risposta visibile sulle schede quiz. Durata video = dur_cfg in entrambe (3171 s e 1539 s). LUFS −16,2/−16,1, picco −1,0/−1,2 dBTP, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda bianca. Fondo bianco, schede blu scuro a tutto schermo, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia gialla, viso centrato; nell'introduzione animata (0:20–0:45) il riquadro non c'è e compare solo con la voce. Copertina con titolo esatto «L'Espressionismo nordico» e 6 argomenti. Immagini coerenti con i titoli (La bambina malata, L'urlo, Pubertà, Potsdamer Platz, Strada a Berlino, Cinque donne, Grandi cavalli azzurri, Piccoli cavalli gialli, Impressione III, Improvvisazione 28, Composizione VII, Senecio, Macchina per cinguettare, La sposa del vento, Autoritratto nudo, L'abbraccio): nessuna opera di un altro argomento. Max 3 card per slide. Legenda BES in alto a destra con 5 colori sulla mappa; costruita per rami. Glossario, ripasso finale, verifica e compiti presenti in P2; spiegone presente a inizio P2. Nessun numero di lezione visibile. Pillole arg. 2-5 e quiz di tutti gli argomenti presenti.
NON VERIFICATO: Tagli a metà frase del docente, timbro e sincrono labiale, qualità/pronuncia delle voci Kore (nomi tedeschi), nome del docente detto in voce, sottotitoli; pillola dell'arg. 1 e dell'arg. 6 (tra approfondimento e quiz non campionate); ripasso finale completo sui 6 argomenti (nel foglio si vedono solo 3 righe); assenza o meno di mappe del docente per gli argomenti 1-6 in P1 (nessuna mappa in P1: non si sa se il docente ne ha fatte); sigla finale (potrebbe cadere fra due fotogrammi campionati); nitidezza reale delle immagini (video 720p).

---

RIGA: Storia dell'arte V · Lez. 9 · Italia: dal Divisionismo al Futurismo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 intero] MIGLIORIA (da verificare) · Scarto di soli 3 s: può essere un'arrotondamento della pagina, ma controlla che il file su Vimeo sia l'ultimo. Durata del video Vimeo 3795,65 s (63:15) diversa dalla durata della pagina 3798,8 s (63:19): scarto 3,15 s (dur_uguale = False). Il video caricato non è quello della pagina.
- [P1 61:50-63:15] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dalla Verifica finale (61:50) si passa all'intro «Compiti» (62:05) e i compiti chiudono il video. I 4 compiti ci sono, uno alla volta col bordo giallo, con la riga finale «Svolgi i compiti qui sotto e premi Consegna…».
- [P1 27:40 e 61:35] MIGLIORIA · Le due mappe sono sparse: «Che cos'è il Futurismo italiano?» a ~27:40 (argomento 2) e «Che cos'è il Divisionismo?» a 61:35, dopo il glossario e prima della Verifica, cioè lontana dal suo argomento (1) e al posto della mappa finale della lezione. Per l'argomento 3 e 4 nessuna mappa (non si sa se il docente ne ha fatte). Nella mappa Divisionismo le scritte appaiono piccole (stimate attorno a 26-30 px a 1080p, sotto i 34 richiesti; non misurabile con certezza dal 720p) e la legenda è minuscola.
- [P1 43:29-48:45] MIGLIORIA · Le slide «Giacomo Balla» e «Bambina che corre sul balcone» sono solo testo: nessuna immagine dell'opera, mentre il docente la cita («come vedete anche in slide»).
- [P1 0:20] MIGLIORIA · La copertina (0:20-1:30) è su fondo bianco con elenco argomenti in caratteri piccoli, non una scheda blu scura come nelle altre lezioni (es. lez. 8); fra 1:30 e 1:36 «Gli argomenti di oggi» senza riquadro docente: coerente con l'introduzione animata, da confermare.
VERIFICATO: Soste Q1–Q4 su scheda QUIZ col titolo dell'argomento giusto; VF su scheda «Verifica finale» (61:54). Nessuna risposta visibile sulle schede quiz. LUFS −16,0, picco −1,2 dBTP, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda bianca oltre 2 s, nessuna schermata ferma oltre 3 min. Fondo bianco; schede ripasso/quiz/approfondimento/verifica/compiti in blu scuro a tutto schermo; piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia gialla, viso centrato; nessun riquadro docente nella copertina animata fino a 0:45. Titolo copertina esatto «Italia: dal Divisionismo al Futurismo». Max 3 card per slide. Immagini coerenti con i titoli (Quarto Stato/Specchio della vita, La città che sale, Stati d'animo, Quelli che restano, Forme uniche della continuità nello spazio, La corsa di Dottori). Approfondimenti (Quarto Stato, Manifesto, Forme uniche) e pillole degli argomenti 1-3 presenti; glossario, verifica, compiti (4) presenti. Nessun numero di lezione.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono labiale, voci Kore e pronunce, nome docente detto in voce, sottotitoli; approfondimento e pillola dell'argomento 4 (nel foglio non campionati, forse nel blocco scuro 57:50-61:29); ripasso finale argomento per argomento (non visto); mappa finale completa; sigla finale (potrebbe cadere fra due fotogrammi); nitidezza reale delle immagini.

---

RIGA: Storia dell'arte V · Lez. 10 · Le Avanguardie russe e Bauhaus · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 44:55-46:40] MIGLIORIA · I compiti sono su una pagina bianca (non scheda blu scura) con tutti e 4 i compiti in fila, testo lungo e piccolo (muro di testo, ~3 righe per compito), uno acceso in giallo alla volta. Manca l'intro «Compiti» di ~3,5 s con jingle: dalla Verifica finale (44:30) si va direttamente alla pagina compiti (44:55). La riga finale a 46:33 è una barretta gialla «Svolgi i compiti qui sotto e premi Consegna» senza il resto della frase («arrivano al docente nel tuo quaderno dei compiti»).
- [P1 46:40-fine] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti (dopo la Verifica finale c'è solo la pagina compiti; l'ultimo fotogramma è la pagina compiti).
- [P1 23:07-24:56] MIGLIORIA · Schermo quasi fermo ~109 s (slide «Tableau I»: solo l'immagine con didascalia, nessuna card); anche 25:31-27:04 (~93 s, «Sedia rosso-blu») e 29:xx (~56 s) con una sola immagine. Oltre 60 s senza card che cambiano.
- [P1 43:41] MIGLIORIA · Una sola mappa («Come cambia l'arte con le Avanguardie russe e il Neoplasticismo?», con legenda a 4-5 colori molto piccola in alto a destra); nel campione si vede solo l'inizio della costruzione (centro + un ramo), non si vede la mappa intera finale né mappe per gli altri argomenti. Titolo copertina in maiuscolo («LE AVANGUARDIE RUSSE E BAUHAUS») rispetto al titolo della lezione «Le Avanguardie russe e Bauhaus».
VERIFICATO: Soste Q1–Q4 su scheda QUIZ col titolo giusto (Avanguardie in Russia, Costruttivismo, Neoplasticismo e De Stijl, Bauhaus); VF su scheda «Fine lezione · Verifica finale / Verifica di sbarramento». Nessuna risposta sui quiz. Durata video = dur_cfg (2795,86 vs 2795,8). LUFS −16,2, picco −1,9, nessuna pausa muta, nessun nome docente nel piè di pagina (nome solo nella fascia gialla), nessuna scheda bianca vuota. Fondo bianco, schede blu scuro a tutto schermo. Docente 4:3 con fascia, viso centrato; nell'introduzione animata (copertina 0:20-0:45) nessun riquadro prima che parli. Approfondimenti per tutti e 4 gli argomenti (Un inglese a Mosca, El Lissitzky, Mondrian, Sede di Dessau); pillole args 1-3; glossario; verifica; compiti presenti (4). Immagini tutte coerenti col titolo (Malevič Un inglese a Mosca, grattacielo orizzontale e Proun di Lissitzky, Albero rosso, Molo e oceano, Tableau I, Sedia rosso-blu, Casa Schröder, Bauhaus Dessau). Nessun numero di lezione; max 3 card per slide.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono labiale, voci Kore e pronuncia dei nomi russi/olandesi/tedeschi, nome docente detto in voce, sottotitoli; pillola dell'argomento 4 (nel blocco 40:02-41:37 non campionato); ripasso finale; mappa intera finale e sua leggibilità (≥34 px); sigla finale (potrebbe cadere fra fotogrammi); nitidezza reale delle immagini.

---

RIGA: Storia dell'arte V · Lez. 11 · I maestri dell'architettura moderna · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 37:42-39:22] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dalla Verifica finale (37:42) si passa direttamente alla scheda «Il compito per te» (37:57, per ~15 s solo il titolo senza compiti, che compaiono dal 38:12); l'ultimo fotogramma è la scheda compiti. I 4 compiti ci sono, con la riga finale «Svolgi i compiti qui sotto e premi Consegna…» completa.
- [P1 intero] MIGLIORIA (da confermare) · Non si vede nessuna mappa concettuale nei fotogrammi campionati (né per argomento né finale). Se il docente ne ha fatte per questa lezione mancano; non verificabile dal video.
VERIFICATO: Soste Q1–Q5 su scheda QUIZ col titolo giusto (Razionalismo e Funzionalismo, Mies van der Rohe, Le Corbusier, Frank Lloyd Wright, Alvar Aalto); VF su scheda «Verifica finale». Nessuna risposta sui quiz. Durata video = dur_cfg (2362,88 vs 2362,83). LUFS −16,0, picco −1,9, nessuna pausa muta, nessun nome docente nel piè di pagina (solo fascia gialla), nessuna scheda bianca vuota, nessuna schermata ferma oltre 3 min (fermi max 41 s). Fondo bianco, schede blu scuro a tutto schermo, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; nell'intro animata (0:20) nessun riquadro prima che parli (compare a 0:45). Copertina «I maestri dell'architettura moderna» con 5 argomenti. Pillole di tutti e 5 gli argomenti, ripasso finale, glossario (da OCR), approfondimenti (Padiglione, Villa Savoye ecc.), verifica e compiti (4) presenti. Immagini coerenti col titolo (Hufeisensiedlung, Padiglione di Barcellona e pianta, Casa Tugendhat, Villa Savoye assonometria, Robie House piante, Fallingwater esterno e interno, Villa Mairea). Nessun numero di lezione; max 3 card per slide.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono labiale, voci Kore e pronuncia dei nomi (Hufeisensiedlung, Tugendhat, Mairea, Paimio), nome docente detto in voce, sottotitoli; approfondimenti degli argomenti 1, 4 e 5 (dedotti dalla durata delle schede scure, non visti nel foglio); glossario (non campionato, solo OCR); mappe; sigla finale (potrebbe cadere fra fotogrammi); nitidezza reale delle immagini.

---

RIGA: Storia dell'arte V · Lez. 12 · Dadaismo e Surrealismo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 62:26-64:15] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dalla Verifica finale (62:26) si passa all'intro «Compiti» (62:33, in dissolvenza) e poi ai 4 compiti; l'ultimo fotogramma è la scheda «Svolgi i compiti qui sotto e premi Consegna / Arrivano al docente nel tuo quaderno dei compiti». Compiti presenti e uno alla volta.
- [P1 25:25-29:47] MIGLIORIA · Slide con solo immagine e nessuna card che cambia per ~154 s (struttura.json: 1633 s +154 s, circa 27:13-29:47, zona «L.H.O.O.Q.» / «Ruota di bicicletta»); altri tratti quasi fermi: ~77 s (24:59), ~93 s (52:53, zona «La chiave dei sogni»), ~67 s (50:56). Sono slide-immagine con il docente che parla.
- [P1 4:00, 14:43, 20:04, 41:28, 62:26] MIGLIORIA (lieve) · Le schede di approfondimento, ripasso e verifica sono in blu «reale» più chiaro (≈ #1F4FA0), mentre le schede quiz sono in blu notte: due tonalità di «scheda scura» nella stessa lezione. Nei fotogrammi 14:43 il ripasso mostra solo il titolo (punti non ancora comparsi, probabilmente istante di entrata).
VERIFICATO: Soste Q1–Q4 su scheda QUIZ col titolo giusto (I folli anni Venti, Dadaismo e Duchamp, Surrealismo e oggetti surrealisti, Ernst-Miró-Dalí-Magritte); VF su scheda «Verifica di sbarramento / Verifica finale». Nessuna risposta sui quiz. Durata video = dur_cfg (3853,84 vs 3853,9). LUFS −16,0, picco −1,0, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda bianca, nessuna schermata ferma oltre 3 min. Fondo bianco; piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; nell'intro animata (0:20) nessun riquadro prima che parli (compare 0:45). Copertina «Dadaismo e Surrealismo» con 4 argomenti. Approfondimenti per tutti gli argomenti (da struttura.json e foglio), pillole 1-3 viste, glossario (60:12, 5 voci), mappa del docente «Che cos'è il Dadaismo?» con legenda BES, compiti (4) presenti. Immagini coerenti (Ruota di bicicletta, L.H.O.O.Q., Fontana, Telefono aragosta, Colazione in pelliccia, L'angelo del focolare, Costellazioni di Miró, La persistenza della memoria, La chiave dei sogni, Le affinità elettive, La chiave dei campi). Nessun numero di lezione; max 3 card.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono, voci Kore e pronuncia (Duchamp, Miró, Dalí, Magritte, Tzara), nome docente detto in voce, sottotitoli; pillola dell'argomento 4 e ripasso finale (non campionati); mappa completa Dadaismo (visto un solo fotogramma, 33:27) e leggibilità reale a 34 px; sigla finale (potrebbe cadere fra fotogrammi); nitidezza reale delle immagini.

---

RIGA: Storia dell'arte V · Lez. 13 · Arte e architettura in Italia · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 52:19-53:50] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dalla Verifica finale (52:19) si passa ai compiti (52:34) e l'ultimo fotogramma è la card «Svolgi i compiti qui sotto e premi Consegna…». I 4 compiti ci sono, uno alla volta col bordo giallo; non si vede un'intro «Compiti» separata fra Verifica e primo compito.
- [P1 27:59 e 30:13] MIGLIORIA · Argomento 2: la slide «Il Palazzo della Civiltà Italiana» (27:59) è solo testo, senza immagine dell'edificio, e l'approfondimento «L'EUR e il Colosseo quadrato» (30:13) mostra di nuovo la planimetria generale dell'EUR (la stessa del 25:44) e non il Palazzo della Civiltà Italiana: l'immagine non corrisponde al titolo «Colosseo quadrato» e la planimetria compare due volte.
- [P1 32:28, 36:56, 41:25] MIGLIORIA (lieve) · Slide solo testo senza immagine mentre il docente parla di opere («Oltre quello che si vede», «La musa metafisica» di Carrà); anche «Via della Conciliazione» (12:18) senza immagine.
- [P1 52:04] MIGLIORIA (lieve) · La mappa «Come l'architettura dell'Italia fascista risponde al regime?» ha le scritte dei riquadri tutte in MAIUSCOLO (regola: maiuscolo e minuscolo); colori BES e legenda ok. È l'unica mappa della lezione e riguarda solo l'argomento 2.
VERIFICATO: Soste Q1–Q4 su scheda QUIZ col titolo giusto; VF su scheda «Verifica finale». Nessuna risposta sui quiz. Durata video = dur_cfg (3224,32 vs 3224,23). LUFS −16,0, picco −1,3, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna schermata ferma oltre 3 min (controllo_rapido). Fondo bianco, schede blu scuro a tutto schermo, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; intro animata (0:20) senza riquadro fino a 0:45. Copertina «Arte e architettura in Italia» con 4 argomenti. Ripasso arg. 1, approfondimenti arg. 2 e 3 (EUR, Le muse inquietanti), verifica, compiti (4). Immagini coerenti (Piazza della Vittoria, Casa del Fascio, planimetria EUR, Canto d'amore, Le muse inquietanti). Nessun numero di lezione; max 3 card.
NON VERIFICATO: struttura.json non esiste per questa Parte (mancano elenco schede scure e tratti fermi: ho usato solo il foglio e il controllo rapido); approfondimento arg. 1 e 4, pillole arg. 2, 3 e 4, glossario e ripasso finale (nei 100 s fra Q4 50:23 e la mappa 52:04 non campionati); tagli a metà frase, timbro, sincrono, voci Kore e pronunce, nome docente detto in voce, sottotitoli; nitidezza reale delle immagini; sigla finale (potrebbe cadere fra fotogrammi).

---

RIGA: Storia dell'arte V · Lez. 14 · I nuovi realismi · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 45:42-46:55] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dalla Verifica finale (45:42) si passa all'intro «Compiti» (45:53) e ai 4 compiti; l'ultimo fotogramma è la card compiti con la riga «Svolgi i compiti qui sotto e premi Consegna…». Compiti ed intro presenti.
- [P1 45:12-45:37] MIGLIORIA (da verificare) · L'unica mappa («Come raccontano la realtà Picasso, Frida Kahlo ed Edward Hopper?») dura solo ~25 s (da 45:05 circa alla Verifica 45:37) ed è stata campionata a 45:27 con soli due rami (Picasso→Guernica, Frida Kahlo→Colonna spezzata): il ramo Hopper citato nel titolo non c'è ancora. Non si vede che la mappa intera resti ferma 4 s. Mappa dedicata a 3 artisti su 6 argomenti.
VERIFICATO: Soste Q1–Q6 su scheda QUIZ col titolo giusto (Nuova Oggettività, Otto Dix, Picasso e Guernica, muralismo e Frida Kahlo, realismo americano, Straight Photography); VF su scheda «Verifica finale». Nessuna risposta sui quiz. Durata video = dur_cfg (2812,12 vs 2812,07). LUFS −16,0, picco −1,2, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda bianca, nessuna schermata ferma oltre 3 min (fermi: 106 s sulla copertina col docente che parla, 30-34 s altrove). Fondo bianco, schede blu scuro a tutto schermo, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; intro animata (0:20) senza riquadro fino a 0:45. Copertina «I nuovi realismi» con 6 argomenti. Approfondimenti per tutti i 6 argomenti (da struttura.json), pillole 1-2 e altre dedotte, glossario (43:56), verifica, compiti (4). Immagini coerenti (Metropolis di Dix e pannello destro, Guernica, Frida Kahlo Autoritratto con collana di spine, American Gothic, Nighthawks). Nessun numero di lezione; max 3 card.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono, voci Kore e pronunce (nomi tedeschi/spagnoli), nome docente detto in voce, sottotitoli; ripasso finale (non campionato fra glossario 43:56 e mappa 45:12); mappa completa; sigla finale (potrebbe cadere fra fotogrammi); nitidezza reale delle immagini.

---

RIGA: Storia dell'arte V · Lez. 15 · Arte Informale ed Espressionismo astratto · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 54:28-56:10] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dalla Verifica finale (54:28) si passa alla scheda «Il compito per te» (54:43, ~15 s col solo titolo, senza card) e ai 4 compiti; l'ultimo fotogramma è la card «Svolgi i compiti qui sotto e premi Consegna…». Compiti presenti.
- [P1 argomenti 1, 3 e 6] MIGLIORIA · Non risulta un approfondimento animato per l'argomento 1 (fra la copertina e il Ripasso a ~13:17 non ci sono schede di approfondimento), per l'argomento 3 «L'Arte Informale in Europa» (dopo le slide 26:54-31:34 si va al Ripasso a ~29:26 e al quiz) e per l'argomento 6 (Ripasso 52:38, poi quiz 52:45). Approfondimenti visti solo per 2 (24:33), 4 e 5 (da struttura.json).
- [P1 45:37] MIGLIORIA (contenuto, da verificare) · Mappa «Quali sono i protagonisti dell'Espressionismo astratto americano?»: sotto «Color Field Painting» c'è il ramo «BACON (Irlanda) → Innocenzo X di Velázquez»; Francis Bacon appartiene all'argomento 6 e non all'Espressionismo astratto americano (probabilmente doveva esserci Rothko). Da confrontare con la mappa del docente. Termini inglesi «ACTION PAINTING / COLOR FIELD PAINTING» tutti in maiuscolo; l'unica mappa della lezione.
- [P1 30:37-35:13] MIGLIORIA · Slide con sola immagine e nessuna card che cambia per ~90 s (struttura.json: 1837 s +89 s e 2023 s +90 s, zona «Jean Dubuffet» e «Lucio Fontana al lavoro»); altri tratti quasi fermi: 80 s (9:07), 76 s (17:33), 63 s (18:53).
VERIFICATO: Soste Q1–Q6 su scheda QUIZ col titolo giusto; VF su scheda «Verifica finale». Nessuna risposta sui quiz. Durata video = dur_cfg (3368,72 vs 3368,67). LUFS −16,0, picco −1,2, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda bianca, nessuna schermata ferma oltre 3 min. Fondo bianco, schede blu scuro a tutto schermo, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; intro animata (0:20) senza riquadro fino a 0:45. Copertina «Arte Informale ed Espressionismo astratto» con 6 argomenti. Pillole, glossario (51:49 da OCR), verifica, compiti (4). Immagini coerenti col titolo (Quartiere Tiburtino, Unité d'Habitation, Dubuffet, Ugo Mulas/Fontana, Burri con la fiamma ossidrica, Pollock Mural, Bacon Studio da Innocenzo X, Giacometti L'homme qui marche). Nessun numero di lezione; max 3 card.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono, voci Kore e pronunce (nomi francesi, tedeschi), nome docente detto in voce, sottotitoli; ripasso finale e mappa finale (non visti); sigla finale (potrebbe cadere fra fotogrammi); nitidezza reale delle immagini. Nota: l'argomento 2 «I maestri dell'architettura moderna» ripete in parte il tema della lez. 11 (Guggenheim, Unité d'Habitation) ma è nel materiale di questa lezione: non segnalato come difetto.

---

RIGA: Storia dell'arte V · Lez. 16 · Neodadaismo e Pop Art · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 36:24] MIGLIORIA · La scheda della Verifica finale è in un altro stile rispetto alle altre schede: «PAUSA DEL VIDEO · QUIZ / Verifica finale / Neodadaismo e Pop Art» con pulsante play, puntini colorati su fondo scuro/teal e la riga «Rispondi · premi Check · poi Continua» (parola da interfaccia, nessuna coerenza con le schede blu Telesio). La sosta VF cade comunque sulla scheda giusta.
- [P1 36:22-36:39] MIGLIORIA (lieve) · Dopo la verifica c'è la scheda «Grazie per l'attenzione» con l'avviso dei diritti (da struttura.json, ~15 s: non campionata nel foglio, non guardata) e poi i compiti partono subito con «Compito 1 di 4» (36:39): manca l'intro «Compiti» di ~3,5 s. I 4 compiti ci sono; l'ultima card si intitola «Consegna» («Svolgi i compiti qui sotto e premi Consegna…»).
- [P1 7:11 e altre pillole] MIGLIORIA (lieve) · La pillola di ripasso dell'argomento 1 (7:11) mostra una sola frase alla volta con grande scritta «RIPASSO» e onda audio; non le 4-6 righe che si accendono come nelle altre lezioni. Stile diverso dalle altre lezioni anche per la copertina (0:20: elenco argomenti con intestazione scura, argomenti che compaiono uno alla volta) e per le schede compiti su fondo piatto.
- [P1 27:56] MIGLIORIA (lieve) · L'unica mappa («Che cosa sono il New Dada e la Pop Art?») ha 4 riquadri (New Dada e Pop Art → America / Inghilterra → Andy Warhol) e copre solo gli argomenti 3-5; nessuna mappa finale della lezione (c'è invece il Riepilogo finale a 35:55).
VERIFICATO: Soste Q1–Q6 su scheda QUIZ col titolo giusto; VF su scheda «Verifica finale». Nessuna risposta sui quiz. Durata video = dur_cfg (2299,18 vs 2299,10). LUFS −16,2, picco −1,0, nessuna pausa muta, nessun nome docente nel piè di pagina (solo fascia), nessuna scheda bianca vuota, nessuna schermata ferma oltre 3 min (fermi max 49 s). Fondo bianco, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; intro animata (0:20) senza riquadro fino a 0:45. Copertina «Neodadaismo e Pop Art» con 6 argomenti. Approfondimenti per gli argomenti 1-6 (Velasca/Pirelli, Nouveau Réalisme, Pop Art inglese, Lichtenstein, Iperrealismo), glossario, riepilogo finale, compiti (4). Immagini coerenti (McDonald's anni Sessanta, Torre Velasca e Pirelli, Niki de Saint Phalle, Jasper Johns Three Flags e Painted Bronze, Hamilton Just what is it…, Warhol Green Coca-Cola Bottles e Brillo Boxes, Divano Bocca, Poltrona Joe). Nessun numero di lezione; max 3 card.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono, voci Kore e pronunce (Nouveau Réalisme, Rauschenberg, Rosenquist…), nome docente detto in voce, sottotitoli; pillole degli argomenti 2-6 (non campionate); aspetto reale della scheda «Grazie per l'attenzione» e se ha il jingle; nitidezza reale delle immagini.

---

RIGA: Storia dell'arte V · Lez. 17 · Le ricerche minimaliste e concettuali · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 52:13-fine] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti e l'intro «Compiti» con jingle: dalla scheda «Ultima prova» (Verifica di sbarramento) si passa direttamente ai compiti («COMPITI DEL DOCENTE», 50:35) e l'ultimo fotogramma è la card «Svolgi i compiti qui sotto e premi Consegna…». I 4 compiti ci sono, uno alla volta con pallini 1-4.
- [P1 46:57-50:30] MIGLIORIA (da verificare) · La scheda «VERIFICA DI SBARRAMENTO · Ultima prova» (stop VF a 47:01) resta a video per circa 3,5 minuti (struttura.json: blocco scuro 2817 s di 318 s, che comprende anche i compiti): a 47:01 un pallino acceso, a 48:59 sette pallini accesi, quindi si anima con una barra di avanzamento. Va controllato cosa si sente in quel tratto (musica? voce?): se è un tratto muto o fermo è troppo lungo, se è un contatore è inutile.
- [P1 18:30 e 27:12] MIGLIORIA · Le schede «APPROFONDIMENTO · ARGOMENTO 3/4» sono su fondo BIANCO (non scheda blu scura animata) con una grande area vuota a destra/sotto e un elenco sbiadito; stile diverso dagli altri approfondimenti vista in altre lezioni. Per gli argomenti 1, 2, 5 e 6 non si vede nessun approfondimento animato nel foglio (potrebbero cadere fra fotogrammi).
- [P1 46:48] MIGLIORIA (lieve) · «Mappa finale della lezione»: nel campione c'è solo una catena di 3 riquadri (Arte Concettuale → Primato dell'idea → Piero Manzoni «Merda d'artista», quest'ultimo ancora in dissolvenza); non si vede la mappa completa. Copertina in maiuscolo («LE RICERCHE MINIMALISTE E CONCETTUALI») rispetto al titolo della lezione.
VERIFICATO: Soste Q1–Q6 su scheda QUIZ col titolo giusto; VF su scheda «Verifica di sbarramento / Ultima prova». Nessuna risposta sui quiz. Durata video = dur_cfg (3135,25 vs 3135,20). LUFS −16,5, picco −1,6, nessuna pausa muta, nessun nome docente nel piè di pagina (solo fascia «Prof. Giorgio Mazzotti»), nessuna scheda bianca vuota, nessuna schermata ferma oltre 3 min. Fondo bianco, schede quiz/pillola blu scuro a tutto schermo, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; copertina animata (0:20) e «Di cosa parliamo» senza riquadro fino a 1:30. Pillole (14:09 ecc.), compiti (4). Immagini coerenti (Carl Andre Steel Zinc Plain, Pistoletto Uomo e donna alla balconata, Manzoni Merda d'artista, Abramović Rhythm 0 e Rest Energy). Nessun numero di lezione; max 3 card.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono, voci Kore e pronunce (Abramović, Kounellis, Penone…), nome docente detto in voce, sottotitoli; glossario e ripasso finale (non campionati fra 44:12 e 46:48; struttura.json non mostra una scheda glossario); pillole degli argomenti 1, 3, 4, 5 (dedotte dai blocchi scuri da ~110 s); mappe per argomento (nessuna vista); nitidezza reale delle immagini.

---

RIGA: Storia dell'arte V · Lez. 18 · Postmodernità e globalizzazione · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 intero] MIGLIORIA (lieve) · Picco audio −0,9 dBTP (limite ≤ −1): il controllo rapido segna «DA CORREGGERE» solo per questo; LUFS −16,0 ok. Scarto di 0,1 dB, voce non rovinata (non verificabile all'ascolto).
- [P1 57:57-60:20] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti e l'intro «Compiti» con jingle: dalla Verifica finale (57:57) si passa direttamente alla scheda «Il compito per te» (58:39); l'ultimo fotogramma è la card compiti con «Svolgi i compiti qui sotto e premi Consegna…». I 4 compiti ci sono, uno alla volta col bordo giallo.
- [P1 21:21, 28:54, 41:28, 43:59] MIGLIORIA (lieve) · Slide solo testo, senza l'immagine dell'opera di cui il docente parla (Mimmo Paladino, Amazon di Gursky, Cloud Gate di Kapoor, Cattelan); per Gursky e Cattelan l'opera compare poi nell'approfondimento animato (36:26 e ~44:39), per Cloud Gate e Paladino nelle schede campionate non c'è nessuna immagine.
VERIFICATO: Soste Q1–Q7 su scheda QUIZ col titolo giusto (Contesto globale, Postmoderno nelle arti figurative, Ritorno alla pittura, Graffiti e Street Art, Fotografia/Video Art, Artistar, Architettura contemporanea); VF su scheda «Verifica finale» («servono almeno 8 risposte giuste su 10 (80%)»). Nessuna risposta sui quiz. Durata video = dur_cfg (3619,33 vs 3619,27). LUFS −16,0, nessuna pausa muta, nessun nome docente nel piè di pagina (solo fascia), nessuna scheda bianca, nessuna schermata ferma oltre 3 min (fermi max 32 s). Fondo bianco, schede blu scuro a tutto schermo, piè di pagina «STORIA DELL'ARTE V · Pagina N». Docente 4:3 con fascia, viso centrato; intro animata (0:20) senza riquadro fino a 0:45. Copertina «Postmodernità e globalizzazione» con 7 argomenti. Approfondimenti degli argomenti 1-6 (da struttura.json: Come cambia il mondo, Fountain di Levine, Transavanguardia, Tuttomondo di Haring, Amazon di Gursky, L.O.V.E. di Cattelan), glossario (54:02), ripasso finale (56:33), compiti (4). Immagini coerenti (Fountain di Levine, Fang Lijun Spring, Haring Radiant Baby, Shirin Neshat, Koons Bourgeois Bust, Guggenheim Bilbao). Nessun numero di lezione; max 3 card.
NON VERIFICATO: Tagli a metà frase, timbro, sincrono, voci Kore e pronunce (nomi stranieri numerosi), nome docente detto in voce, sottotitoli; approfondimento e pillole dell'argomento 7 e di altri argomenti (dedotti dai blocchi scuri); nessuna mappa vista in tutta la lezione (non si sa se il docente ne ha fatte); ripasso finale completo (visti 5 elementi su 7 nel fotogramma); sigla finale (potrebbe cadere fra fotogrammi); nitidezza reale delle immagini.

---

RIGA: Psicologia · Lez. 1 · Introduzione alle scienze umane · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 44:46-45:41] MIGLIORIA · In coda non c'è la sigla finale con l'avviso dei diritti (la scritta dei diritti compare solo in fondo alla scheda «Verifica finale» a 44:33); dopo la verifica si passa direttamente ai Compiti (4 compiti presenti, riga finale «Svolgi i compiti… Consegna» presente). Intro «Compiti» di ~3,5 s con jingle non distinguibile dai fotogrammi.
- [P1 ~14:00-17:00, ~35:00-37:00] MIGLIORIA (indizio) · struttura.json segna tratti quasi fermi di 56-59 s ripetuti (nessuno oltre 60 s): nessuna card sola oltre 60 s dimostrabile.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2743 s); LUFS −16,0, picco −1,0, nessuna pausa muta oltre 2,5 s, nessun nome docente nel piè di pagina, nessuna scheda con fasce; tutte le 5 soste Q1–Q5 cadono sulla scheda QUIZ dell'argomento giusto, VF sulla scheda «Verifica finale / Verifica di sbarramento»; nessuna risposta mostrata sulle schede; copertina con titolo esatto e senza riquadro del docente nei primi secondi, poi riquadro 4:3 con fascia gialla (nome solo lì); fondo bianco, schede pillola/quiz/glossario/ripasso finale blu scuro a tutto schermo; 3 card al massimo per slide; approfondimenti animati visti per 4 argomenti su 5; 4 pillole; mappa; glossario; ripasso finale; 4 compiti; nessun numero di lezione visibile.
NON VERIFICATO: parole del docente tagliate, sincrono labiale, timbro voce, voci Kore e pronuncia, nome del docente detto dalla voce, bordo giallo a tempo con la trascrizione, costruzione ramo per ramo della mappa, jingle, approfondimento dell'argomento 2 (non campionato dai fotogrammi), sottotitoli.

---

RIGA: Psicologia · Lez. 2 · La psicologia: nascita e sviluppi · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P2 0:20-1:30] BLOCCANTE · Spiegone d'apertura della Parte 2 («Ripasso della parte precedente»): titolo e sottotitolo si sovrappongono, più titoli di argomenti scritti uno sopra l'altro («Che cos'è la mente», «Le origini…», «…Phineas Gage», «…psicologia scientifica») e il sottotitolo («Platone e Aristotele · Cartesio…») diventa illeggibile. Visibile in tre fotogrammi diversi (0:40, 0:45, 1:30), quindi persistente, non una dissolvenza.
- [P1 7:22, 8:16, 32:49, 40:41, 41:23, 47:58, 48:34, 52:57] MIGLIORIA · 8 pause mute oltre 2,5 s (4,7 s a 7:22, 4,8 s a 40:41, 4,7 s a 47:58; le altre 2,7-2,9 s): cadono sulle mappe (mappa ferma + silenzio) e sulle schede quiz.
- [P2 8:56, 9:42, 15:35, 16:31, 19:36, 20:21, 27:29, 28:13, 31:03, 31:07] MIGLIORIA · 10 pause mute 2,8-4,8 s (mappe e schede quiz; 3,1 s sulla Verifica finale a 31:07).
- [P1 14:26-17:08, 25:00-27:25, 41:40-44:00] MIGLIORIA (indizio) · struttura.json segna tratti quasi fermi di 162, 125, 144 s: probabile una sola card accesa oltre 60 s (a 14:21 resta accesa la terza card di una slide); si conferma solo come schermata con poca variazione.
- [P2 5:12-7:52] MIGLIORIA · Slide «Comportamentismo e cognitivismo»: la stessa card («La mente riceve input dal mondo esterno…») resta accesa da 6:08 a 7:30, tratto fermo di 160 s; una card sola oltre 60 s.
- [P1 7:23, 40:42, 47:59; P2 8:52, 15:36, 19:37, 27:30] MIGLIORIA (lieve) · Mappe: testo dei riquadri a misura giusta (verificato su ingrandimento, ~34-36 px), ma le etichette sulle frecce («che studia», «e coinvolge», «la quale rende possibile») sono molto più piccole (~20 px a 1080p); legenda a 5 colori presente.
- [P2 15:36] MIGLIORIA · Titolo della mappa «Quali sono i principali correnti psicologiche?»: probabile refuso di genere («le principali correnti»).
- [P2 29:20] MIGLIORIA (lieve) · Glossario: testo piccolo e ultima voce «Psicologia dell'emergenza» con la definizione che sfora il riquadro in basso.
- [P2 31:20-32:43] MIGLIORIA · Compiti: testo piccolo (stima ~24 px a 1080p). Sigla finale con avviso dei diritti non presente in coda (dopo i compiti il video finisce); intro «Compiti» di ~3,5 s non distinguibile.
- [P2 3:24, 6:08] MIGLIORIA (lieve) · Parole chiave «H.I.P.» senza spiegazione accanto (la sigla è spiegata nel testo della card solo a 4:46 e nei compiti).
DIFETTI BLOCCANTI: solo spiegone Parte 2 (sovrapposizione testo).
VERIFICATO: durata video = pagina (P1 3180,3 s; P2 1965,5 s); LUFS −16,1 e picco −1,7/−1,9; nessun nome docente nel piè di pagina; nessuna scheda con fasce; P1: 6 soste Q1–Q6 tutte sulla scheda QUIZ giusta, nessuna risposta mostrata, copertina con titolo esatto (docente solo dopo), docente 4:3 con fascia gialla, 6 argomenti con pillola, approfondimenti per 5 argomenti su 6 (visti: parola psicologia, Phineas Gage, hardware/software, primo laboratorio, due scuole), mappe presenti, fondo bianco/blu scuro; P2: spiegone presente, Q7–Q10 e VF sulle schede giuste, approfondimento+pillola+mappa per tutti gli argomenti, glossario, 4 compiti con riga finale «Svolgi i compiti… Consegna»; nessun numero di lezione; max 3 card per slide.
NON VERIFICATO: parole del docente tagliate, sincrono labiale, timbro, voci Kore e pronuncia, nome docente detto, bordo giallo a tempo, costruzione ramo per ramo delle mappe, jingle, sottotitoli, approfondimento dell'argomento 2 della Parte 1 (non campionato).

---

RIGA: Psicologia · Lez. 3 · La percezione: la mente e la realtà · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 3:28-52:05, tutte le slide del docente] BLOCCANTE · Testo delle card minuscolo: stima ~10-14 px a 1080p (verificato con ingrandimento a 3:28: una riga di testo alta pochi pixel, metà schermo vuoto), ben sotto i 30 px e molto più piccolo delle lezioni 1-2; in tutte le slide, ad esempio: 10:25, 19:40, 21:59, 26:37, 35:53, 42:50, 45:09, 52:05), molto più piccolo delle lezioni 1-2 e sotto i 30 px; le card occupano una striscia sottile con metà schermo vuoto. Testo non leggibile a dimensioni normali.
- [P1 49:46, 52:05] BLOCCANTE (stesso difetto) · «Ricapitolando» e ripasso finale con testo delle card illeggibile.
- [P1 8:00-47:48, ogni sosta Q1-Q7 a t+2] MIGLIORIA · Due secondi dopo la sosta il fotogramma mostra una sovrapposizione: la scheda quiz in dissolvenza con una scheda «Pausa del video · Quiz N» e il tasto play, con titoli accavallati («Quiz 1» sotto il titolo). La sosta a t cade sulla scheda quiz giusta; la sovrapposizione dura poco ma i testi si mescolano.
- [P1 54:09-55:32 e fine] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dopo i compiti il video finisce (in coda c'è solo la riga «Svolgi i compiti… Consegna»). Intro «Compiti» (54:24) presente, compiti 4/4 presenti e leggibili.
- [P1 4:33-6:27, 15:11-17:18, 29:30-31:41] MIGLIORIA (indizio) · tratti quasi fermi di 114, 127, 131 s (slide con una sola card accesa e immagine ferma): probabile card sola oltre 60 s.
- [P1, in generale] MIGLIORIA · Nessuna mappa del docente in tutta la lezione (7 argomenti, solo pillole): coerente con la regola «se il docente non ha fatto la mappa non si inventa», ma da confermare con il materiale; la master lo sappia.
DIFETTI BLOCCANTI: testo card illeggibile (slide e ripassi).
VERIFICATO: durata video = pagina (3334,3 s); LUFS −16,8 (entro ±1), picco −1,9, nessuna pausa muta, nessun nome docente nel piè di pagina (piè «Psicologia · Pagina N»), nessuna scheda con fasce; soste Q1-Q7 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale» col titolo della lezione; nessuna risposta mostrata; copertina con titolo esatto, argomenti numerati, docente 4:3 con fascia gialla solo dopo; schede di titolo argomento, pillole e ripasso finale blu scuro a tutto schermo; approfondimento animato per tutti e 7 gli argomenti, pillola per tutti; immagini del docente nitide (vaso di Rubin, mela, Müller-Lyer); compiti 4 con intro; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, glossario (278 s, non campionato dal foglio), sottotitoli.

---

RIGA: Psicologia · Lez. 4 · La memoria · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 1:30] MIGLIORIA (da verificare) · Nel fotogramma a 1:30 la slide «Gli argomenti della lezione» mostra solo il titolo e il resto bianco/vuoto; potrebbe essere l'inizio dell'animazione della presentazione degli argomenti, ma lo schermo è quasi vuoto nel campione. Nessuna scheda bianca oltre 2 s tranne una di 2 s a 38:05 (passaggio al titolo Compiti).
- [P1 37:51-38:04] MIGLIORIA · Al posto della sigla finale del kit c'è una scheda «Grazie per l'attenzione» con l'avviso dei diritti (OCR a 2271 s, 13 s), non visibile nel campione e che coincide con la sosta VF: non confermabile se sia muta o sia la sigla vera. Intro «Compiti» (38:04) presente.
- [P1 37:52] MIGLIORIA (lieve) · La scheda della Verifica finale riporta in alto «PAUSA DEL VIDEO · QUIZ» (non «Verifica») e ha una grafica diversa dalle schede quiz (puntini, punto interrogativo sullo sfondo).
- [P1 8:56, 25:10] MIGLIORIA (lieve) · Gli approfondimenti animati sono su fondo bianco e non su scheda blu scuro; a 8:56 resta un pallino verde isolato in basso, a 25:10 lo schermo è quasi vuoto (una sola scritta gialla): probabile frame di animazione in corso.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2339,1 s); LUFS −16,1, picco −3,0, nessuna pausa muta oltre 2,5 s, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale»; nessuna risposta mostrata; copertina con titolo «LA MEMORIA» esatto, senza riquadro del docente nei primi secondi e con docente 4:3 + fascia gialla dopo; schede pillola, riepilogo finale, glossario, compiti intro blu scuro a tutto schermo; max 3 card per slide; mappe presenti (2) con legenda; riepilogo finale; compiti 4 con riga finale «Svolgi i compiti… Consegna»; pillole e approfondimenti presenti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo, schede titolo dei singoli argomenti 2-4 (non rilevate nel campione), sottotitoli.

---

RIGA: Psicologia · Lez. 5 · Il pensiero e l'intelligenza · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 46:47-46:50 e coda] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: il video termina sulla scheda «Consegna / Svolgi i compiti…» (ultimi 100 s: solo compiti). Intro «Compiti» (45:09) presente, 4 compiti presenti e leggibili.
- [P1 8:46, 16:34, 39:59] MIGLIORIA (lieve) · Gli approfondimenti animati sono su fondo bianco (non scheda blu scuro) e nei fotogrammi campionati lo schermo è quasi vuoto (un solo riquadro piccolo in alto a sinistra e una didascalia): probabili frame di animazione in corso, ma schermo molto vuoto.
- [P1 28:17] MIGLIORIA (lieve) · Mappa «Come si misura l'intelligenza?» campionata mentre è in costruzione (3 riquadri) e occupa solo la parte sinistra dello schermo; legenda a soli 3 colori in alto a destra. Testo dei riquadri a misura giusta (~38 px).
- [P1 8:46-39:59] MIGLIORIA (da verificare) · Mappa del docente vista solo per l'argomento 3; per gli altri argomenti e per la mappa finale non ne compare nessuna nel campione (potrebbero non esistere nel materiale del docente).
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2809,0 s); LUFS −16,5, picco −1,4, nessuna pausa muta oltre 2,5 s, nessuna scheda bianca oltre 2 s, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 60 s; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale / Verifica di sbarramento»; nessuna risposta mostrata; copertina con titolo esatto, argomenti, senza riquadro docente nei primi secondi, poi docente 4:3 con fascia gialla (nome solo lì); slide «Gli argomenti della lezione» con voce che evidenzia; max 3 card per slide, testo leggibile; pillole di ripasso e riepilogo in blu scuro a tutto schermo; glossario; 4 compiti uno alla volta con riga finale «Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo, mappa finale (non campionata), sottotitoli.

---

RIGA: Psicologia · Lez. 6 · Le teorie sull'apprendimento · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 29:16] MIGLIORIA · Durante l'approfondimento «Costruire la conoscenza» (struttura: 28:25-29:52) il fotogramma campionato mostra uno schermo scuro quasi vuoto con solo il logo in filigrana, nessun testo: probabile transizione o buco dell'animazione; l'audio non risulta muto (nessuna pausa muta), ma lo schermo è vuoto.
- [P1 17:09, 33:18] MIGLIORIA (lieve) · Approfondimenti «Dal cane di Pavlov alla Skinner box» e «Due metodologie»: poche scritte molto piccole (etichette «1 · PRIMA», «COOPERATIVE LEARNING»: stima ~16-20 px a 1080p) e metà schermo vuoto.
- [P1 46:47-47:02] MIGLIORIA (lieve) · Dopo la sigla finale «Grazie per l'attenzione» con l'avviso dei diritti si passa direttamente al Compito 1: non si vede la scheda intro «Compiti» di ~3,5 s nei fotogrammi campionati (l'intro potrebbe essere nei 15 s non campionati).
- [P1 4:04-5:48, 26:45-28:25] MIGLIORIA (indizio) · tratti quasi fermi di 104 e 100 s: probabile una card sola accesa oltre 60 s.
- [P1 intera lezione] MIGLIORIA (da verificare) · Nessuna mappa in nessun argomento né mappa finale (solo pillole e ripasso): coerente con «se il docente non ha fatto la mappa non si inventa», da confermare col materiale.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2907,0 s); LUFS −16,5, picco −1,3, nessuna pausa muta, nessuna scheda bianca, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q6 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Metti alla prova»; nessuna risposta mostrata; copertina con titolo esatto, argomenti, senza riquadro docente nell'introduzione animata e docente 4:3 con fascia gialla dopo; max 3 card per slide, testo leggibile; pillole/ripasso finale/glossario/compiti in blu scuro a tutto schermo; approfondimento per tutti gli argomenti; sigla finale con diritti; 4 compiti con riga «Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, pillole degli argomenti 3-5 (non individuate nel campione, forse unite agli approfondimenti), sottotitoli.

---

RIGA: Psicologia · Lez. 7 · Il metodo di studio · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 39:43-41:23] MIGLIORIA · In coda non c'è la sigla finale con l'avviso dei diritti né la scheda intro «Compiti» di ~3,5 s: dopo la Verifica finale (39:43) si passa direttamente alla slide bianca «I compiti del docente». I 4 compiti ci sono (evidenziati uno alla volta), ma il video finisce sul Compito 4 senza la riga finale «Svolgi i compiti qui sotto e premi Consegna…» (non visibile negli ultimi 100 s).
- [P1 18:06, 37:04] MIGLIORIA (lieve) · Testi sovrapposti in dissolvenza campionati in due punti: a 18:06 la seconda card della slide «I diversi tipi di stile cognitivo» ha il testo accavallato con quello della card precedente; a 37:04 «GLOSSARIO» è sovrapposto a un altro titolo («…NALE», dal «Ripasso finale»). Possibile dissolvenza lunga o titolo non rimosso.
- [P1 35:21] MIGLIORIA (lieve) · Il ripasso finale argomento per argomento non è una scheda blu scuro come nelle altre lezioni: compare solo la slide del docente «In sintesi» con una sola card («Il supporto della tecnologia e della rete»); manca il ripasso degli altri argomenti nel campione.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2483,4 s); LUFS −16,1, picco −1,5, nessuna pausa muta, nessuna scheda bianca, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 76 s; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica – Verifica di sbarramento»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nei primi secondi, poi docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile; 3 mappe del docente con domanda come titolo e legenda a 5 colori (testo dei riquadri grande); pillole di ripasso, glossario, 4 compiti; approfondimento per l'argomento 1 (tre rappresentazioni di Bruner); nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, approfondimenti degli argomenti 2-4 (non visti nel campione), sottotitoli.

---

RIGA: Psicologia · Lez. 8 · Bisogni, motivazioni, emozioni · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 7:31] MIGLIORIA · Slide «La piramide dei bisogni di Maslow»: l'immagine della piramide del docente è piccola, dentro una card stretta; le scritte dentro l'immagine (titolo e 6 livelli) sono illeggibili a dimensione normale (immagine piccola, non ingrandita a tutta larghezza).
- [P1 39:00-40:05] MIGLIORIA (lieve) · Dopo la sigla finale con l'avviso dei diritti (2320-2329 s) si passa direttamente a «Compito 1 di 4» senza una scheda intro «Compiti» di ~3,5 s distinguibile nei fotogrammi campionati.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2407,2 s); LUFS −16,5, picco −1,7, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Bisogni, motivazioni, emozioni»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nell'introduzione animata, poi docente 4:3 con fascia gialla; schede titolo argomento con 3 s ciascuna; max 3 card per slide, testo leggibile; approfondimento animato, pillola e quiz per tutti i 4 argomenti; mappe con domanda come titolo e legenda a 5 colori; glossario animato (10 voci), ripasso finale, sigla finale con diritti, 4 compiti uno alla volta e riga finale «Svolgi i compiti… Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, sottotitoli.

---

RIGA: Psicologia · Lez. 9 · Le principali teorie della personalità · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:28-3:35] MIGLIORIA · Introduzione del docente sopra la copertina: la copertina resta ferma dal ~0:20 fino alla scheda titolo del primo argomento a 3:35 (tratto fermo di 166 s da 0:28, struttura.json), cioè ~3 min 15 s: al limite o sopra i 3 minuti previsti.
- [P1 5:15] MIGLIORIA · Il controllo rapido segnala «schermata identica oltre 3 minuti: 5:15 per 3,8 min»; nel foglio le slide a 5:07, 7:09, 9:12, 11:15 cambiano titolo e card, quindi probabile falso positivo sul layout, ma altri tratti quasi fermi di 172 s (24:25-27:17, mentre i fotogrammi 25:35 e 27:38 cambiano slide). Indizi, non confermati.
- [P1 18:07, 31:23, 36:53, 45:11] MIGLIORIA (lieve) · Due secondi dopo ogni sosta Q il fotogramma mostra la scheda quiz in sovrapposizione con la scheda «PAUSA DEL VIDEO · QUIZ» (tasto play, titoli accavallati). La sosta a t è sulla scheda giusta.
- [P1 17:24-18:05, 30:00-31:21, 36:00-36:51, 44:30-45:09] MIGLIORIA (da verificare) · Le schede «Pillola di ripasso» risultano di soli 7-9 s in struttura.json (nelle altre lezioni 30-50 s) e non compaiono in nessuno dei 24 fotogrammi: possibili ripassi troppo brevi per il testo, oppure assenti.
- [P1 48:13-49:06] MIGLIORIA (lieve) · Dopo la sigla «Grazie per l'attenzione» (48:06, nera, col logo e l'avviso dei diritti) si passa direttamente alla slide dei compiti: nessuna scheda intro «Compiti» di ~3,5 s nei fotogrammi campionati. Nel Compito 4 la frase «Svolgi i compiti qui sotto e premi Consegna…» è accodata al testo del compito e poi ripetuta come riga finale.
- [P1 47:28-47:43] MIGLIORIA (lieve) · Mappa finale «Che cosa ha elaborato Freud?» limitata a Freud (non copre Adler, Jung, Horney, Erikson, tratti): solo i contenuti della mappa del docente, ma è una «mappa finale della lezione» parziale; da confermare col materiale.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2948,2 s); LUFS −16,2, picco −1,6, nessuna pausa muta, nessuna scheda bianca, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Le principali teorie della personalità»; nessuna risposta mostrata; copertina con titolo esatto e senza riquadro docente nei primi secondi; docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile, tabella Big Five intera; mappe con domanda come titolo, legenda a 5 colori, testo dei riquadri ~33 px; glossario; sigla finale con diritti; 4 compiti con riga «Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo, approfondimenti animati (non campionati: nessun frame «APPROFONDIMENTO» nei 24 fotogrammi), sottotitoli.

---

RIGA: Psicologia · Lez. 10 · Il linguaggio e le sue forme · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 audio] MIGLIORIA · Picco a −0,6 dBTP (limite −1 dBTP): superamento di 0,4 dB, il controllo rapido lo segnala come ERRORE; LUFS −16,0 corretto.
- [P1 31:48] MIGLIORIA · La scheda della sosta VF è intitolata «Quiz 0» con «PAUSA DEL VIDEO · QUIZ» e sottotitolo «Verifica finale»: etichetta sbagliata («Quiz 0») al posto di «Verifica di sbarramento»; la sosta cade comunque sulla scheda della verifica (10 domande, serve almeno l'80%) e ha grafica diversa dalle altre schede.
- [P1 31:51-32:06] MIGLIORIA (lieve) · La sigla finale è una scheda nera con la sola riga dei diritti (senza «Grazie per l'attenzione»/logo come nel kit di altre lezioni) e subito dopo parte «Compiti» senza scheda intro di ~3,5 s distinguibile nei fotogrammi.
- [P1 intera lezione] MIGLIORIA (da verificare) · Una sola mappa (a 31:11, «Lo sviluppo del linguaggio», che copre solo l'argomento 4) e nessuna mappa finale della lezione; coerente con «solo mappe del docente», da confermare col materiale.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (1996,3 s); LUFS −16,0, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q5 su scheda QUIZ dell'argomento giusto; VF su una scheda di verifica (con etichetta sbagliata, vedi sopra); nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nei primi secondi, docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile (~35 px); approfondimento animato e pillola per tutti i 5 argomenti; glossario animato; slide «Gli argomenti di oggi»; 4 compiti con riga finale «Svolgi i compiti… Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo della mappa, ripasso finale argomento per argomento (non campionato), sottotitoli.

---

RIGA: Psicologia · Lez. 11 · La comunicazione · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 audio] MIGLIORIA · Picco a −0,9 dBTP (limite −1 dBTP): scostamento di 0,1 dB, il controllo rapido lo segnala come ERRORE; LUFS −16,1 corretto.
- [P1 32:45-33:00] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dopo la sosta «Verifica finale» (32:45) si passa direttamente ai compiti, e non si vede la scheda intro «Compiti» di ~3,5 s. I 4 compiti ci sono, uno alla volta, con riga finale «Svolgi i compiti… Consegna» (ultimi fotogrammi: 34:17-34:23).
- [P1 12:25, 21:37, 24:14, 30:38] MIGLIORIA (lieve) · Due secondi dopo ogni sosta Q il fotogramma mostra la scheda quiz in sovrapposizione con «PAUSA DEL VIDEO · QUIZ» (tasto play, titoli accavallati). La sosta a t è sulla scheda giusta.
- [P1 intera lezione] MIGLIORIA (da verificare) · Mappe del docente solo per l'argomento 2 (20:47) e come mappa finale (32:16, tre rami); nessuna mappa per gli argomenti 1, 3, 4 nel campione; coerente con «solo mappe del docente», da confermare.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2065,6 s); LUFS −16,1, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma oltre 139 s (copertina con introduzione docente ~2 min 40 s, sotto i 3 minuti), nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – La comunicazione»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente all'inizio, poi docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile; approfondimento animato e pillola per tutti i 4 argomenti; glossario animato; 4 compiti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, ripasso finale argomento per argomento (non campionato), sottotitoli.

---

RIGA: Psicologia · Lez. 12 · La psicologia sociale · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 intera lezione] MIGLIORIA (da verificare) · Nessun approfondimento animato rilevato: né nei 24 fotogrammi (campione ogni ~2 min 40 s) né in struttura.json, dove nelle altre lezioni gli approfondimenti compaiono come schede scure e qui compaiono solo le pillole di ripasso (argomenti 1-4). Probabile mancanza dell'«almeno un approfondimento per argomento» (non dimostrabile con certezza dai soli fotogrammi).
- [P1 intera lezione] MIGLIORIA (lieve) · La pillola di ripasso dell'argomento 5 (L'influenza sociale) non è stata rilevata (struttura.json ne segna 4 su 5; dopo la mappa a 60:07 si passa al quiz Q5 a 60:36).
- [P1 62:28-62:43] MIGLIORIA (lieve) · Dopo la sigla finale «Grazie per l'attenzione» si passa direttamente ai compiti, senza scheda intro «Compiti» di ~3,5 s distinguibile; la riga di chiusura «Svolgi i compiti… Consegna» è presente a 64:06.
- [P1 41:25 e altre soste Q] MIGLIORIA (lieve) · Subito dopo la sosta il fotogramma mostra la scheda quiz in sovrapposizione con «PAUSA DEL VIDEO · QUIZ» (titoli accavallati, es. «Quiz 3 / I pregiudizi»). La sosta a t è sulla scheda giusta.
- [P1 intera lezione] MIGLIORIA (da verificare) · Mappe del docente per argomenti 2, 4, 5 e come mappa finale (stereotipi, attribuzione, influenza sociale); nessuna per gli argomenti 1 e 3 nel campione.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (3848,0 s, ~64 min: una sola Parte, nel limite dei 65); LUFS −16,0, picco −1,8, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma oltre 98 s, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q5 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – La psicologia sociale»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente all'inizio (poi docente 4:3 con fascia gialla); max 3 card per slide, testo leggibile; pillole in blu scuro a tutto schermo; mappe con legenda; glossario; sigla finale; 4 compiti con riga «Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, ripasso finale argomento per argomento, sottotitoli.

---

RIGA: Psicologia · Lez. 13 · Il mondo del lavoro · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 formato] MIGLIORIA · Frequenza 29,97 fps (30000/1001) invece di 30 fps esatti, segnalata come ERRORE dal controllo rapido; nelle altre lezioni controllate il video è 30/1. Da far verificare alla master sul file di consegna (potrebbe dipendere dalla ricodifica Vimeo).
- [P1 11:01, 16:13, 24:31, 34:51] MIGLIORIA · Le schede delle soste Q1-Q4 sono generiche («QUIZ – Argomento N · 5 domande») su sfondo blu/verde diverso dalle altre lezioni, senza il titolo dell'argomento; la corrispondenza per numero è corretta (Argomento 1-4), ma manca il titolo dell'argomento previsto.
- [P1 36:51-38:14] MIGLIORIA (lieve) · Dopo la sigla finale (scheda nera con linea animata e avviso dei diritti) i compiti partono senza scheda intro «Compiti» di ~3,5 s distinguibile; a 38:08 il campione cade su uno schermo vuoto (sfondo senza testo) prima della riga finale «Svolgi i compiti… Consegna».
- [P1 intera lezione] MIGLIORIA (da verificare) · Una sola mappa del docente («Come può essere definito il concetto di "lavoro"?», 10:22, argomento 1); nessuna per gli altri argomenti né mappa finale; coerente con «solo mappe del docente», da confermare.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2296,9 s); LUFS −16,7 (entro ±1), picco −1,5, nessuna pausa muta oltre 2,5 s, una scheda bianca di 2 s a 0:24 (non oltre 2 s), nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto (per numero), VF su «Verifica di sbarramento»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente all'inizio, poi docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile; approfondimenti animati (3 visti), pillole, ripasso finale argomento per argomento, glossario, 4 compiti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo della mappa, sottotitoli.

---

RIGA: Psicologia · Lez. 14 · Il lavoro: relazioni umane e aspetti critici · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:45-1:30] MIGLIORIA (lieve) · Copertina: titolo scritto tutto in maiuscolo («IL LAVORO: RELAZIONI UMANE E ASPETTI CRITICI») anziché come il titolo esatto «Il lavoro: relazioni umane e aspetti critici»; la seconda riga arriva fino a pochi pixel dal riquadro del docente (non sotto, ma al limite).
- [P1 22:18, 25:53] MIGLIORIA · Approfondimenti «Tre stili di direzione» e «Reti di Bavelas» su fondo bianco: una sola barra gialla in alto e tre piccole icone, tutto il resto dello schermo vuoto (nei fotogrammi campionati), senza voce visibile a schermo.
- [P1 41:45-41:57] MIGLIORIA (da verificare) · Sigla finale con avviso dei diritti: struttura.json segna il testo dei diritti a 41:45 per 12 s, ma nei fotogrammi di coda campionati (VF a 41:46 e intro «COMPITI» a 41:55) non è visibile; da confermare. Intro «Compiti» presente; 4 compiti presenti con riga finale «Svolgi i compiti… Consegna» (42:48).
- [P1 10:15, 19:41, 24:15, 27:31, 33:26, 38:51, 41:48] MIGLIORIA (lieve) · Dopo ogni sosta il fotogramma mostra la scheda quiz in sovrapposizione con titoli fantasma (testo accavallato); la sosta a t è sulla scheda giusta.
- [P1 intera lezione] MIGLIORIA (da verificare) · Nessuna mappa per i singoli argomenti: una sola mappa del docente a fine lezione (41:10, «Che cos'è la psicologia del lavoro e quali sono i suoi ambiti di applicazione?»), costruita ramo per ramo (visibili 3 stadi); coerente con «solo mappe del docente», da confermare.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2570,7 s); LUFS −16,6, picco −4,8, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q6 su scheda QUIZ dell'argomento giusto, VF su «Verifica – Verifica di sbarramento»; nessuna risposta mostrata; docente 4:3 con fascia gialla e introduzione animata senza riquadro all'inizio; max 3 card per slide, testo leggibile; pillole di ripasso per tutti i 6 argomenti; ripasso finale; glossario non campionato; 4 compiti con intro «Compiti»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, glossario, sottotitoli.

---

RIGA: Psicologia · Lez. 15 · La ricerca nelle scienze umane: principi e procedure · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 47:19-47:34] MIGLIORIA (lieve) · Dopo la sigla finale «Grazie per l'attenzione» (47:19) si passa direttamente al «Primo compito» senza scheda intro «Compiti» di ~3,5 s distinguibile nei fotogrammi campionati; i 4 compiti ci sono, uno alla volta, con riga finale «Svolgi i compiti… Consegna» (48:57).
- [P1 17:20, 29:35, 43:53] MIGLIORIA (lieve) · Mappe: testo dei riquadri stimato attorno a 30 px a 1080p (verificato con ingrandimento a 29:35), poco sotto i 34 px; etichette delle frecce più piccole; legenda a 5 colori presente. La mappa di 17:20 è campionata con un solo ramo.
- [P1 10:46-12:56] MIGLIORIA (indizio) · struttura.json segna un tratto quasi fermo di 130 s (e 152 s sulla copertina iniziale, entro i 3 min): possibile una card sola accesa oltre 60 s; nei fotogrammi a 11:13 e 13:16 le slide sono diverse, quindi non confermato.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2939,2 s); LUFS −16,5, picco −2,5, nessuna pausa muta, nessuna scheda bianca, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q3 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale» (10 domande, 80%); nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nei primi secondi, poi docente 4:3 con fascia gialla; slide «Di cosa parliamo» con voce che evidenzia; max 3 card per slide, testo leggibile; approfondimenti animati (6), ripassi rapidi, mappe del docente (3), ripasso finale, glossario, sigla finale, 4 compiti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, sottotitoli.

---

RIGA: Psicologia · Lez. 16 · La statistica: «misurare» i fenomeni · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 audio] MIGLIORIA · Picco a −0,5 dBTP (limite −1 dBTP): superamento di 0,5 dB, segnalato come ERRORE dal controllo rapido; LUFS −16,0 corretto.
- [P1 24:18, 26:06, 29:42] MIGLIORIA · Immagini del docente (tabelle «numero di libri letti» e curva di Gauss) piccole dentro una card larga: le scritte nell'immagine (intestazioni di colonna, valori, etichette «bianca ascendente/discendente») sono illeggibili a dimensione normale.
- [P1 42:02-43:10] MIGLIORIA · Compiti: testo piccolo (stima ~22-24 px a 1080p, etichette «COMPITO N» ancora più piccole), più piccolo che nelle altre lezioni; riga finale «Svolgi i compiti… Consegna» presente (43:10).
- [P1 41:32-41:47] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti e la scheda intro «Compiti» di ~3,5 s: dopo la scheda «Ultima tappa – Verifica finale» (41:32) si passa direttamente alla slide «Svolgi e consegna» con i 4 compiti.
- [P1 43:00] MIGLIORIA (probabile falso positivo) · Il controllo rapido segnala il nome del docente nel piè di pagina a 43:00; nei fotogrammi a 43:04 e 43:10 la coda mostra solo la riga «arrivano al docente nel tuo quaderno dei compiti» e nessun nome: da non considerare, salvo conferma.
- [P1 24:30-26:00, 32:30, 37:30] MIGLIORIA (indizio) · tratti quasi fermi di 83 e 90 s (24:16 e 28:04): possibile card sola accesa oltre 60 s; non confermato nei fotogrammi.
- [P1 38:42] MIGLIORIA (da verificare) · Una sola mappa del docente («I concetti di "carattere" e di "frequenza": che cosa sono?»), campionata con soli 3 riquadri; nessuna mappa finale della lezione né per gli altri argomenti; coerente con «solo mappe del docente», da confermare.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2592,5 s); LUFS −16,0, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma oltre 3 min, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Ultima tappa – Verifica finale» (10 domande, 80%); nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nei primi secondi, poi docente 4:3 con fascia gialla (nome solo lì); max 3 card per slide, testo delle slide leggibile; pillole di ripasso per tutti i 4 argomenti; glossario; 4 compiti uno alla volta; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo della mappa, approfondimenti animati degli argomenti 1, 2, 4 (non visti nel campione né in struttura.json), ripasso finale, sottotitoli.

---

RIGA: Psicologia · Lez. 17 · Adolescenza: disturbi e dipendenze · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 17:36, 23:05, 26:03, 30:12, 36:03, 38:12] MIGLIORIA · Le soste cadono sulla scheda QUIZ/Verifica giusta, ma quella scheda dura meno di 2 secondi: già a t+2 il video mostra la scheda titolo dell'argomento successivo («ARGOMENTO 2…», «ARGOMENTO 3…»), il Glossario (dopo Q5) e la sigla nera con i diritti (dopo VF). Nelle altre lezioni la scheda quiz resta almeno 2 s; qui il jingle di scatto (+0,5 s) e la lettura del titolo hanno pochissimo tempo. Da verificare sul file.
- [P1 38:14-38:26] MIGLIORIA (lieve) · Dopo la sigla finale «Grazie per l'attenzione» (11 s, con avviso dei diritti) i compiti partono senza scheda intro «Compiti» di ~3,5 s distinguibile; il controllo rapido segna inoltre una schermata bianca di 2 s a 39:03 (passaggio tra compiti su fondo bianco).
- [P1 39:34] MIGLIORIA (lieve) · La riga finale «Svolgi i compiti qui sotto e premi «Consegna»…» è piccolissima (~16-18 px a 1080p) in fondo alla slide dei compiti, fuori dal riquadro; sui compiti il testo è ~26 px.
- [P1 intera lezione] MIGLIORIA (da verificare) · Una sola mappa del docente a fine lezione (37:56, «Quali sono i disagi adolescenziali e che cosa li scatena?»), campionata con 5 riquadri; nessuna mappa per i singoli argomenti; coerente con «solo mappe del docente», da confermare.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2376,9 s); LUFS −16,0, picco −1,3, nessuna pausa muta, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 109 s; soste Q1-Q5 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Adolescenza: disturbi e dipendenze»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nei primi secondi, poi docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile; approfondimenti animati (3 visti), pillole per tutti i 5 argomenti, riepilogo finale, glossario, sigla finale con diritti, 4 compiti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo della mappa, approfondimenti degli argomenti 3 e 4 (non campionati), sottotitoli.

---

RIGA: Psicologia · Lez. 18 · Psicologia ambientale e società dei consumi · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 29:48-30:03] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti e la scheda intro «Compiti» di ~3,5 s: dopo la scheda «Verifica finale – Verifica di sbarramento» (29:48) si passa direttamente alla slide «Svolgi i compiti» con i 4 compiti (visibili uno alla volta); la riga «Svolgi i compiti qui sotto e premi Consegna…» c'è, ma come quinta card della lista.
- [P1 12:48, 15:48, 20:48, 27:08] MIGLIORIA · Le soste cadono sulla scheda QUIZ giusta, ma la scheda dura meno di 2 secondi: a t+2 il video mostra già la scheda titolo dell'argomento successivo («ARGOMENTO 2…», «ARGOMENTO 3…», «ARGOMENTO 4…») o il Glossario (dopo Q4). Poco tempo per il jingle di scatto (+0,5 s) e per leggere il titolo; da verificare sul file.
- [P1 29:16] MIGLIORIA (lieve) · Scheda «RIPASSO FINALE» campionata con testo chiaro quasi invisibile (probabile dissolvenza), ultima riga già accesa.
- [P1 29:33] MIGLIORIA (da verificare) · Una sola mappa del docente a fine lezione («Che cos'è la psicologia ambientale e dove si applica?»), campionata con 4 riquadri; nessuna mappa per i singoli argomenti; coerente con «solo mappe del docente», da confermare.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (1873,1 s); LUFS −16,8 (entro ±1), picco −4,6, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Verifica di sbarramento»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente all'inizio, poi docente 4:3 con fascia gialla; slide «Argomenti» con evidenziazione; max 3 card per slide, testo leggibile; approfondimenti animati (4), pillole di ripasso per tutti i 4 argomenti, ripasso finale, glossario, 4 compiti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo della mappa, sottotitoli.

---

RIGA: Scienze umane · Lez. 1 · L'antropologia: lo studio degli esseri umani · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 1:46] MIGLIORIA · pausa muta di 3,1 s sulla scheda blu «Argomento 1» (oltre 2,5 s)
- [P1 15:23] MIGLIORIA · pausa muta di 3,0 s sulla scheda blu «Argomento 2»
- [P1 10:01-11:43] MIGLIORIA · schermo quasi fermo per circa 102 s sulla slide «Elaborare una cultura» (card accesa sempre la stessa); analogo 2:34-3:55 (81 s): indizio dal json, da confermare
VERIFICATO: durata video = pagina (2399,66 s); 5 soste (Q1-Q4 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica finale»); nessuna risposta mostrata; sigla, copertina con titolo esatto e senza riquadro docente nell'intro animata, argomenti, schede titolo, pillole, ripasso finale, glossario (10 di 12), sigla finale con avviso diritti, intro Compiti e 4 compiti presenti; mappa dell'argomento 3 (legenda BES in alto a destra, colori giusti, titolo = domanda); riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina «SCIENZE UMANE · Pagina N» senza nome; nessun numero di lezione; LUFS −16,6, picco −2,2; nessuna scheda bianca.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore (pronuncia, nome docente detto), sottotitoli; se la sigla finale «Grazie per l'attenzione» ha audio; dimensione esatta dei testi delle mappe (720p, appaiono leggibili); costruzione ramo per ramo della mappa.

---

RIGA: Scienze umane · Lez. 2 · Storia e protagonisti dell'antropologia · Parti: 1 · ESITO: PRONTA
DIFETTI:
nessuno
VERIFICATO: durata video = pagina (2223,98 s); 4 soste (Q1-Q3 sulla scheda QUIZ col titolo dell'argomento, VF sulla scheda «Verifica finale»); nessuna risposta mostrata; sigla, copertina con titolo esatto e senza riquadro docente fino a quando parla, schede titolo, pillole «In breve», quattro mappe del docente (domanda come titolo, legenda BES in alto a destra, colori giusti), glossario, ripasso finale, intro «Compiti» e 4 compiti + frase finale; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina solo «SCIENZE UMANE · Pagina N»; nessun numero di lezione; LUFS −16,3, picco −2,0, nessuna pausa muta; nessuna scheda bianca; nessuna schermata ferma oltre 60 s.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia; la sigla finale con avviso dei diritti (tra la sosta VF 35:00 e l'intro Compiti 35:23) non compare nei fotogrammi campionati: probabile ma non visto; sottotitoli.

---

RIGA: Scienze umane · Lez. 3 · Strategie di adattamento all'ambiente · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 39:51-40:44] MIGLIORIA · i compiti sono su pagine bianche «I compiti del prof» (Compito 1-4 e «Ora tocca a te / Consegna»), non su schede blu scure; manca l'intro «Compiti» di circa 3,5 s in blu scuro (i compiti però ci sono, 4 + frase finale)
- [P1 17:50, 28:02, 36:32] MIGLIORIA · le tre pillole di ripasso hanno la tabella «Da ricordare / In breve» su fondo bianco (la scheda blu scura dura solo 8-10 s); a 36:32 il fotogramma è quasi vuoto (probabile dissolvenza, da confermare)
- [P1 5:37-7:10] MIGLIORIA · una sola card («I cacciatori-raccoglitori oggi») sullo schermo per circa 93 s
- [P1 32:16-33:33] MIGLIORIA · una sola card («Le criticità dello sviluppo») per circa 77 s
- [P1 16:08] MIGLIORIA · approfondimento «Gli allevatori di oggi»: pagina quasi vuota, una sola piccola card in alto a sinistra e nessuna immagine
- [P1 39:32] MIGLIORIA · la scheda della verifica (sosta VF) ha una grafica diversa dalle altre (pulsante play, «Pausa del video · Quiz», «premi Check, poi Continua», titolo «Verifica · Strategie di adattamento» invece di «Verifica finale»); parola straniera «Check»
- [P1 39:06-39:21] MIGLIORIA · la mappa finale ha le scritte dei riquadri tutte in maiuscolo (le regole chiedono maiuscolo/minuscolo) e testo piccolo nei riquadri verdi (circa 19 px a 720p, da confermare ≥ 34 px a 1080p)
VERIFICATO: durata video = pagina (2446,91 s); 5 soste (Q1-Q4 sulla scheda QUIZ col titolo giusto, VF sulla scheda di verifica); nessuna risposta mostrata; sigla, copertina con titolo esatto, riquadro docente 4:3 con fascia gialla solo quando parla; schede titolo argomento; glossario; mappa finale con domanda come titolo e legenda BES; sigla finale con avviso dei diritti; 4 compiti; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −16,6, picco −1,4; nessuna pausa muta.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; costruzione ramo per ramo della mappa; assenza di mappe per argomento (il docente potrebbe averne).

---

RIGA: Scienze umane · Lez. 4 · Sistemi di pensiero e forme espressive · Parti: 1 · ESITO: PRONTA
DIFETTI:
nessuno
VERIFICATO: durata video = pagina (2275,56 s); 5 soste (Q1-Q4 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica finale · Verifica di sbarramento»); nessuna risposta mostrata; sigla, copertina con titolo esatto e senza riquadro docente finché non parla; pillole di ripasso blu scure con righe che si accendono; ripasso finale; glossario (da OCR delle schede scure); intro «Compiti» blu scura e 4 compiti + «Consegna»; riquadro 4:3 con fascia gialla; fondo bianco; piè di pagina solo «SCIENZE UMANE · Pagina N»; nessun numero di lezione; LUFS −16,5, picco −2,9; nessuna pausa muta; nessuna card ferma oltre 60 s.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; la sigla finale con avviso dei diritti (dovrebbe stare tra la sosta VF 36:28 e l'intro Compiti 36:44) non compare nei fotogrammi campionati; non ho visto nessuna mappa del docente né mappa finale (campionamento ogni circa 95 s: potrebbero esserci o il docente non averne fatte); gli approfondimenti (13:25, 18:10) sono pagine bianche con poche card piccole e molto spazio vuoto, per gli argomenti 3 e 4 non ne ho visti.

---

RIGA: Scienze umane · Lez. 5 · Lo sguardo antropologico su parentela, famiglia, genere · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 4:10-5:46] MIGLIORIA · slide «Introduzione alla parentela» (Pagina 4) con una sola card e una sola parola chiave sullo schermo per circa 96 s
- [P1 16:16-17:17] MIGLIORIA · slide «Le forme della discendenza» (Pagina 7) con una sola card ferma per circa 61 s (al limite)
- [P1 29:37] MIGLIORIA · approfondimento «Il matrimonio come scambio»: nel fotogramma campionato la pagina è quasi vuota (solo due etichette e una riga in basso); può essere un'animazione a metà, da confermare
VERIFICATO: durata video = pagina (2585,19 s); 5 soste (Q1-Q4 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica di sbarramento / Verifica finale»); nessuna risposta mostrata; sigla, copertina con titolo esatto e senza riquadro docente fino a quando parla; schede titolo argomento; pillole «Ripasso» blu scure; ripasso finale; glossario («Lessico», da OCR 38:24, 137 s); sigla finale nera con avviso dei diritti (41:25); 4 compiti + frase «Svolgi i compiti…»; riquadro 4:3 con fascia gialla; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −16,1, picco −1,4; nessuna pausa muta.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; l'intro «Compiti» di 3,5 s (tra 41:25 e 41:40 non compare nei fotogrammi: il primo compito appare subito); mappe del docente e mappa finale: non ne ho viste nei fotogrammi campionati.

---

RIGA: Scienze umane · Lez. 6 · Lo sguardo antropologico sul sacro · Parti: 1 · ESITO: PRONTA
DIFETTI:
nessuno
VERIFICATO: durata video = pagina (2873,98 s); 5 soste (Q1-Q4 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica di sbarramento · Dieci domande»); nessuna risposta mostrata; sigla; copertina con titolo esatto, riquadro docente solo quando parla (0:45), intro 2:52 (< 3 min); schede quiz/ripasso/ripasso finale blu scure a tutto schermo; mappa «Che cosa sono i riti, e come si distinguono?» con legenda BES in alto a destra e colori giusti; approfondimenti; intro «Compiti» blu e 4 compiti + «Consegna»; riquadro 4:3 con fascia gialla, viso centrato; slide su fondo bianco; piè di pagina «Scienze umane · Pagina N» senza nome docente; nessun numero di lezione; LUFS −16,3, picco −2,0; nessuna pausa muta; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; la sigla finale con avviso dei diritti (dovrebbe stare tra la sosta VF 45:54 e l'intro Compiti 46:13) non compare nei fotogrammi campionati; glossario (dall'OCR delle schede scure non risulta una scheda «Glossario», e non l'ho visto nel foglio: da controllare); costruzione ramo per ramo della mappa; mappa finale non vista.

---

RIGA: Scienze umane · Lez. 7 · Le grandi religioni del mondo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 49:58] MIGLIORIA · scheda «Ripasso finale · Argomento per argomento»: nel fotogramma l'ultima riga («Sesto: taoismo, confucianesimo e shintoismo…») è tagliata dal bordo inferiore dello schermo e il settimo argomento non si vede; da confermare se è uno scorrimento animato o un testo che esce dallo schermo
VERIFICATO: durata video = pagina (3098,32 s); 8 soste (Q1-Q7 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica finale · Verifica di sbarramento»); nessuna risposta mostrata; sigla; copertina con titolo esatto, riquadro docente solo da 0:45; scheda argomenti a 1:30; schede «Lo sapevi?» (blu), pillole di ripasso blu scure, glossario («Le parole della lezione»), mappa «Quali sono le religioni monoteistiche?» con legenda BES in alto a destra; 4 compiti + «Per finire / Svolgi i compiti…»; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −16,0, picco −1,9; nessuna pausa muta; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; la sigla finale con avviso dei diritti e l'intro «Compiti» di 3,5 s (tra la verifica 50:13 e il compito 1 a 50:28) non compaiono nei fotogrammi campionati; a +2 s dalle soste Q3-Q6 il fotogramma è nero e a Q7 è bianco (probabile dissolvenza dopo la scheda quiz, ma non determinabile senza il video: se durasse oltre 2,5 s lo avrebbe segnalato il controllo delle pause mute, che è vuoto); mappe del docente per gli altri argomenti non viste (campionamento ogni circa 130 s); testo della mappa visto solo a 720p, circa al limite dei 34 px a 1080p.

---

RIGA: Scienze umane · Lez. 8 · Sistemi economici e politici · Parti: 1 · ESITO: PRONTA
DIFETTI:
nessuno
VERIFICATO: durata video = pagina (2430,53 s); 6 soste (Q1-Q5 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica finale»); nessuna risposta mostrata; sigla; copertina con titolo esatto, riquadro docente solo da 0:45, scheda argomenti con evidenziazione; schede titolo argomento, pillole di ripasso e approfondimenti blu scuri a tutto schermo; mappa «Quali sono le caratteristiche dei sistemi politici non centralizzati?» con legenda BES in alto a destra (vista in costruzione); glossario («I termini della lezione»); ripasso finale; 4 compiti + «Consegna»; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −16,0, picco −1,4; nessuna pausa muta; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; la sigla finale con avviso dei diritti (dovrebbe stare tra la verifica 39:05 e il compito 1 a 39:20) e l'intro «Compiti» di 3,5 s non compaiono nei fotogrammi campionati: il compito 1 appare già con l'etichetta «Compiti»; mappe degli altri argomenti non viste; costruzione ramo per ramo della mappa.

---

RIGA: Scienze umane · Lez. 9 · La sociologia: la scienza della società · Parti: 1 · ESITO: PRONTA
DIFETTI:
nessuno
VERIFICATO: durata video = pagina (2267,52 s); 5 soste (Q1-Q4 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica di sbarramento · Verifica finale»); nessuna risposta mostrata; sigla; copertina con titolo esatto, riquadro docente solo da 0:45 (l'elenco argomenti si compone nei primi secondi); pillole di ripasso e ripasso finale blu scuri; mappa dell'argomento 2 e 4 mappe finali («Mappa finale 1 di 4 … 4 di 4», domanda come titolo, legenda BES in alto a destra, colori giusti); approfondimenti; glossario presente (33:51); 4 compiti + «Consegna»; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −15,9, picco −1,5; nessuna pausa muta; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; la sigla finale con avviso dei diritti e l'intro «Compiti» di 3,5 s (tra la verifica 36:37 e il compito 1 a 36:52) non compaiono nei fotogrammi campionati; il glossario è visto solo come elenco dei termini a 33:51 (senza definizioni, da come il fotogramma cade nell'animazione); costruzione ramo per ramo delle mappe.

---

RIGA: Scienze umane · Lez. 10 · Gli autori classici della sociologia · Parti: 1 · ESITO: PRONTA
DIFETTI:
nessuno
VERIFICATO: durata video = pagina (3180,78 s); 6 soste (Q1-Q5 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Ora tocca a te · Verifica finale»); nessuna risposta mostrata; sigla; copertina con titolo esatto, riquadro docente solo da 0:45; scheda argomenti a 1:30; pillole di ripasso blu scure; approfondimenti; glossario («13 di 14» visto); 4 compiti (compito 1 di 4 … 4 di 4) + «Svolgi i compiti qui sotto / Premi Consegna»; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −16,6, picco −2,0; nessuna pausa muta; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; la sigla finale con avviso dei diritti e l'intro «Compiti» (tra la verifica 51:20 e il compito 1 a 51:35) non compaiono nei fotogrammi campionati; mappe del docente e mappa finale: non ne ho viste (campionamento ogni circa 130 s: potrebbero non esistere).

---

RIGA: Scienze umane · Lez. 11 · Le principali sociologie del Novecento · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 intero] MIGLIORIA · picco audio −0,7 dBTP (limite ≤ −1; il controllo rapido lo segnala come ERRORE, esito «DA CORREGGERE»); il volume integrato è a posto (−16,0 LUFS)
- [P1 54:26-55:55] MIGLIORIA · i 4 compiti stanno insieme su una sola pagina «I compiti della lezione» con testo piccolo e fitto (stima circa 28 px a 1080p, al limite dei 30 px, da misurare); il bordo giallo li evidenzia uno alla volta, ma non sono uno per schermata come nelle altre lezioni
- [P1 38:24] MIGLIORIA · slide «Le sociologie comprendenti e l'interazionismo simbolico» (Pagina 27): la terza card scende fino al piè di pagina e ne copre parte della scritta
- [P1 54:11-54:26] MIGLIORIA · l'intro «Compiti» di circa 3,5 s non si vede: dopo la sigla finale compare subito la pagina dei compiti (da confermare, vedi non verificato)
VERIFICATO: durata video = pagina (3351,91 s); 6 soste (Q1-Q5 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica finale»); nessuna risposta mostrata; sigla; copertina con titolo esatto, riquadro docente solo da 0:45; scheda argomenti; pillole di ripasso blu scure; approfondimenti (AGIL, sogno americano, Schütz e Garfinkel); glossario («Le parole della lezione»); sigla finale nera con avviso dei diritti (54:11); 4 compiti presenti; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −16,0; nessuna pausa muta; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; intro «Compiti» (vedi sopra); mappe del docente e mappa finale: non ne ho viste nei fotogrammi campionati; misura esatta dei caratteri dei compiti.

---

RIGA: Scienze umane · Lez. 12 · Norme, istituzioni, devianze e controllo · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 50:56-51:07] MIGLIORIA · sigla finale con l'avviso dei diritti non visibile: la scheda «Verifica di sbarramento» dura 10 s (50:56-51:06) e subito dopo parte l'intro «Compiti» (51:07-51:09), quindi non c'è lo spazio per la sigla di circa 15 s; nelle altre lezioni sta tra la verifica e i compiti (compiti presenti, intro «Compiti» presente)
- [P1 50:54] MIGLIORIA · «Mappa finale della lezione»: nel fotogramma non si vede la legenda dei colori BES in alto a destra (le altre mappe della lezione ce l'hanno); può essere mappa in costruzione, da confermare
- [P1 32:25-34:14] MIGLIORIA · slide «Forme moderne di devianza: il cybercrime e il femminicidio» (Pagina 22) con una sola card per circa 109 s
- [P1 40:06-41:32] MIGLIORIA · slide «Il controllo sociale» (Pagina 26) con una sola card per circa 86 s
VERIFICATO: durata video = pagina (3154,32 s); 7 soste (Q1-Q6 sulla scheda QUIZ col titolo giusto, VF sulla scheda «Verifica di sbarramento · Verifica finale»); nessuna risposta mostrata; sigla; copertina con titolo esatto, riquadro docente solo da 0:45; pillole di ripasso; mappe «Che cosa sono le norme sociali?» e «Quali sono le principali teorie sociologiche sulla devianza?» con legenda BES; mappa finale; approfondimenti; glossario (49:17); intro «COMPITI» blu e 4 compiti + «Consegna»; riquadro 4:3 con fascia gialla, viso centrato; fondo bianco; piè di pagina senza nome docente; nessun numero di lezione; LUFS −16,2, picco −1,7; nessuna pausa muta; nessuna schermata ferma oltre 3 min.
NON VERIFICATO: tagli a metà frase, sincrono, timbro, voci Kore e pronuncia, sottotitoli; costruzione ramo per ramo delle mappe; la slide «Forme moderne di devianza» (cybercrime, 33:57) cade nell'argomento 5 «Le teorie sulla devianza», dopo il quiz 4 sulla devianza (29:11): può essere come il docente ha ordinato il discorso, da controllare; gli approfondimenti (16:25, 23:00) sono slide di solo testo senza immagini.

---

RIGA: Scienze umane · Lez. 13 · La stratificazione sociale e le disuguaglianze · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 15:47–18:13] MIGLIORIA · ordine delle slide non progressivo: «Karl Marx (2/2)» (Pagina 9) compare prima di «Karl Marx (1/2)» (Pagina 8); stesso schema in «classi medie» (1/4 a 30:22, 3/4 a 32:48, di nuovo 1/4 a 35:13) e «mobilità sociale» (2/3 a 37:39, 3/3 a 40:05, 1/3 a 42:31). Può essere voluto (segue il parlato del docente): da controllare con la trascrizione.
- [P1 8:30–10:56] MIGLIORIA · la stessa slide «Il sistema delle caste (1/2)» (Pagina 6) resta oltre 2 minuti; a 8:30 si vede solo la card «I paria», a 10:56 la card «Il sistema delle caste indiano» con «paria» attenuata: da controllare che le card non spariscano.
- [P1 intera] MIGLIORIA · nessuna mappa (né per argomento né mappa finale) e nessun ripasso finale per argomento riconosciuti nei fotogrammi: se il docente ha fatto mappe, mancano; se non le ha fatte va bene (verificare con la master).
VERIFICATO: durata video = pagina (3498,75 vs 3498,74); LUFS −16,3, picco −2,1, nessuna pausa muta, nessun nome nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda Verifica finale); nessuna risposta visibile; copertina con titolo esatto e senza riquadro del docente (compare a 0:45); sigla, schede pillola e quiz in blu scuro a tutto schermo; docente 4:3 con fascia gialla, viso centrato; max 3 card per slide; fondo bianco; piè di pagina «SCIENZE UMANE · Pagina N»; glossario; sigla finale con avviso diritti; 4 compiti + riga finale «Svolgi i compiti…» sullo schermo; nessuna scheda bianca.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, intro «Compiti» da 3,5 s (non visibile nei fotogrammi), sincronia card-voce, immagini degli approfondimenti rispetto al parlato, leggibilità fine dei testi piccoli negli approfondimenti (720p).

---

RIGA: Scienze umane · Lez. 14 · L'industria culturale e la comunicazione di massa · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 6:00] BLOCCANTE · pausa muta di 5,8 s sulla mappa «Che cos'è l'industria culturale?» (oltre 5 s; il controllo rapido la segnala).
- [P1 29:28] BLOCCANTE · pausa muta di 5,8 s sulla mappa «Come si sviluppano la società e la cultura di massa?» (oltre 5 s).
- [P1 41:54] MIGLIORIA · pausa muta di 4,9 s sulla scheda «VERIFICA FINALE» (coincide con la sosta VF; poco sotto 5 s).
- [P1 16:01] MIGLIORIA · pausa muta di 4,0 s sulla scheda di ripasso «Dalla stampa popolare al cinema e alla musica».
- [P1 38:47] MIGLIORIA · pausa muta di 4,6 s sulla scheda di ripasso «L'era digitale e i nuovi media».
- [P1 42:14–43:07] MIGLIORIA · in fondo mancano la sigla finale con l'avviso dei diritti e l'intro «Compiti» con jingle: dalla Verifica si passa direttamente ai compiti.
- [P1 42:14–43:07] MIGLIORIA · i 4 compiti stanno tutti insieme su una sola scheda (testo piccolo, riga finale con bordo giallo), non uno alla volta con il bordo giallo; scheda ferma circa 55 s.
- [P1 ~23:39] MIGLIORIA · slide «Le teorie sociologiche sui mass media» (Pagina 12) con una sola card che resta circa 73 s (dal rilevamento «fermi oltre 30 s»).
VERIFICATO: durata video = pagina (2589,35 vs 2589,34); LUFS −15,9, picco −2,5; nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda VERIFICA FINALE); nessuna risposta visibile; copertina con titolo esatto e senza riquadro docente (compare a 0:45); sigla iniziale; docente 4:3 con fascia gialla e viso centrato; max 3 card; fondo bianco; piè di pagina «SCIENZE UMANE · Pagina N»; due mappe con legenda in alto a destra e colori BES; pillole di ripasso, glossario, ripasso finale argomento per argomento e mappa finale presenti; 4 compiti presenti con riga finale «Svolgi i compiti…»; nessuna scheda bianca vuota.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, dimensione precisa dei testi delle mappe e dei compiti (720p), costruzione ramo per ramo delle mappe, mappe per gli argomenti 2 e 4 (assenti: si assume che il docente non le abbia fatte).

---

RIGA: Scienze umane · Lez. 15 · La religione nella società contemporanea · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 40:02–41:40] MIGLIORIA · in fondo mancano la sigla finale con l'avviso dei diritti e l'intro «Compiti» con jingle: dalla scheda Verifica si passa direttamente ai compiti (che ci sono: 4 compiti + riga «Consegna»).
- [P1 37:21–39:06] MIGLIORIA · non riconosciuto un ripasso finale «argomento per argomento»: dopo il glossario (37:21) c'è solo la mappa finale (39:06); da verificare con la master (la finestra tra i due fotogrammi non è coperta dal foglio).
- [P1 intera] MIGLIORIA · nessuna mappa per argomento (solo la mappa finale a 39:06 e uno schema a frecce nell'approfondimento «Weber» a 18:14): se il docente ne ha fatte per argomento, mancano.
- [P1 piè di pagina] MIGLIORIA (lieve) · il piè di pagina è «Scienze umane · Pagina N» in minuscolo e senza lo stile maiuscolo delle altre lezioni; copertina e slide con sfumature colorate di fondo (non bianco puro) rispetto al modello delle altre lezioni.
VERIFICATO: durata video = pagina (2502,68 vs 2502,63); LUFS −16,5, picco −1,3 (nel limite), nessuna pausa muta, nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda Verifica finale); nessuna risposta visibile; copertina con titolo esatto e senza riquadro docente fino a 0:45 (elenco argomenti vuoto a 0:20, si riempie dopo); docente 4:3 con fascia gialla, viso centrato; max 3 card; pillole di ripasso presenti per gli argomenti 1–3 (4 fuso col glossario non distinguibile); glossario presente; 4 compiti uno alla volta con bordo giallo e riga di consegna; nessuna scheda bianca vuota.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, costruzione ramo per ramo e colori BES della mappa finale (fotogramma intermedio, testo piccolo), pillola dell'argomento 4.

---

RIGA: Scienze umane · Lez. 16 · Il potere e la politica · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 40:55–42:33] MIGLIORIA · in fondo mancano la sigla finale con l'avviso dei diritti e l'intro «Compiti» con jingle: dalla Verifica si passa direttamente a «Compito 1 di 4» (i 4 compiti ci sono, uno alla volta con bordo giallo, più la scheda «Consegna»).
- [P1 intera] MIGLIORIA · mappe solo per gli argomenti 2 e 3 («Quali sono le caratteristiche dello Stato moderno?», «Che cos'è il totalitarismo?»); non vista una mappa finale della lezione. Se il docente non ha fatto altre mappe va bene: da confermare con la master.
VERIFICATO: durata video = pagina (2555,18 vs 2555,13); LUFS −15,7, picco −2,0, nessuna pausa muta, nessun nome docente nel piè di pagina; 6 soste (Q1–Q5 su scheda QUIZ con il titolo giusto dell'argomento, VF su scheda «Verifica finale · 10 domande»); nessuna risposta visibile; copertina con titolo esatto e senza riquadro docente prima di 0:45; docente 4:3 con fascia gialla, viso centrato; max 3 card; fondo bianco; piè di pagina «SCIENZE UMANE · PAGINA N»; 4 approfondimenti, 4 pillole di ripasso, ripasso finale argomento per argomento, glossario (da OCR); mappa del totalitarismo con legenda e colori BES; nessuna scheda bianca vuota.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, costruzione ramo per ramo e dimensione delle scritte delle mappe (a 15:04 la mappa dello Stato moderno è solo all'inizio), glossario (non visto nei fotogrammi), pillola argomento 5 vista a 38:09 ma non il suo jingle.

---

RIGA: Scienze umane · Lez. 17 · La società globale e il suo futuro · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 38:16–39:48] BLOCCANTE · compiti sbagliati/incompleti sullo schermo: in 8 fotogrammi consecutivi (38:16, 38:31, 38:46, 39:01, 39:11, 39:21, 39:31, 39:41, e 39:06 sul foglio) si vede sempre e solo «Compito 4» (Pagina 32 fissa), per circa 90 s senza che cambi; i compiti 1–3 non compaiono mai (la pagina dichiara 4 compiti, struttura OCR: scheda «COMPITI» di 121 s). Nell'altra lezione (16) i compiti compaiono uno alla volta. Da verificare con la master se la voce legge i compiti 1–3 mentre lo schermo resta su «Compito 4».
- [P1 39:54] MIGLIORIA · mancano la sigla finale con l'avviso dei diritti e l'intro «Compiti» con jingle: dalla Verifica si passa direttamente alla scheda compiti; il video termina sulla riga «Svolgi i compiti… Consegna».
- [P1 audio] MIGLIORIA · picco −0,5 dBTP (limite −1); LUFS −16,0 OK.
- [P1 ~2:00–3:48] MIGLIORIA · schermata «Introduzione alla società globale» (Pagina 2–3, due card) ferma circa 109 s (rilevamento «fermi oltre 30 s», visibile nel foglio a 2:29 e 4:09).
- [P1 1:30] MIGLIORIA (da controllare) · slide «Gli argomenti di oggi» a 1:30 con l'argomento 3 mancante (buco tra 2 e 4): probabile fotogramma di costruzione, ma non confermato.
VERIFICATO: durata video = pagina (2396,29 vs 2396,27); nessuna pausa muta, nessun nome docente nel piè di pagina; 6 soste (Q1–Q5 su scheda QUIZ con titolo giusto, VF su scheda «Verifica finale – verifica di sbarramento»); nessuna risposta visibile; copertina con titolo esatto, riquadro docente solo da 0:45; docente 4:3 con fascia gialla, viso centrato; max 3 card; fondo bianco; piè di pagina «SCIENZE UMANE · Pagina N»; pillole di ripasso, glossario animato, mappa concettuale con legenda BES (37:26, in costruzione); nessuna scheda bianca vuota.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, colori e dimensione scritte della mappa a fine costruzione, ripasso finale argomento per argomento (non visto), compiti letti dalla voce.

---

RIGA: Scienze umane · Lez. 18 · Il mondo del lavoro e le sue trasformazioni · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 41:45–43:19] MIGLIORIA (non confermata) · sigla finale con l'avviso dei diritti non vista: dopo la mappa finale (41:39) e la scheda Verifica si passa alla scheda blu «Compiti» (41:54, intro) e a «Compito 1 di 4» (42:09); nessun «Grazie / diritti» prima né dopo nei fotogrammi disponibili.
- [P1 intera] MIGLIORIA (da confermare) · ripasso finale «argomento per argomento» non visto tra il glossario (40:37) e la mappa finale (41:39); da verificare con la master.
VERIFICATO: durata video = pagina (2599,91 vs 2599,87); LUFS −16,2, picco −1,8, nessuna pausa muta, nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda «Verifica di sbarramento»); nessuna risposta visibile; copertina con titolo esatto, riquadro docente da 0:45 (non c'è nell'introduzione animata a 0:20); docente 4:3 con fascia gialla, viso centrato; max 3 card; fondo bianco; piè di pagina «SCIENZE UMANE · Pagina N»; 4 mappe con legenda (concetto centrale/parole chiave…), costruzione visibile a 17:09 e 38:49; pillole di ripasso, glossario, intro «Compiti» a 41:54 e «Compito 1 di 4» in blu scuro.
NON VERIFICATO: i fotogrammi di coda arrivano solo fino a 42:09: il tratto 42:09–43:19 (compiti 2–4, riga «Consegna», eventuale sigla finale) non è visibile; tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato; dimensione delle scritte delle mappe (nel foglio sembrano piccole, da misurare), colori BES completi.

---

RIGA: Scienze umane · Lez. 19 · La società multiculturale · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 31:10–32:33] MIGLIORIA · in fondo mancano la sigla finale con l'avviso dei diritti e l'intro «Compiti» con jingle: dalla scheda «Verifica di sbarramento» si passa direttamente a «Compito 1» (i 4 compiti ci sono, uno alla volta, più la riga «Consegna»).
- [P1 ~24:56–26:13] MIGLIORIA · slide «Oltre il multiculturalismo: la prospettiva interculturale» (Pagina 20) con una sola card visibile per circa 77 s (rilevamento «fermi oltre 30 s», visibile a 25:07).
- [P1 intera] MIGLIORIA (da confermare) · mappe solo per l'argomento 1 («Come sono nate le società multiculturali?», 11:32) e la mappa finale (30:55); nessuna per gli argomenti 2, 3 e 4: va bene solo se il docente non le ha fatte.
VERIFICATO: durata video = pagina (1955,52 vs 1955,50); LUFS −16,1, picco −2,4, nessuna pausa muta, nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda «Verifica di sbarramento · Dieci domande»); nessuna risposta visibile; copertina con titolo esatto «La società multiculturale», senza riquadro docente a 0:20 (compare a 0:45); docente 4:3 con fascia gialla, viso centrato; max 3 card; fondo bianco per le slide; piè di pagina «Scienze umane · Pagina N»; 4 pillole di ripasso, ripasso finale argomento per argomento, glossario, mappe con legenda BES; nessuna scheda bianca vuota; nessuna pausa muta.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, costruzione ramo per ramo della mappa 1 (vista solo all'inizio), dimensione esatta delle scritte delle mappe, colori BES a mappa completa dell'argomento 1.

---

RIGA: Scienze umane · Lez. 20 · La ricerca: concetti e problemi · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 34:26–34:50] MIGLIORIA · sigla finale con l'avviso dei diritti e intro «Compiti» con jingle non confermati: l'OCR rileva il testo dei diritti per 20 s a 34:26, ma i fotogrammi a 34:27 e 34:35 mostrano la scheda «VERIFICA FINALE» e a 34:50 si è già su «COMPITO 1» (etichetta «COMPITI» piccola in alto, nessuna scheda intro dedicata). Da verificare con la master.
- [P1 ~23:24] MIGLIORIA (lieve, da controllare) · nell'approfondimento «Le quattro scale di Stevens» la scritta «A INTERVALLI / zero convenzionale» sembra più larga della sua barra e sfiora la barra «ORDINALE».
- [P1 intera] MIGLIORIA (da confermare) · mappe viste per gli argomenti 1 (9:49) e 4 (33:59) e nessuna per 2 e 3; nessun ripasso finale argomento per argomento riconosciuto (c'è il glossario a 32:28). Va bene se il docente non ha fatto altre mappe.
VERIFICATO: durata video = pagina (2175,08 vs 2175,04); LUFS −16,7, picco −1,4, nessuna pausa muta, nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda «VERIFICA FINALE»); nessuna risposta visibile; copertina con titolo esatto, senza riquadro docente a 0:20 (compare a 0:45); docente 4:3 con fascia gialla, viso centrato; max 3 card; fondo bianco; piè di pagina «SCIENZE UMANE · Pagina N»; 4 pillole di ripasso, 4 approfondimenti, glossario, 4 compiti uno alla volta più riga «Consegna».
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, costruzione ramo per ramo e dimensione delle scritte delle mappe (viste in costruzione), legenda completa dei colori BES a mappa finita.

---

RIGA: Scienze umane · Lez. 21 · La ricerca in antropologia · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 32:17] MIGLIORIA · la chiusura è una scheda «Fine della lezione – La ricerca in antropologia»: manca la sigla finale del kit con l'avviso dei diritti (nessun testo sui diritti visibile) e manca l'intro «Compiti» con jingle (si passa subito a «Compiti 1 e 2 di 4»).
- [P1 32:32–33:55] MIGLIORIA · i compiti compaiono due alla volta («Compiti 1 e 2 di 4», «Compiti 3 e 4 di 4») invece che uno alla volta con il bordo giallo; testo piccolo.
- [P1 33:55] MIGLIORIA · ultimo fotogramma con artefatto grafico: scheda compiti con fondo celeste chiaro, rettangolo nero in alto a destra e etichetta «COMPITI» su riquadro nero; probabile errore di dissolvenza finale, da guardare.
- [P1 intera] MIGLIORIA (da confermare) · nessuna mappa (né per argomento né finale) in tutta la lezione: va bene solo se il docente non ne ha fatte.
VERIFICATO: durata video = pagina (2037,18 vs 2037,13); LUFS −15,8, picco −1,1 (nel limite), nessuna pausa muta, nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda «VERIFICA DI SBARRAMENTO»); nessuna risposta visibile; copertina con titolo esatto «La ricerca in antropologia», senza riquadro docente a 0:20 (compare a 0:45); docente 4:3 con fascia gialla, viso centrato; max 3 card; slide su fondo bianco; piè di pagina «Scienze umane · Pagina N»; 4 approfondimenti, 4 pillole di ripasso, glossario, ripasso finale argomento per argomento, compiti 1–4 presenti; nessuna scheda bianca vuota.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, compiti letti dalla voce, leggibilità fine dei testi piccoli (720p).

---

RIGA: Scienze umane · Lez. 22 · La ricerca in sociologia · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 29:02] MIGLIORIA · la chiusura è una scheda «Fine della lezione – La ricerca in sociologia»: manca la sigla finale del kit con l'avviso dei diritti (nessun testo sui diritti visibile) e manca l'intro «Compiti» con jingle (si passa subito a «Compiti 1 e 2 di 4»).
- [P1 29:17–30:40] MIGLIORIA · i compiti compaiono due alla volta («Compiti 1 e 2 di 4», «Compiti 3 e 4 di 4») invece che uno alla volta con il bordo giallo; testo piccolo; scheda compiti 3–4 ferma circa 45 s.
- [P1 26:13] MIGLIORIA (da confermare) · una sola mappa in tutta la lezione («Quali sono le caratteristiche della ricerca in sociologia?», vista solo all'inizio, con la legenda in alto a destra); nessuna mappa per argomento: va bene solo se il docente non ne ha fatte.
VERIFICATO: durata video = pagina (1842,39 vs 1842,33); LUFS −15,9, picco −1,1 (nel limite), nessuna pausa muta, nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda «VERIFICA DI SBARRAMENTO»); nessuna risposta visibile; copertina con titolo esatto «La ricerca in sociologia», senza riquadro docente a 0:20 (compare a 0:38–0:45); docente 4:3 con fascia gialla, viso centrato; max 3 card; slide su fondo bianco; piè di pagina «Scienze umane · Pagina N»; 4 approfondimenti, 4 pillole di ripasso, glossario, ripasso finale argomento per argomento, compiti 1–4 presenti; nessuna scheda bianca vuota.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, compiti letti dalla voce, costruzione ramo per ramo e colori BES della mappa (vista all'inizio), leggibilità fine dei testi piccoli (720p).

---

RIGA: Scienze umane · Lez. 23 · Ricerche classiche e proposte operative · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 29:05–29:20] MIGLIORIA · manca la sigla finale con l'avviso dei diritti: dalla scheda «Verifica finale» (29:05) si passa direttamente alla scheda «COMPITI – Da svolgere e consegnare» (29:20), seguita da compiti 1–4 uno alla volta e dalla scheda «Consegna» (ben fatti).
- [P1 1:30 e 1:55] MIGLIORIA (da guardare) · in due fotogrammi (slide «Gli argomenti di oggi» a 1:30 e «Ricerche-modello nelle Scienze umane» a 1:55) l'intero fondo appare grigio chiaro invece che bianco puro; può essere una dissolvenza ma compare in due campioni distinti.
- [P1 intera] MIGLIORIA (da confermare) · nessuna mappa (né per argomento né finale) in tutta la lezione: va bene solo se il docente non ne ha fatte.
VERIFICATO: durata video = pagina (1845,06 vs 1845,00); LUFS −16,9, picco −1,4, nessuna pausa muta, nessun nome docente nel piè di pagina; 5 soste (Q1–Q4 su scheda QUIZ con titolo giusto, VF su scheda «Verifica / Verifica finale»); nessuna risposta visibile; copertina con titolo esatto «Ricerche classiche e proposte operative», senza riquadro docente a 0:20 (compare a 0:45); docente 4:3 con fascia gialla, viso centrato; max 3 card; fondo bianco nelle slide; piè di pagina «SCIENZE UMANE · Pagina N»; approfondimenti animati, pillola di ripasso (13:27), glossario, «RIPASSO FINALE» argomento per argomento, intro «COMPITI», compiti 1–4 e riga di consegna; nessuna scheda bianca vuota.
NON VERIFICATO: tagli a metà frase, sincrono labiale, timbro, voci Kore e pronunce, jingle, sincronia card-voce, immagini rispetto al parlato, compiti letti dalla voce, pillole di ripasso degli argomenti 1, 3 e 4 (viste solo la 2 a 13:27; le altre possono essere fuse con le schede dark vicine), durata dell'intro «Compiti» (3,5 s).
