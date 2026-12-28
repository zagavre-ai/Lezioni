# Controllo indipendente · Scienza e cultura dell'alimentazione · «Origine animale» · Parte 1 e Parte 2

Controllore: sessione separata, non ha montato la lezione. Non è stato corretto nulla.
Metodo: foglio fotogrammi Parte 1, fotogrammi estratti con ffmpeg (circa 90 in tutto), differenze fra fotogrammi a 1 s su tutta la zona delle card (Parte 1 e 2), silencedetect e ebur128 sull'audio, confronto con trasc.json, pdf.txt, .vtt, json di consegna.

## Cosa manca nella consegna
- **Parte 2: nessun controllo rapido.** `build/ctl/` è vuota. Ho rilanciato `controllo_rapido.py` sulla Parte 2: dopo 20 minuti era fermo allo 0 % di CPU, senza figli ffmpeg. L'ho fermato. L'altra copia (pid 1129, non mia, avviata alle 22:22) è ferma nello stesso modo. «Un controllo che non finisce non è un esito»: per la Parte 2 mancano foglio dei fotogrammi e json. Ho misurato io a parte: volume −16,7 LUFS, picco campione −3,2 dBFS, nessuna pausa mute oltre 2,5 s (soglia −45 dB), 83 624 fotogrammi = 2787,47 s × 30.

## Difetti (per gravità)

### Gravi (da decidere alla master)
1. **Card non sincronizzate con la voce** (§4). Su 13 punti controllati, 7 sono fuori ±1 s e 2 sono al limite (tabella sotto). Cause viste:
   - molte card sono frasi del PDF che la prof non dice in quel punto;
   - `align.json` (file di lavoro del montatore) dà punteggio < 0,3 a 42 card su 163 e < 0,5 a 69 su 163;
   - casi estremi: card della tracciabilità accesa 96 s prima che la prof ne parli (Parte 1, 40:18); card «frodi» accesa 16 s prima (Parte 2, 7:27); card «farsi pulire il pesce» (Parte 2, 28:00) mai detta dalla prof nel punto in cui è accesa.
2. **Controllo rapido della Parte 2 non prodotto** (vedi sopra). Obbligatorio (§11).
3. **Immagini non pertinenti negli approfondimenti** (§4, «mai immagini di repertorio»), da valutare come «immagine di un altro argomento»:
   - Parte 2, A4, 6:08: la bancarella (la stessa illustrazione della copertina) mentre la voce legge acqua e vitamine;
   - Parte 2, A4, 10:48: paesaggio con mucche e goccia mentre il testo parla di tracciabilità e frodi.

### Non bloccanti
4. **Una sola card per più di 60 s / schermata uguale per più di 90 s** (regola Caputi). Intervalli senza alcun cambiamento nella zona delle card, tutti verificati con fotogrammi:
   - Parte 1: 4:08–5:40 (92 s), 6:06–7:20 (74 s), **8:54–11:24 (150 s)**, 20:21–21:49 (88 s), 48:05–49:42 (97 s). Sul foglio: 10:20 e 12:38 stessa card.
   - Parte 2: 4:37–5:40 (62 s), 9:05–10:23 (79 s), **13:05–15:36 (151 s)**, 16:57–18:38 (100 s), 29:47–30:47 (60 s).
5. **Ripasso 3 della Parte 1 (circa 53:21–54:00)**: la quinta card, accesa, si sovrappone al piè di pagina («SCIENZA E CULTURA… PAGINA 64») e sfora la scheda. Gli altri ripassi che ho visto (P1, P2, Parte 2 P4, P5, P6) sono a posto.
6. **Sottotitoli**:
   - parole sbagliate: «La **Lezione** dei caprini» (25:50) e «Nella **Lezione**» (27:30), che nella trascrizione sono «selezione»; «modo la **profilità**» (10:25); «**Uh** con quella che è la sigla» (20:25);
   - incespicamenti rimasti: «É,» (Parte 1, 45:16); «É, uh…» (Parte 2, 34:23);
   - numeri delle voci Kore scritti in lettere e incollati: «quindicimilaquattrocento» (Parte 2, 11:01 e 37:11); anche «meno diciotto gradi» e «il trentasette» restano in lettere.
7. **Sigla SEUROP non rispiegata** nel ripasso della Parte 1 (31:01: «La griglia SEUROP valuta…») e nel testo del compito 2. A voce non verificato (§5 BES).
8. **Numero di pagina**: Quiz 3 «PAGINA 63» dopo il ripasso «PAGINA 64» (ordine invertito); Quiz 1 ha lo stesso numero del ripasso (16); lo spiegone della Parte 2 e la sigla ripartono da «PAGINA 1/2».
9. **Silenzi vicini al limite**: circa 2,2–2,3 s a −50 dB a ogni passaggio D→A e S→C (massimo 2,44 s a 0:15). Sotto 2,5 s, quindi conformi ma al limite.
10. **Parte 2 dura 46,5 min** (Parte 1: 55,1). Sotto i 50 minuti della regola, ma la lezione è corta e il materiale è solo suo (ammesso da §3.6).
11. **Fine dei pezzi**: `tabella_tagli.json` chiude D0 con «Um a utilizzare…» e D1b con «ehm indicate…», quindi le ultime parole contengono incespicamenti. Non ho riascoltato l'audio.
12. **Mappe**: testo del corpo circa 34 px (cap height 24 px misurata), cioè al limite. La legenda in alto a destra è piccola (circa 18–20 px).

