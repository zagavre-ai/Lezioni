# RAPPORTO DI REVISIONE · Psicologia · «Le teorie sull'apprendimento» · Parte 1 (psicologia-I-II-lez06)

Chat di produzione, 19/12. Una sola Parte, 48,4 minuti (lezione breve: va bene, non allungata).

## Esito del controllo rapido (kit/tools/controllo_rapido.py): **ESITO OK**
Video `Psicologia_Lez6_Parte1_1080p.mp4`: 1920×1080, 30 fps, 87.135 fotogrammi (2904,5 s × 30), 342 MB (358 MiB sul disco: 342 MB decimali), −16,5 LUFS, picco −1,3 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 3/3 parole. Foglio fotogrammi e json accanto al video.
Scatto dei quiz (`controllo_jingle`): 6 schede su 6, scarto −0,010 s (sotto il passo di misura; il jingle parte a +0,5 s dall'inizio della scheda).
Timbro del docente (acuti >4 kHz rispetto a >100 Hz): originale −16,7 dB, finale −17,0/−18,3 dB (limite −9…−20: OK).

## Struttura (tempi nel video)
Sigla Psicologia (0:00) → copertina con benvenuto (voce Kore, senza riquadro) → intro del docente 1:19 (copertina con argomenti) → slide degli argomenti → 6 argomenti, ciascuno: titolo + jingle, docente con slide, approfondimento animato (38–50 s), [mappa], pillola con jingle, quiz da 5 domande → glossario (13 termini) → ripasso finale → mappa finale → verifica di sbarramento (10 domande, soglia 80%) → sigla finale con diritti → intro «Compiti» → compiti del docente (voce Kore) con riga finale. Transizione `trans.wav` più dissolvenza a ogni cambio di pezzo.
Ripasso: le righe che continuavano la precedente sono state unite in una riga intera.
Tempi nella `timeline_Parte1.json` e `scheda_pubblicazione_Parte1.json` (rifatte sul video finale).

## Tagli del docente (parole mai toccate, tagli solo nelle pause)
| Pezzo | Minuto nel video | Prime parole | Ultime parole | Frase finita |
|---|---|---|---|---|
| Introduzione | 0:29–1:48 | «Buongiorno e benvenuti alla lezione Le teorie» | «Addentriamoci quindi.» | sì |
| Argomento 1 | 2:30–5:47 | «Impariamo prima di tutto che cosa si» | «nasce sempre da una sollecitazione o stimolo esterno.» | sì |
| Argomento 2 | 7:32–16:57 | «Addentriamoci ancora di più nella storia della» | «modo operante, in modo in modo attivo, d'accordo?» | sì |
| Argomento 3 | 19:07–23:41 | «Arriviamo al cognitivismo, eravamo sul comportamentismo.» | «problematica, d'accordo? Molto interessante l'esperimento di Kohler.» | sì |
| Argomento 4 | 25:12–28:25 | «Altra scuola per così dire psicologica, certo,» | «e cercare di associare alle sue conoscenze.» | sì |
| Argomento 5 | 29:49–33:12 | «Bene questo approccio favorisce l'adozione, sì, andiamo» | «sono piuttosto robuste da un po'. Va bene.» | sì |
| Argomento 6 | 34:30–42:14 | «Concludiamo questa lezione.» | «Dobbiamo parlare di tante cose.» | sì |
Scartati solo incespicamenti: «in questa lezione e» (frammento a vuoto, 79,4–81,4 s), «Ecco uh.» (279,8 s), «Bene.» (846,4 s). Nessun taglio dentro le frasi; nessuna pausa da accorciare (nessuna oltre 1,5 s a −40 dB). Audio del docente: passa-alto 80 Hz, riduzione leggera del rumore, −16 LUFS lineare (stesso guadagno su tutta la lezione).
Riquadro 4:3 412×309 a x=1428,y=148 con ombra grigia e fascia gialla «Giorgio Mazzotti · Prof. di Psicologia». La webcam originale è 184×138 px utili: ingrandita 2,2× con lanczos e leggera nitidezza (resta poco nitida: limite del file del docente).

## Materiale e scelte
- Slide del docente (8 pagine) rifatte come card intere (max 3 per slide, 40 px), bordo giallo all'inizio della frase (tempi presi dalla trascrizione). Tabelle: nessuna.
- Mappe: usate **solo le 3 del docente con la domanda come titolo** (pagine 6, 7, 8 del PDF MAPPE), ridisegnate in vettoriale, colori BES con legenda, ramo per ramo con la voce, riquadro acceso in giallo, mappa intera ferma 4 s. Le pagine 1–3 (mappe numerate del libro) non usate; le pagine 4–5 riguardano memoria e oblio (altra lezione). Gli argomenti 3–6 si chiudono con la pillola; la mappa finale copre latente, insight, costruzione, tradizione, imitazione. La master può chiedere di aggiungere le mappe delle pagine 1–3.
- Approfondimenti e pillole: solo dal materiale del docente (slide, trascrizione, compiti). Nessuna immagine esterna né foto di persone: grafiche vettoriali nostre. Nessuna fonte esterna da citare.
- Quiz: 30 domande scritte da noi dal materiale (approvazione delegata). Verifica: test Excel del docente (10 domande) tale e quale. Compiti: 4, parole esatte del docente, voce Kore unica `COMPITI`, `compiti.json`.
- Dispensa A4 (19 pagine, identica alle slide del video senza il riquadro, con testo invisibile) e `Mappe_Psicologia_Lez6.pdf` (copertina con «MAPPE»). Sottotitoli `.vtt` sul video finale.

## Anomalie, refusi e punti da far vedere alla master
1. **Voce `A4_APPROF`**: il wav della master leggeva anche istruzioni di stile («timbro luminoso e accogliente…») e ripeteva la prima frase (somiglianza 0,83). Ho **tagliato** quel tratto dal wav (restano solo parole del testo, trascritte e riconfrontate); la richiesta `A4_APPROF_R2` è sul ramo voci e, se arriva, basta sostituirla. Pronuncia di «Ausubel» da ascoltare (la trascrizione automatica sente «Ausbell»).
2. Excel, domanda 4: «Watson fondatore del comportamentismo nel 1913» — il 1913 non compare né nel video né nelle slide; lasciata com'è. Excel, domanda 5: «dare uno stimolo positivo»: lasciata com'è.
3. Slide e video: nessun refuso di ortografia trovato nelle slide del docente; il docente dice «Housewell»/«Lawrence» nella trascrizione automatica ma è un errore del riconoscimento: sullo schermo compaiono i nomi corretti (Ausubel, Konrad Lorenz, Bandura, Koshima, Köhler).
4. «B.F. Skinner» scritto come nelle slide e nei compiti.
5. Le slide del docente non citano date né numeri.

## Non verificato / limiti (da dire chiaro)
- **Sincronismo labbra/voce**: non misurato con strumento; audio e video escono dallo stesso pezzo con gli stessi tempi di taglio, senza alcuno spostamento.
- **Pronuncia dei nomi stranieri nelle voci Kore** (Pavlov, Köhler, Ausubel, Lorenz, Bandura, Koshima, flipped classroom): controllata solo sulla trascrizione, non ascoltata.
- **Sottotitoli del docente**: fatti con il riconoscimento base (Whisper/Parakeet) più correzioni dei nomi; contengono errori di ascolto. Servono a una rilettura; non sono una trascrizione certificata.
- **Agente separato del §11**: vedi sotto. Non ho eseguito il confronto frase per frase delle voci oltre al `controllo_voci.json` della master.
- Codifica: i pezzi intermedi sono stati scritti in x264 quasi senza perdita (CRF 12) e rigenerati una sola volta nella codifica finale (x264 veryfast **CRF 21**, perché con CRF 19 superava i 400 MB; fondo blu animato pesante). AAC 192k, 48 kHz.
- Sigla Psicologia: abbassata di 5,5 dB (picco originale +4 dBFS).
