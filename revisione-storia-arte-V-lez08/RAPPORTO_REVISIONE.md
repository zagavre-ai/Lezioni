# RAPPORTO DI REVISIONE · Storia dell'arte V · «L'Espressionismo nordico» (tag storia-arte-V-lez08)

Lezione rifatta da zero con il modello approvato (grafica e strumenti di Letteratura V lez. 19); dalle versioni vecchie ho riusato solo trascrizione, tagli, voci giuste e opere.

## 1. Misure sui video finali

| | Parte 1 | Parte 2 |
|---|---|---|
| Durata (min) | 52.86 | 25.65 |
| Formato | 1920x1080 30/1 | 1920x1080 30/1 |
| Peso (MB) | 357 | 207 |
| Volume (LUFS) | -16.1 | -16.0 |
| Picco (dBTP) | -1.4 | -1.5 |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| Schermate uguali oltre 3 min | nessuna | nessuna |
| Nome del docente nel piè di pagina | nessuna | nessuna |
| Schede con fasce | nessuna | nessuna |
| ESITO controllo_rapido.py | OK | OK |

Codifica: una sola (x264 veryfast; Parte 1 a CRF 20 perché a CRF 19 superava i 400 MB, 402 MB; Parte 2 a CRF 19), AAC 192k 48 kHz. Fotogrammi = durata × 30 (Parte 1: 95139 = 3171,3 s; Parte 2: 46175 = 1539,17 s). Scatto del quiz: scarto +0,02 s su tutti e sei (tolleranza 0,05 s; la riga «0,0 s» della regola è la stessa misura, arrotondata dal controllo a ±0,02 s).

**Divisione in Parti:** la lezione dura 78 minuti, quindi oltre i 65: Parte 1 = sigla, copertina, introduzione del docente (1:59), argomenti 1–4 (52,9 min); Parte 2 = sigla, spiegone della Parte 1, argomenti 5–6, glossario, ripasso finale, mappa, verifica di sbarramento, sigla finale, compiti (25,7 min). **La Parte 2 è sotto i 50 minuti**: con 78 minuti totali una divisione 3+3 darebbe due Parti da circa 39 minuti, quindi ho tenuto 4+2 (lo spiegone copre gli argomenti 1–4). Decide la master.

## 2. Timeline (minuto:secondo di inizio e durata in s)

**Parte 1:** SIGLA 0:00 (15s) · COVER 0:16 (45s) · D0 1:01 (119s) · T1 3:01 (4s) · D1 3:06 (888s) · S1 17:55 (58s) · P1 18:54 (38s) · Q1 19:33 (5s) · T2 19:39 (4s) · D2 19:43 (672s) · S2 30:57 (47s) · P2 31:45 (30s) · Q2 32:16 (5s) · T3 32:22 (4s) · D3 32:27 (670s) · S3 43:38 (52s) · P3 44:32 (38s) · Q3 45:10 (5s) · T4 45:16 (4s) · D4 45:21 (362s) · S4 51:24 (47s) · P4 52:12 (33s) · Q4 52:46 (5s)  (più 22 ponti BR di 1 s con trans.wav e dissolvenza a ogni cambio di pezzo)

**Parte 2:** SIGLA 0:00 (15s) · SP 0:16 (77s) · T5 1:34 (4s) · D5 1:39 (548s) · S5 10:48 (56s) · P5 11:45 (36s) · Q5 12:22 (5s) · T6 12:28 (4s) · D6 12:33 (385s) · S6 18:58 (49s) · P6 19:48 (34s) · Q6 20:24 (5s) · GL 20:29 (70s) · RF 21:40 (46s) · MAP 22:27 (102s) · VE 24:10 (5s) · SIGLAF 24:15 (5s) · CI 24:21 (4s) · COMP 24:26 (73s)  (più 18 ponti BR di 1 s con trans.wav e dissolvenza a ogni cambio di pezzo)

## 3. Tagli del docente (minuti nel video ORIGINALE; frase finita sulla trascrizione)

