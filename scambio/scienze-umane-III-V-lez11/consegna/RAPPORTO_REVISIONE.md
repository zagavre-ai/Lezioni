# Rapporto di revisione · Scienze umane · «Le principali sociologie del Novecento»

Una sola Parte: **55,9 minuti** (3351,87 s, 100.556 fotogrammi a 30 fps), 301 MB, 1920×1080, x264, AAC 48 kHz.
Materiale del docente: video di 38 min, slide, 4 mappe, 10 domande di verifica, 4 compiti.

## Misure (fatte e arrivate in fondo)
- `controllo_rapido.py`: **ESITO OK**. Volume −16,0 LUFS, picco −1,0 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 minuti, titolo in copertina 4/4. Foglio dei fotogrammi aperto e guardato.
- `controllo_jingle.py`: i 5 scatti di `quiz.wav` cadono a +0,5 s dall'inizio della scheda, scarto 0,000 s.
- Timbro (>4 kHz rispetto a >100 Hz) sul video finale, finestre da 2 minuti nei pezzi del docente: −16,3 / −17,3 / −16,8 dB (limite −9…−20). Sulle sorgenti: D1 −16,3→−16,5, D3 −18,6→−19,1, D5 −17,7→−18,0.
- Voci Kore: 22 voci, tutte montate, nessun segnaposto. Trascrizione e confronto fatti dalla master (`vox/controllo_voci.json`, bordi 0,0). Durate degli approfondimenti 51–73 s (due oltre 60 s: A1_APPROF 72,6 s, A2_APPROF 63,3 s).
- Tabella con fine di ogni pezzo del docente: `tabella_tagli.md`, tutte le frasi finite.
- Audio ricostruito con trans.wav alla fine delle mappe e dei compiti per evitare pause mute.

## Cosa contiene
Sigla, copertina con voce, introduzione del docente (25 s), 5 argomenti (titolo con jingle, docente con slide, 8 approfondimenti animati, mappe del docente per gli argomenti 1, 2, 3 e 5, pillola di ripasso, quiz da 5 domande), glossario (13 termini), ripasso finale, verifica di sbarramento (10 domande, 80%), sigla finale con diritti, intro «Compiti», compiti letti dalla voce COMPITI. Dispensa A4 (39–40 pagine, testo invisibile) e PDF delle mappe.

## Anomalie e dubbi (da portare al docente / alla master)
- L'argomento 4 (Scuola di Francoforte) **non ha mappa** nel materiale del docente: si chiude con la pillola, come da regola.
- Quiz (25 domande) e testi delle voci **scritti da me dal parlato del docente: attendono l'approvazione della master**.
- Tre slide non esistono nel PDF del docente e sono costruite dal suo parlato: «I ruoli sociali e le variabili strutturali», «Pierre Bourdieu: la scuola e le disuguaglianze», «Goffman e i social media».
- Trascrizione automatica incerta: «Heinrich Fromm» (nei testi uso solo «Fromm»); fine D4 «regimi totalità» (probabilmente «totalitari»); fine D1 «da person» scritto «Parsons» nella tabella; fine D5 trascrizione confusa. Nelle slide e nei sottotitoli i nomi sono corretti con un elenco di correzioni.
- Webcam: la sorgente è di soli ~246×138 px, l'ingrandimento 4:3 a 412×309 è morbido (limite del file del docente).
- Slide a pagina 27 («Le sociologie comprendenti e l'interazionismo simbolico»): le tre card arrivano vicino al piè di pagina (da guardare).

## Non verificato
- Sincronia labbra/voce: non misurata (il docente è tagliato e ricomposto con audio e video dagli stessi tempi).
- Accensione card nella fase di spiegazione: agganciata alla trascrizione in modo approssimato; precisa nei ripassi. Non ho fatto i 10 controlli puntuali.
- Controllo severo fotogramma per fotogramma: non fatto, vale il controllo rapido.
- Sottotitoli `.vtt` generati dalla trascrizione con correzioni manuali, non riletti per intero.

## Esito del controllo separato (agente leggero, solo file consegnati)
Tornano: sha256 dei pezzi, formato, fotogrammi = durata × 30, timeline contigua, VTT, compiti.json, quiz (5×5) e verifica (10, soglia 80), piè di pagina, schede blu, copertina.
Corretti dopo il controllo: «regimi totalitari» nel VTT e nella tabella; punteggiatura fine D5.
Da sapere:
- Quiz e verifica nel video sono la scheda blu da 4 s con il jingle; le domande stanno in `quiz_argomenti.json` e `verifica_finale.json` e si svolgono nella pagina della lezione (come da scheda_pubblicazione, `quiz_s`).
- **Mappa finale della lezione: non c'è.** Il docente ha fatto solo 4 mappe separate e non una mappa unica; non l'ho inventata. La master decida.
- Nome: nelle slide «Robert Lynd ed Helen Merrell» come lo dice il docente; nei suoi compiti «Robert ed Helen Lynd». Lasciati come nel suo materiale; da ricontrollare.
- Il controllo rapido conta 4/4 sul titolo perché ignora le parole brevi («Le», «del»). Il titolo in copertina è esatto.
- Fotogramma 26:46 con testo doppio: è un istante di dissolvenza tra due stati.
