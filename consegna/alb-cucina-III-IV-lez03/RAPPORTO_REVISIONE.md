# RAPPORTO DI REVISIONE · alb-cucina-III-IV-lez03 · «Pasticceria»
Laboratori dei servizi enogastronomici · settore cucina. Due Parti: Parte 1 (argomenti 1–5), Parte 2 (argomenti 6–10, aperta dallo spiegone).

## Misure
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 51 min 25 s | 42 min 30 s |
| Peso | 153 MB | 121 MB |
| LUFS | −16,2 | −16,6 |
| Picco | −1,0 dBTP | −1,3 dBTP |
| Pause mute > 2,5 s | nessuna | nessuna |
| controllo_rapido.py | ESITO OK | ESITO OK |
| Scatto jingle quiz (controllo_jingle.py) | 5/5, scarto ≤ 0,002 s | 5/5, scarto ≤ 0,002 s |

Video 1920×1080, 30 fps, x264, AAC 192k 48 kHz. Dispensa: A4 orizzontale, 145 pagine, testo invisibile, copertina solo materia e titolo, piè di pagina «materia · Pagina N».
Timbro (acuti > 4 kHz meno voce > 100 Hz) confrontato con l'originale su 4 passaggi: differenza da −0,5 a −1,0 dB (limite −9/−20 dB: la voce non è alterata).

## Cosa è stato fatto
Sigla, copertina con voce di benvenuto (intro della prof ≤ 3 min), per ogni argomento: titolo, prof nel tondo ripulito con fascia gialla, card intere (max 3) che si accendono alla frase, approfondimento animato Kore con acquerello, «ora torniamo dalla professoressa», pillola di ripasso, quiz da 5 domande (nei json della piattaforma). Fine: glossario, ripasso finale, verifica di sbarramento (12 domande, soglia 80% = 10), sigla finale con diritti. Tagli: pause della prof > 1,2 s portate a 0,6 s solo tra due frasi. Tabella con la fine di ogni pezzo: `tabella_tagli.md` (tutti «frase finita: sì»). Sottotitoli `.vtt` fatti sul video finale, con i termini corretti dal materiale (brisée, entremets, mousseline, Theobroma, ganache…).

## Anomalie nel materiale della prof (non corretti, come li dice lei)
- Il PDF dice «Laboratorio… Settore Cucina» (singolare); la materia è usata come da avvio: «Laboratori dei servizi enogastronomici · settore cucina».
- Azoto liquido: nel PDF −195,82 °C, sullo schermo −195,82; la voce RIP8 dice «meno centonovantacinque». Da ricontrollare (si può rigenerare la voce).
- Due righe «40 °Bé» (piccola bolla / grande bolla) nel PDF.
- Gianduia: nocciole 20–40 g; «W <130-170» scritto in modo strano.
- Refusi della trascrizione automatica corretti solo nei sottotitoli (es. «Mad Lane» → madeleine).

## Controllo separato (agente diverso da chi ha montato)
Trovati e corretti: (1) negli approfondimenti, spiegone e ripasso finale l'immagine copriva il testo a destra: ora immagine a sinistra e testo a destra, riverificato su fotogramma; (2) taglio dell'argomento 5 a metà frase («Lo zucchero viene…») e dell'argomento 8 (finiva con «è, diciamo» e iniziava con «Um»): spostati su fine frase; (3) la tabella dei tagli era calcolata male: rifatta dalla trascrizione del video finale (21 pezzi, tutte «frase finita: sì»). Residuo: il piè di pagina dice «Laboratori dei servizi enogastronomici · settore cucina · Pagina N» (materia come da avvio): la master confermi.

## Cosa NON è stato verificato / limiti
- Verifica di sbarramento: la voce `L3_VERIFICA` della master dice «quindici domande», ma il test ne ha **12**. Nel video la scheda dice «12 domande» sullo schermo; è stata usata la scheda senza la voce errata. **Serve `L3_VERIFICA_R2`** («dodici domande»): ho già scritto alla master. Appena arriva rifaccio solo il pezzo.
- Sorgente a 480p e tondo di circa 64 px: il tondo è ingrandito 2× e resta morbido. Non migliorabile.
- Il PDF non contiene mappe: nessuna mappa, ogni argomento si chiude con la pillola; nessun PDF MAPPE. Nessun compito assegnato dalla prof: nessun intro «Compiti», nessun compiti.json.
- Immagini del PDF troppo piccole: non usate. Nessuna immagine presa dal web: solo i 12 acquerelli della master.
- Labbra/voce (≤ 0,04 s): i pezzi sono tagliati dall'originale in sincrono sullo stesso flusso; non ho misurato di nuovo a parte.
- Controllo dei 10 punti card/voce e trascrizione delle voci Kore: confronto fatto dalla master (r ≥ 0,99); non ripetuto da me.
- Controllo separato: foglio fotogrammi, json e tabella controllati da un agente a parte (esito nel messaggio alla master).

## Proposte di taglio (decide Sara)
Elenco di 84 pause > 1,2 s e tempi degli argomenti in `piano_tagli_proposta.json` (ramo voci). Nessun taglio di intere parti della prof è stato fatto.

## Fonti
Nessuna immagine esterna. Illustrazioni: acquerelli generati dalla master (`immagini.json`). Testi: solo PDF e lezione della prof.