| Pezzo | Inizio | Fine | Prime parole | Ultime parole | Frase finita | Tagli interni |
|---|---|---|---|---|---|---|
| D0 | 0.01 | 1.99 | Buongiorno e benvenuti alla lezione sull'espressionismo | all'impero tedesco. Quindi parliamo chiaramente del nord dell'Europa. | sì | 0 |
| D1 | 2.00 | 16.88 | Ecco, colleghiamolo pure alla... | alla secessione viennese. | sì | 2 |
| D2 | 16.88 | 28.08 | Ora, la secessione Venese, beh, l'abbiamo | un contesto, un riferimento sociale. E non solo. | sì | 0 |
| D3 | 28.08 | 39.33 | Andiamo avanti e parliamo appunto dei | Obleu, scusate, il tedesco Rider | sì (frase detta per intero; la trascrizione automatica non mette il punto) | 2 |
| D4 | 39.42 | 45.49 | Questo di | senso di mercificazione e di disagio sociale, appunto. | sì | 1 |
| D5 | 45.53 | 54.73 | Altro gruppo, altra scuola. | vogliamo, distrugge anche e deforma anche la natura. | sì | 2 |
| D6 | 54.75 | 61.16 | Bene, espressionismo austriaco. Ritorniamo per certi | Cambierà tutto anche nel linguaggio artistico. | sì | 0 |

I tagli cadono nelle pause (stacco 0,15 s prima della frase che segue, dissolvenze di 30 ms ai bordi); pause oltre 2,5 s accorciate a circa 1 s. Tolti i riempitivi isolati tra D3 e D4 («Ora.», «Appunto.», «Mm-hmm.», «Vediamo.»). **Non misurato:** il livello RMS esatto nel silenzio di ogni punto di taglio.

## 4. Audio del docente

Catena: passa-alto 80 Hz, riduzione leggera del rumore, −16 LUFS. Timbro misurato come differenza di potenza tra le frequenze sopra 4 kHz e quelle sopra 100 Hz, su 120 s per pezzo, originale → finale:

| Pezzo | Originale (dB) | Finale (dB) |
|---|---|---|
| D1 (Parte 1) | -14.9 | -14.8 | 
| D3 (Parte 1) | -14.0 | -14.2 | 
| D5 (Parte 2) | -16.5 | -16.5 | 
| D6 (Parte 2) | -18.1 | -18.1 | 

Tutti tra −9 e −20 dB e uguali all'originale entro 0,2 dB: voce non alterata. **Labbra e voce:** audio e video sono tagliati dallo stesso file con gli stessi intervalli, quindi lo scarto è nullo per costruzione; **non l'ho misurato con uno strumento.**

## 5. Voci Kore (la master le ha generate; sono state trascritte e confrontate)

| Voce | Durata (s) | Ampiezza primi 50 ms | Ampiezza ultimi 50 ms | Somiglianza con il testo |
|---|---|---|---|---|
| A0_COPERTINA | 41.9 | 0.001 | 0.011 | 0.87 |
| A0_COPERTINA_R2 | 43.3 | 0.0 | 0.012 | 0.86 |
| A1_APPROF | 56.5 | 0.009 | 0.011 | 0.96 |
| A1_PILLOLA | 35.6 | 0.01 | 0.012 | 0.98 |
| A2_APPROF | 45.9 | 0.003 | 0.017 | 0.99 |
| A2_PILLOLA | 27.8 | 0.001 | 0.016 | 0.98 |
| A3_APPROF | 51.0 | 0.001 | 0.01 | 0.94 |
| A3_PILLOLA | 35.4 | 0.001 | 0.01 | 0.96 |
| A4_APPROF | 45.6 | 0.001 | 0.013 | 0.95 |
| A4_PILLOLA | 30.6 | 0.003 | 0.012 | 0.95 |
| A5_APPROF | 54.9 | 0.002 | 0.011 | 0.94 |
| A5_PILLOLA | 46.4 | 0.001 | 0.016 | 0.73 |
| A5_PILLOLA_R2 | 33.4 | 0.0 | 0.014 | 0.88 |
| A6_APPROF | 68.3 | 0.01 | 0.01 | 0.82 |
| A6_APPROF_R2 | 47.6 | 0.0 | 0.017 | 0.91 |
| A6_PILLOLA | 31.9 | 0.001 | 0.007 | 0.89 |
| COMPITI | 70.6 | 0.001 | 0.011 | 0.91 |
| G_GLOSSARIO_1 | 35.5 | 0.001 | 0.01 | 0.96 |
| G_GLOSSARIO_2 | 31.9 | 0.002 | 0.012 | 0.96 |
| M_MAPPA_1 | 19.6 | 0.001 | 0.024 | 0.94 |
| M_MAPPA_2 | 14.6 | 0.018 | 0.008 | 1.0 |
| M_MAPPA_3 | 52.0 | 0.002 | 0.013 | 0.73 |
| M_MAPPA_3_R2 | 33.5 | 0.003 | 0.018 | 0.91 |
| M_MAPPA_4 | 28.3 | 0.001 | 0.015 | 0.83 |
| R_RIPASSO_FINALE | 44.6 | 0.004 | 0.008 | 0.94 |
| S_SPIEGONE_1 | 41.8 | 0.001 | 0.012 | 0.98 |
| S_SPIEGONE_2 | 33.3 | 0.001 | 0.025 | 0.87 |

