# RAPPORTO DI REVISIONE · moda-chimica-III-IV-lez06 · «Fibre artificiali»
Chimica applicata e nobilitazione dei materiali per i prodotti della moda · Tecnico Sistema Moda III+IV · ripresa 11/12 nel modello «Gonna».

## Consegna
- Parte 1: 42,76 min, 126 MB, −16,5 LUFS, picco −2,1 dBTP. Parte 2: 32,99 min, 125 MB, −16,8 LUFS, picco −2,0 dBTP. 1920×1080, 30 fps, una sola codifica.
- `controllo_rapido.py`: **ESITO OK** su entrambe le Parti (nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, titolo in copertina 2/2 parole, nessuna schermata ferma oltre 3 min). Fogli dei fotogrammi e json accanto al video; foglio guardato a occhio.
- Scatto `quiz.wav` (controllo_jingle, atteso +0,5 s dall'inizio della scheda): Q1 +0,028 s, Q2 +0,019, Q3 +0,039, Q4 +0,036 (tutti entro la tolleranza 0,05 s dello strumento; non esattamente 0,0: ritardo del codec AAC).
- Video a pezzi da 90 MB con sha256; `.vtt`; `timeline_ParteN.json` e `scheda_pubblicazione_ParteN.json` rigenerati sul video finale; `compiti.json`; dispensa A4 (77 pagine, testo invisibile) e PDF delle mappe; test Excel originale del docente non modificato; quiz.

## Struttura
Parte 1: sigla, copertina, argomenti 1–2. Parte 2: sigla, argomenti 3–4, glossario, ripasso finale, verifica di sbarramento (test Excel, 80%), sigla finale con diritti, intro «Compiti», compiti letti con voce Kore.
Quattro argomenti = le quattro mappe del docente. Per ognuno: titolo+jingle, docente con slide sincronizzate, approfondimento animato (A1–A4) con acquerello della master, mappa ramo per ramo, schema di ripasso, quiz 5 domande (80%).
Quiz: Q1, Q3, Q4 dal quiz del 22/11; Q2 composto con 5 domande dello stesso quiz (Q2, Q3, Q4). La master li ha approvati («quiz dal materiale della prof approvati»).

## Tabella dei tagli del docente (fine e inizio di ogni pezzo)
I punti di taglio cadono in **silenzio reale misurato sull'audio** (soglia = rumore di fondo + 8 dB), non solo sulla trascrizione automatica. Fine pezzo: ≥ 0,35 s di silenzio o metà silenzio; inizio: 0,25 s prima della frase.

| Pezzo | Inizio (s sull'originale) | Fine (s) | Primi parole | Ultime parole | Frase finita |
|---|---|---|---|---|---|
| 1 | 1,04 | 182,35 | Dopo aver affrontato le fibre di origine | …fibre tessili artificiali. | sì |
| 2a | 182,61 | 1227,46 | Nel momento in cui abbiamo un focus | …lungo tutto il suo perimetro. | sì |
| 2b | 1227,82 | 2301,86 | La cellulosa della viscosa è anche una | …la massa pesata inizialmente e la massa finale. | sì |
| 3a | 2302,21 | 3070,36 | Arriviamo così quindi alle fibre alginiche | …questa proteina è di origine animale. | sì |
| 3b | 3070,68 | 3490,72 | Solitamente il Lanital e la Merinova vengono utilizzate | …infusibile e volatile solo sopra i 3000 °C. | sì |
| 4a | 3490,72 | 3535,68 | Nel momento in cui invece parliamo di | …ondulazioni della superficie. | sì |
| 4b | 3536,09 | 3855,00 | Le fibre polinosiche, invece, possiedono | …rispetto a tutte le fibre che abbiamo appena citato. | sì |

(Le parole sono dalla trascrizione automatica, che sbaglia sui termini tecnici; la frase finita è controllata sul testo del PDF.)

## Voce del docente
- Ripulita: passa-alto 70 Hz, riduzione rumore leggera, −16 LUFS. Pause oltre 1,2 s accorciate a 0,6 s solo tra due frasi (25 pezzi tenuti, 24 pause accorciate, circa 22 s in meno). **Nessun altro taglio**: le parole del docente non sono toccate.
- Timbro (acuti >4 kHz contro >100 Hz): originale −7,8 / −7,7 / −10,9 dB; ripulito −10,3 / −10,0 / −12,0 dB (campioni diversi): dentro −9…−20 dB.
- Sincronia: video della webcam ricostruito fotogramma per fotogramma (114 986 fotogrammi = 3832,867 s; audio 3832,870 s); scarto 0,003 s. Non misurato con un correlatore labbra/voce: vedi «Non verificato».
- Webcam: il suo tondo ripulito, nella colonna destra, 130 px (≈ 2,1× il tondino originale, circa 62 px), con fascia gialla nome e materia.

## Slide
Le card sono frasi intere del PDF della professoressa, allineate alla sua voce (188 frasi; 159 agganciate con sicurezza; le altre omesse). Massimo 3 card per slide, 40 px, bordo giallo all'inizio della frase (controllo a campione: 10 card, scarto entro ~1 s). Parole chiave 5. Fondo bianco, piè di pagina solo materia + «Pagina N».

## Refusi e anomalie nel materiale (corretti SOLO nelle nostre grafiche)
- «dipenilammina» → «difenilammina»; «graffitizzato/graffitizzazione» → «grafitizz…»; «un'odore» → «un odore». I file originali (PDF, xlsx, video) non sono stati toccati. Master: ricontrollare.
- Numeri e misure sono riportati come li dice/scrive la professoressa, senza calcoli.
- La trascrizione automatica storpia i termini tecnici («anital», «marinova»…): sullo schermo e nei sottotitoli sono usati i termini del PDF.

## Scelte da dichiarare (nel dubbio: la soluzione più fedele alla professoressa)
1. **Domande delle mappe scritte da me** con parole della professoressa (le mappe 2–4 non avevano la domanda come titolo): «Come vengono prodotte le fibre tessili artificiali?» (domanda del test), «Quali sono le principali fibre artificiali cellulosiche?», «Quali sono le fibre alginiche, proteiche e minerali?», «Come si riconoscono le fibre artificiali?».
2. **Nessuna mappa finale della lezione**: la professoressa ha quattro mappe, non una unica; non inventata.
3. **Nessun taglio proposto oltre le pause**: tagli oltre le pause non sono stati fatti né sono proposti.
4. **Durata**: Parte 1 = 42,8 min, Parte 2 = 33,0 min (totale ≈ 76 min); sotto i 50 min per Parte, perché la lezione è corta e una Parte non si può bilanciare senza dividere dentro un argomento. Una sola Parte da 76 min supererebbe i 65.
5. **Spiegone della Parte 2 NON presente**: le voci SP1/SP2 (spiegone della Parte 1) non erano sul ramo voci al momento della consegna. Va aggiunto dalla master (la chat lo monta appena arrivano le voci).
6. Voci riusate dal 22/11 (INTRO1, M1, GL1, RF1): INTRO1 conteneva il nome della professoressa, tolto con un taglio di montaggio (INTRO1c); M2N aveva «per studenti BES e DSA» in testa, tagliato. La master dovrebbe riascoltarle. Il glossario GL1 ha 9 termini, alcuni non sono nelle mappe di questa lezione.
7. Le trascrizioni automatiche delle voci Kore (es. «sorbente») hanno qualche errore: sono errori della trascrizione, non della voce; da riascoltare.
8. Il fondo blu «animato» è un gradiente lento (senza lampi). Tra due card che si susseguono con la prof che continua a parlare, la slide cambia con un taglio sulla stessa scena (stessa colonna e stesso tondo), senza dissolvenza.
9. Numeri di pagina continui tra le due Parti (1–77).
10. Sottotitoli `.vtt`: le righe della professoressa sono dalla trascrizione automatica con correzione dai termini del PDF; le voci Kore dal testo esatto. Controllati a campione; da un controllo separato sono risultate storpiature della trascrizione automatica: corrette 17 formule (es. «cupro», «alginato», «cellofan», «esterificazione»), ma le righe della professoressa restano da rileggere per intero: **la master le riveda prima di pubblicare i sottotitoli**.

## Ritmo
Dopo le parti tecniche entrano approfondimenti animati con voce Kore (A1–A4) e il ritorno «ora torniamo dalla professoressa». Nessuna schermata uguale oltre 3 min (controllo OK). Le slide con una sola card in video durano meno di 60 s ciascuna (controllo rapido OK).

## Controllo separato
Un agente separato ha controllato fogli, json, compiti, scheda, timeline e .vtt. Difetti: manca lo spiegone della Parte 2 (voci SP1/SP2 non arrivate); sottotitoli con storpiature (corretti in parte, vedi sopra); scatto jingle 0,02–0,04 s; sincronia non misurata. Timbro: stesso valore sull'audio unico ripulito di entrambe le Parti (−10,0…−12,0 dB).

## Non verificato
- Sincronia labbra/voce misurata con un correlatore: no (ricostruzione fotogramma per fotogramma, nessun deragliamento).
- Voci Kore: ascolto della pronuncia dei nomi stranieri e latini non fatto da me (spetta alla master); bordi delle voci (<0,03 negli ultimi 50 ms) non misurati da me su tutte le voci (dissolvenza di 20–40 ms applicata nel montaggio).
- Immagini: solo i 4 acquerelli della master (1376×768) e le mappe/schemi in vettoriale; nessuna immagine presa dal web; nessun ritratto.
- Allineamento delle card: 10 punti controllati, non tutti.
- Immagini della professoressa non usate: le sue slide sono il PDF di testo.