## Checklist
1. **Piè di pagina**: OK. Sul foglio della Parte 1 (24 fotogrammi) e su circa 60 miei fotogrammi: solo «SCIENZA E CULTURA DELL'ALIMENTAZIONE · PAGINA N». Il nome compare solo nella fascia gialla. Né «Prof.» né «Caputi» nei .vtt.
2. **Schede blu e fondo bianco**: OK. Titoli, ripassi, quiz, glossario, riepilogo e compiti sono in blu scuro a tutto schermo, senza fasce. Le slide sono su bianco puro. Eccezione: difetto 5. Gli approfondimenti (A*) sono su fondo bianco.
3. **Riquadro docente**: OK. Tondo ripulito nella colonna destra con fascia gialla («Prof.ssa Piera Caputi · SCIENZA E CULTURA DELL'ALIMENTAZIONE»). Nella copertina (18–58 s) e nello spiegone (Parte 2, 17–104 s) nessun riquadro. NON verificato: rapporto di scala col tondino originale.
4. **Pause e schermate fisse**: pause OK (Parte 1: json vuoto; Parte 2: misura mia, nessuna sopra 2,5 s). Schermate fisse NON OK (difetto 4).
5. **Quiz e verifica**: 6 quiz × 5 domande e verifica da 10 domande (json). Visto «domanda 10 di 10» e «almeno l'80 %». Nei fotogrammi che ho guardato (Q1 a 912 s e 960 s; Q3 da 3238 a 3308 s; verifica domanda 10) nessuna risposta evidenziata. NON verificato visivamente: Q2, Q4, Q5, Q6, le altre 9 domande della verifica e lo scatto del jingle (preso come dato: +0,002 s).
6. **Sigla finale e compiti**: OK. Sigla nera con «GRAZIE PER L'ATTENZIONE» che si scrive e avviso dei diritti in un riquadro in basso (2679 s). Poi «DA FARE A CASA · Compiti» (2686 s), cinque compiti uno alla volta con bordo giallo, letti dalla voce (cue .vtt «Prima domanda: …»), poi «Svolgi i compiti qui sotto e premi Consegna…». Il testo dei 5 compiti coincide con il PDF dei compiti della prof. NON verificato: avviso a 24 px bianco e centrato, jingle all'orecchio (c'è audio non muto in 2680–2690), tempi di ogni compito rispetto alla voce.
7. **Sincronia**: NON OK (tabella).
8. **Mappe**: legenda BES presente in tutte e 5 le mappe finali (e nella M1 a metà costruzione, 14:05 Parte 1). Titolo = domanda in tutte. Scritte circa 34 px (difetto 12). Costruzione ramo per ramo: vista solo in un fotogramma (P1 14:05, due rami su tre). NON verificati: fedeltà alle mappe della prof (nel ramo ci sono solo le mappe 1 e 3), accensione in giallo a voce, 4 s di mappa intera.
9. **Sottotitoli**: nessuna sovrapposizione e nessuna cue con durata ≤ 0 (951 cue Parte 1, 755 Parte 2). SEUROP, Anisakis, Salmonella, FAO, IARC scritti bene. Nessun «ehm» e nessun «um» come parola. Restano «Uh» e «É,». Errori di parola: difetto 6.
10. **Copertina**: OK. Titolo «Origine animale», con «VIDEOLEZIONE» e «Scienza e cultura dell'alimentazione», senza numero di lezione né nomi di programmi. Le slide «ARGOMENTO N» e «Quiz N» sono numeri di argomento, non di lezione.
11. **Numeri di lezione o nomi di programmi**: nessuno trovato su foglio, circa 60 fotogrammi e .vtt (cercati Lezione N, Excel, ffmpeg, Kore, Python, Canva).
12. **Numeri del PDF**: coerenti. 15.400 L per 1 kg di vitello (card Parte 2 e mappa 5); FAO 37 Mediterraneo (mappa 4); Anisakis −20 °C per 24 h (glossario, ripasso, approfondimento, mappa); congelamento −18 °C; refrigerazione 0/+4 °C; sterilizzazione 115–120 °C per 20–60 min; sale dal 2 % al 40 %. Nessuna incongruenza trovata. Nel ripasso e nel glossario «meno venti gradi» corrisponde al PDF.

## Tabella punto 7: sincronia card–voce

Tempi misurati sul video (cambio del bordo giallo, passo 0,2 s). Il tempo della prof viene da trasc.json mappato con edl.json (t0 e pause accorciate); controllato contro le cue del .vtt (accordo entro 0,1 s: «Un'altra situazione importante…» 7:43,75; «Quali sono le tecniche…» 33:30,0). Quindi l'errore dovuto alle pause è trascurabile.

| # | Parte | Minuto video | Card che si accende | Frase della prof (inizio) | Scarto | Entro ±1 s |
|---|---|---|---|---|---|---|
| 1 | 1 (D1a) | 7:19,8 | «Il colore della carne deriva dalla mioglobina…» | «Infine andiamo a parlare del colore della carne stessa» (7:12,5) | +7,3 s (+3,3 s dalla frase successiva, 7:16,5) | NO |
| 2 | 1 (D2b) | 25:36,4 | «Gli esemplari adulti sono la pecora e il montone…» | «Nel momento in cui invece ci spostiamo negli esemplari adulti…» (25:33,9) | +2,5 s a livello di frase (−0,3 s sulla parola «esemplari adulti») | NO |
| 3 | 1 (D2b) | 26:26,0 | «Gli equini comprendono il puledro, il cavallo e l'asina…» | «Nella sezione degli equini invece abbiamo il puledro» (26:25,35) | +0,65 s | sì |
| 4 | 1 (D3a) | 33:30,4 | «Le tecniche più comuni sfruttano le basse temperature…» | «Quali sono le tecniche più utilizzate?» (33:30,0) | +0,4 s | sì |
| 5 | 1 (D3b) | 40:18,2 | «La tracciabilità e l'etichettatura sono strumenti essenziali…» | In quel punto la prof parla del pH («abbassando il pH…», 40:17). Dell'etichetta parla solo a 41:54 | −96 s (card in anticipo) | NO |
| 6 | 1 (D3b) | 42:18,6 | «Gli insaccati si suddividono ulteriormente in base al trattamento…» | «Come si vanno a suddividere ulteriormente gli insaccati?» (42:18,0) | +0,6 s | sì |
| 7 | 1 (D3c) | 50:32,4 | «L'eccesso di sodio è responsabile dell'ipertensione arteriosa…» | «Quindi perché è importante tenere sotto controllo anche questa dinamica…» (50:26,4); la parola «ipertensione» a 50:31,9 | +6,0 s a livello di frase (+0,5 s sulla parola) | NO (frase) / sì (parola) |
| 8 | 2 (D4a) | 2:09,8 | «Inoltre, è composta per il 60 %–75 % da acqua…» | «…e al suo interno possiamo trovare il 60–75 % di acqua» (2:10,5) | −0,7 s | sì |
| 9 | 2 (D4b) | 7:27,6 | «Questo sistema protegge i consumatori da frodi, come l'uso di sostanze anabolizzanti…» | «Un'altra situazione importante che aiuta a tutelare la tracciabilità… frodi» (7:43,75) | −16,1 s (card in anticipo) | NO |
| 10 | 2 (D5b) | 20:05,6 | «teleostei (pesci ossei come orata o tonno)» | «…in base al loro scheletro» (19:53,8); «teleostei» a 20:06,6 | −1,0 s sulla parola; +11,8 s sulla frase | al limite |
| 11 | 2 (D5b) | 21:13,2 | «semigrassi (3–10 %, come l'acciuga o il dentice)» | «…i semi grassi con un valore tra il 3 e il 10 %» (parola a 21:07,4) | +5,8 s | NO |
| 12 | 2 (D6a) | 28:00,4 | «Per garantire la massima sicurezza alimentare, è consigliabile farsi pulire il pesce…» | Frase non pronunciata. In quel punto: «valve aperte… animale morto» (27:55,5) | n.d. (la card non corrisponde alla voce) | NO |
| 13 | 2 (D6b) | 34:02,4 | «Si distinguono in ottopodi (dotati di otto tentacoli…)» | «In questo caso i primi hanno otto tentacoli e… il polpo» (34:05,8) | −3,4 s (anticipo) | NO |

Esito: entro ±1 s sulla frase solo 4 punti su 13 (3, 4, 6, 8). Altri 2 (7 e 10) tornano solo sulla parola chiave. 7 punti sono chiaramente fuori.

## Non verificato
- Controllo rapido e foglio dei fotogrammi della Parte 2 (non prodotti, vedi sopra).
- Taglio a metà frase, timbro e sincronia labbra-voce (richiedono audio e video originali): non controllati. Nessun fotogramma fermo del docente rilevato nei fotogrammi guardati, ma non l'ho misurato.
- Quiz Q2, Q4, Q5, Q6 e le altre domande della verifica: non guardati.
- Scatto del jingle del quiz: preso come dato.
- Pronuncia dei nomi stranieri e latini nelle voci Kore, numeri e date nelle voci, bordi audio sotto 0,03: non ascoltati.
- Fedeltà delle mappe ridisegnate alle mappe della prof, accensione ramo per ramo e 4 s finali.
- Dimensione esatta del tondo rispetto all'originale; avviso diritti a 24 px.
- Card da 40 px (stimate circa 38–40 px).
- Dispensa, PDF delle mappe e sottotitoli rispetto al video finale: non esaminati (solo i .vtt).
- Pause della prof oltre 1,2 s accorciate a 0,6 s: viste in edl.json, non misurate sull'audio.