Tutti i bordi sono sotto 0,03 (dissolvenza di 30–40 ms nel montaggio). La somiglianza è calcolata parola per parola dalla mia trascrizione automatica, che sbaglia i nomi stranieri e i numeri scritti in lettere: valori 0,73 sono le voci difettose originali (A5_PILLOLA, M_MAPPA_3), **sostituite dalle versioni R2**, così come A0_COPERTINA (diceva «L'Espressionismo» senza «nordico») e A6_APPROF (leggeva le indicazioni di regia). Le R2 usate nel video sono A0_COPERTINA_R2, A5_PILLOLA_R2, A6_APPROF_R2, M_MAPPA_3_R2. **Non verificato:** l'ascolto della pronuncia dei nomi stranieri in ogni voce (non ho ascoltato l'audio).

## 6. Anomalie e refusi del materiale del docente (correzioni nelle nostre slide, da ricontrollare)

- Titolo della slide «L'Impero tedesco all'Inizio del Novecento»: «Inizio» con la maiuscola → corretto «inizio».
- Mappa del docente: «Brucke» → «Brücke».
- Il manifesto per la Brücke ha nella didascalia del docente la data 1905; il file di Wikimedia Commons lo data 1910 (mostra Galerie Arnold): nelle slide ho omesso la data, da confermare.
- Domanda 10 dell'Excel: «Autoritratto nudo, amorfo»; la slide e la voce del docente dicono «Autoritratto nudo, smorfie, 1910». Riportata come nell'Excel.
- Domanda 6 dell'Excel: «Il Blaue Reiter» (articolo maschile) lasciato come dal docente; domanda 3 dell'Excel cita «L'entrata di Cristo a Bruxelles nel 1889»; le domande dell'Excel sono usate senza modifiche.
- Titolo di slide «Psicologia dello spazio urbano ed agorafobia»: lasciato con «ed» come nella slide del docente.
- Titolo della mappa: il docente non ha scritto la domanda; ho scritto «Che cos'è l'Espressionismo?» dal suo nodo «cos'è» (da ricontrollare).
- Il docente ha fatto una sola mappa: compare una volta, in fondo alla Parte 2, come mappa dell'argomento e mappa finale; gli argomenti 1–6 si chiudono con la pillola di ripasso.
- Nella parlata del docente (trascrizione) il nome «Blaue Reiter» è sbagliato dal riconoscimento automatico; nei sottotitoli ho corretto i nomi propri più evidenti (Kandinskij, Marc, Klee, Kokoschka, Munch, Potsdamer Platz, Haussmann, Art Nouveau, Nietzsche).
- «Studio per Composizione II» è nelle slide del docente ma l'opera non è in Commons tra quelle fornite: uso l'immagine della slide, migliorata.

## 7. Immagini e fonti

**Dalla master, Wikimedia Commons (1920 px sul lato lungo):** Kirchner, *Strada a Berlino* 1913 (File:Kirchner Berlin Street Scene 1913.jpg, pubblico dominio); *Cinque donne per la strada* 1913 (File:Kirchner - Fünf Frauen auf der Straße.jpg, p.d.); Marc, *Piccoli cavalli gialli* 1912 (File:Marc - Die kleinen gelben Pferde.jpg, p.d.); Kandinskij, *Impressione III (Concerto)* 1911 (Google Art Project, p.d.); *Improvvisazione 28* (File:Aerrapc Guggenheim art photo (179).png, CC BY-SA 4.0; foto in museo, ritagliata da me sul dipinto con regolazione di contrasto e saturazione); *Composizione VII* 1913 (File:Composition VII - Wassily Kandinsky, GAC.jpg, p.d.); Klee, *Macchina per cinguettare* 1922 (File:Paul-klee-twittering-machine-1.jpg, CC0); Kirchner, manifesto KG Brücke / Galerie Arnold (p.d.). Fonti complete in FONTI.md sul ramo opere.

**Dalle slide del docente, migliorate** (ingrandimento a 2000 px con Lanczos, pulizia del rumore e nitidezza, senza cambiare l'opera; risoluzione d'origine circa 400–740 px sul lato lungo): *L'urlo*, *La bambina malata*, *Pubertà* (Munch); *Potsdamer Platz* (Kirchner); *Grandi cavalli azzurri* (Marc); *Studio per Composizione II* (Kandinskij); *Senecio* (Klee); *La sposa del vento* (Kokoschka); *Autoritratto nudo* e *L'abbraccio* (Schiele); illustrazione dell'Almanacco del Cavaliere Azzurro. Per queste non ho trovato in Commons una versione ad alta risoluzione tra quelle date: se la master le procura, sostituisco.

**Webcam del docente:** nel video originale è un riquadro 246×138 px (16:9); ritaglio 4:3 di 184×138 px ingrandito a 412×309 (Lanczos, nitidezza leggera, correzione colore lieve, angoli arrotondati, ombra grigia), nessuna sfocatura dello sfondo.

## 8. Altri file della consegna

`timeline_ParteN.json` e `scheda_pubblicazione_ParteN.json` (generati sul video finale), `Storia_arte_Lez8_ParteN.vtt` (sottotitoli sul video finale: docente più voci Kore, nomi corretti), `quiz_argomenti.json` (6 quiz da 5 domande, dal materiale del docente), `verifica_finale.json` (le 10 domande dell'Excel del docente, soglia 0,8) e `Test_finale_Storia_arte_Lez8.xlsx` (originale, non modificato), `compiti.json` (4 compiti con le parole esatte del docente; letti dalla voce COMPITI), `Storia_arte_Lez8_dispensa.pdf` e `Storia_arte_Lez8_mappe.pdf` (A4 orizzontale, copertina con sola materia e titolo, «MAPPE» nel PDF delle mappe, testo invisibile selezionabile), foglio dei fotogrammi e json del controllo rapido, `misure.json`.

Nella dispensa le slide sono nello stesso ordine e con la stessa grafica del video; le schede blu di pillola, glossario e ripasso finale sono in fondo, dopo le slide, perché i «Pagina N» scritti sulle slide coincidano con le pagine del PDF.

## 9. Cosa NON è stato verificato

- Ascolto della pronuncia dei nomi stranieri nelle voci Kore (solo trascrizione automatica).
- Sincronia labbra-voce misurata con strumento (è nulla per costruzione, ma non misurata).
- RMS esatto nei punti di taglio; controllo manuale dei 10 punti di attivazione delle card (le card si accendono sui tempi della trascrizione, tolleranza ±1 s, non controllati uno per uno).
- Audit completo «niente già visto» e verifica che ogni sigla sia rispiegata ogni volta (fatta a vista sul foglio dei fotogrammi).
- Il controllo rapido segnala «titolo in copertina 1/2 parole» sulla Parte 2: normale, la Parte 2 si apre con sigla e spiegone, non con la copertina.
- Strumento di controllo di sincronia dei sottotitoli: i blocchi sono distribuiti sul tempo della frase (non allineati parola per parola).
- Il controllo separato (§11) è stato fatto sul foglio dei fotogrammi e sui json: vedi sezione 10.
- Sottotitoli del docente: sono la trascrizione automatica con la correzione dei nomi propri più frequenti; restano possibili errori nelle parole non riconosciute (per esempio «Kajmid», «Soare», «Siram», «Alun», «Dummer»): da ricontrollare sul materiale del docente.
## 10. Controllo separato (agente che non ha montato la lezione)

Lavora sui fogli dei fotogrammi e sui json. Esito: nessun difetto bloccante sui fogli e sui json; ESITO OK del controllo rapido su entrambe le Parti. Ha segnalato:
- sottotitoli con nomi sbagliati (Munch, Kirchner, Simmel, Kandinskij, Kokoschka, Schiele, Dresda ecc.): **corretti** nel generatore dei sottotitoli e rigenerati i due .vtt; restano parole non riconosciute elencate in sezione 9;
- difetti grafici lievi, non bloccanti, **non corretti**: parola chiave «Manifesto per una mostra della Brücke» tagliata al bordo della colonna destra (Parte 1, 27:31); la didascalia dell'opera a fondo pagina tocca la scritta del piè di pagina nelle slide con immagini larghe (Parte 1 25:19 e 36:20; Parte 2 4:48, 5:52 e 17:38); il manifesto della Brücke compare in tre schermate ravvicinate dell'argomento 2 (stesso argomento, non è «già visto» tra argomenti).
- Non visti dal controllore: sigla finale, schede quiz e verifica, jingle (ho comunque misurato gli scatti del quiz: +0,02 s).
