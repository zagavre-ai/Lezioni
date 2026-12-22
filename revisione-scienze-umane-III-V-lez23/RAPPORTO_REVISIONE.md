# RAPPORTO · Scienze umane · «Ricerche classiche e proposte operative» · Parte 1 (unica)
Lezione nuova, montata da zero col modello approvato. Una sola Parte (30:45, meno di 65 minuti).

## 1. Misure sul file finale (misurato)
- `Scienze_umane_Lez23_Parte1_1080p.mp4`: 1920×1080, 30 fps, 55.350 fotogrammi = 1845,0 s × 30; 207 MB; x264 veryfast CRF 18–19, AAC 192k 48 kHz.
- Volume −16,9 LUFS; picco −1,5 dBTP.
- `controllo_rapido.py`: **ESITO OK**, nessun errore; pause mute oltre 2,5 s: nessuna; nessuna schermata uguale oltre 3 minuti; piè di pagina senza nome del docente.
- `controllo_jingle.py`: scatto di Q1–Q4 a 0,000 s di scarto (OK).
- Timbro della voce del prof (energia sopra 4 kHz rispetto a sopra 100 Hz): originale −17,4/−18,2 dB, finale −18,7/−19,4 dB (P0 −19,8). Dentro −9…−20 dB, ma P0 è vicino al limite. Pulizia: passa-alto 75 Hz, riduzione rumore leggera, normalizzazione.
- Bordi delle voci Kore: ampiezza negli ultimi 50 ms = 0,000 (soglia 0,03); dissolvenza 30 ms nel montaggio. Trascrizioni e confronto numeri: li ha fatti la master (`controllo_voci.json`); non li ho rifatti.
- Labbra/voce: video e audio del prof sono tagliati insieme dallo stesso originale, nessuno spostamento (scarto 0 per costruzione; non misurato con strumento). Nessun fermo immagine del prof: il riquadro è sempre il video continuo.

## 2. Struttura
Sigla (15 s, quella della master) → copertina con voce di benvenuto, senza riquadro → introduzione del prof sulla copertina (1:07) → schermata degli argomenti (voce Kore, senza riquadro) → per ognuno dei 4 argomenti: titolo con jingle, prof con slide, approfondimento animato (≈50 s, Kore), pillola di ripasso (jingle), quiz da 5 domande → glossario → ripasso finale → verifica (10 domande del prof, soglia 80%) → sigla finale con avviso diritti → intro «Compiti» → compiti del prof letti da Kore (voce unica `COMPITI`).
Argomenti: 1 Le ricerche classiche e Banfield · 2 Becker e i musicisti da ballo · 3 Rosenthal e Jacobson · 4 Interdisciplinarità e proposte di ricerca.

## 3. Tagli del prof (tabella richiesta)
Vedi `tagli_docente.md`: tutti i pezzi cominciano e finiscono su frase intera, nelle pause (inizio ≥0,15 s prima della prima parola). Una pausa di 2,6 s (≈16:44 originale 1004–1006 s) accorciata di 1,2 s. Non ho tolto nessuna parola. Ho lasciato la frase iniziale «mi sposto… così potete vedere le successive slide», anche se qui il riquadro è già a destra.

## 4. Cosa DA CONFERMARE (non bloccante)
- **Mappe:** `MAPPE LEZIONE 23.pdf` contiene mappe delle lezioni 20–22 (metodi di ricerca, antropologia, sociologia, psicologia), non di questa lezione. Per regola non le ho usate: nessuna mappa; ogni argomento chiude con la pillola. Non c'è né mappa finale né PDF mappe. La master non ha risposto: confermare.
- **Quiz per argomento (4×5)**: scritti da me dal materiale del prof (`quiz_argomenti.json`), da approvare.
- **Refusi del materiale corretti nelle slide:** «pilotta» → «pilota». Date/numeri riportati come nel PDF: la slide dice 1954–1955, il prof a voce dice «tra il 1954 e il 57/45» (trascrizione incerta) e il titolo della slide ha 1958 (anno del saggio): lasciato come nel PDF. Nome «Lenore Jacobson»: il prof dice Leonor/Lenore; la slide solo «Jacobson».
- Nella slide «genere» la card «Connessione esterna» (diritto, mass media, arti) non è nel video: il prof non la dice. La scheda con le 5 discipline è divisa in 5 card.
- Compito 4 contiene più domande; letto per intero come scritto dal prof.
- Il suono di passaggio è sul cambio di ogni pezzo; davanti ai pezzi del prof è sotto i 0,9 s di silenzio iniziale.
- L'avviso diritti della sigla finale del kit è in basso a sinistra, non al centro (file del kit, non modificato).
- La scheda quiz del kit dice «premi Check» (testo del modello approvato, non toccato).

## 5. Anomalie del materiale del prof
- Trascrizione automatica della voce del prof con molti errori nei nomi (Benfield/Baker/Rosendahl/Oxcool…): le slide usano i nomi del PDF.
- 1 card sola evidenziata per circa 72 s (Opzione 3, 18:… del video, ≈25:13–26:15): difetto non bloccante.

## 6. Cosa NON ho verificato
- Sottotitoli `.vtt`: parte del prof da trascrizione automatica con correzione di una lista di nomi, **non riletti per intero**; parte Kore dal testo esatto. Attivabili, spenti all'avvio.
- Il controllo separato (agente) è stato fatto sul foglio, sul json e sulla tabella dei tagli, non sul video: ha segnalato timeline senza sigla finale/approfondimenti (corretto: ora ci sono), «Check» e le virgolette dei compiti (corrette).
- Nessuna misura di sincronia labbra con strumento; nessun ascolto umano delle voci.
- Immagini: nessuna immagine aggiunta (nessun archivio esterno usato).
- Dispensa: `Scienze_umane_Lez23_slide.pdf` (30 pagine A4 orizzontale, testo invisibile selezionabile, copertina con solo materia e titolo); PDF mappe: assente (vedi punto 4).
