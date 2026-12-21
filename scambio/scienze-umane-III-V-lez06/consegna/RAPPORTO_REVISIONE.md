# Rapporto di revisione · Scienze umane · «Lo sguardo antropologico sul sacro» · Parte 1 (unica)
Tag `scienze-umane-III-V-lez06` · prof. Mazzotti · 21/12

## Misure sul video finale (`Scienze_umane_Lez6_Parte1_1080p.mp4`)
- 1920×1080, 30 fps, x264 veryfast (CRF 20 schede, 22 pezzi del prof), AAC 192k 48 kHz, una sola codifica finale. Peso **323 MB**. Durata **47,9 min** (2874 s; 86218 fotogrammi, 2 in meno di durata×30 per l'arrotondamento del contenitore). Una sola Parte: sotto i 65 min.
- `controllo_rapido.py`: **ESITO OK** (volume −16,3 LUFS, picco −1,7 dBTP, nessuna pausa muta oltre 2,5 s, nessuna schermata uguale oltre 3 min, nessuna fascia, nessun nome nel piè di pagina, titolo in copertina 4/4). Foglio fotogrammi e json allegati: guardato.
- `controllo_jingle.py`: scatto del jingle quiz a +0,000 / +0,001 s in tutte e 4 le schede Quiz.
- Timbro (acuti sopra 4 kHz rispetto a >100 Hz): originale −17,2 dB, finale −18,1 dB (limite −9…−20). Filtro dei bassi 80 Hz e riduzione leggera del rumore (afftdn).
- Voci Kore: controllate dalla master (trascrizione, bordi finali 0,0). Ogni voce con dissolvenza 30–40 ms.

## Tagli del prof (inizio/fine di ogni pezzo)
| Pezzo | Sorgente (s) | Ultime parole | Frase finita |
|---|---|---|---|
| Introduzione (sopra la copertina, 2 min) | 0,45–128,4 | «…la sociologia e l'antropologia della religione.» | sì |
| Argomento 1 | 129,75–458,9 | «…sulla dimensione rituale e simbolica.» | sì |
| Argomento 2 | 460,85–1260,3 | «…considera le altre divinità come manifestazioni dell'unico Dio.» | sì |
| Argomento 3 | 1260,95–1685,0 | «…Socializzare la perdita.» (la trascrizione automatica scrive «perna») | sì (da riascoltare) |
| Argomento 4 | 1687,15–2034,3 | «…Urtano l'uno con l'altro e vanno in contraddizione.» | sì |
Tagli interni: solo pause oltre 2,5 s accorciate a 1 s (arg. 2: a 620 s e 778 s; arg. 4: a 1690, 1750 e 1826 s). Audio e webcam tagliati insieme: sincronia delle labbra invariata (stessa sorgente, nessuno spostamento). Mai fermo immagine del prof; il riquadro compare solo quando parla (0,9 s di slide senza riquadro con la transizione).

## Struttura
Sigla (15 s, quella della master) · copertina con benvenuto Kore e 4 argomenti · introduzione del prof · per ogni argomento: titolo con jingle, prof con slide e card a bordo giallo, approfondimento animato (47–58 s), mappa del prof costruita ramo per ramo con la voce (resta ferma 4 s), pillola di ripasso (6 righe), quiz da 5 domande · glossario · ripasso finale · mappa finale · verifica di sbarramento (10 domande dell'Excel, soglia 80%) · sigla finale con avviso diritti · intro Compiti · compiti letti da Kore.
Timeline in `timeline_Parte1.json` (T=titolo, L=prof, A=approfondimento, M=mappa, P=pillola, Q=quiz, G=glossario, R=ripasso, MF=mappa finale, V=verifica, SF=sigla finale, K=intro compiti, KC=compiti).

## Da far guardare alla master (decisioni mie, dichiarate)
1. **Titoli delle mappe**: le mappe del prof hanno titoli non in forma di domanda («Le scienze umane di fronte alla religione», «Origini e forme delle religioni», «I riti», «Gli elementi della pratica religiosa»). Ho scritto la domanda con le parole del prof: «Come le scienze umane studiano la religione?», «Quali sono le origini e le forme delle religioni?», «Che cosa sono i riti, e come si distinguono?», «Quali elementi comporta la pratica religiosa?».
2. **Mappa finale**: il prof non ha una mappa unica; ho mostrato di seguito le sue quattro mappe (4 s ciascuna).
3. **PDF mappe del prof**: la prima pagina è «Che cos'è la magia?» (altra lezione): non usata. Nelle mappe 3 e 4 le caselle sono semplici; i colori BES sono assegnati da me (parole chiave, esempi, concetto centrale).
4. **Quiz**: le 20 domande dei quiz di argomento le ho scritte io dal materiale (`quiz_argomenti.json`): da approvare. La verifica è l'Excel del prof, intera.
5. **Refusi corretti nelle nostre slide**: «dualismo (lotta tra principio del bene e del bene/male)» → «lotta tra il principio del bene e quello del male»; «Menir, Dolmen, Cromlek» (voce del prof) → «menhir, dolmen, cromlech»; nomi: Tylor (non Taylor), Durkheim, Émile, Codrington, Frazer, Dumézil nei sottotitoli.
6. **Anomalie nel materiale del prof**: nel test Excel la domanda sulla triade di Dumézil riguarda un argomento detto solo a voce, non presente nelle slide; nella slide «L'origine del male…» la parentesi del dualismo era sbagliata (vedi sopra). Il prof cita «400 milioni» di credenti in religioni tradizionali: riportato come lo dice lui.
7. **Sottotitoli** `.vtt`: fatti sul video finale, ma il testo del prof viene da trascrizione automatica con correzione dei nomi; ci sono ancora errori di ascolto e frammenti: da ricontrollare. Due punti con caratteri non italiani sono stati tolti.
8. **Immagini**: nessuna foto di persone reali, nessuna immagine da archivi: gli approfondimenti usano solo grafiche con le parole del materiale.

## NON verificato / limiti
- Il controllo dell'agente separato (§11) **non è stato fatto**: ho controllato io stesso con lo strumento e il foglio. Serve un secondo controllo.
- Non ho ascoltato le voci né il parlato del prof: ho usato le misure e la trascrizione.
- Sincronia labbra misurata solo per costruzione (stessi tagli audio/video), non con `verifica_sync`.
- Le animazioni degli approfondimenti sono semplici comparse dei riquadri; sono più povere di quelle del modello.
- Alcune schermate hanno una card sola per più di 60 s (es. Otto, monumenti megalitici, monoteismo, ~90 s): difetto non bloccante.
- Pause del prof e nome del docente: solo nella fascia gialla.
- Dispensa A4 (34 pagine) e PDF delle mappe: coperture e piè di pagina senza nome del docente; lo strato di testo invisibile è presente, ma non è stato provato con una sintesi vocale. Le pillole e i quiz non sono in dispensa.
- `controllo_finale.py` non lanciato (servono timeline/vtt in un formato diverso dal nostro): vale il controllo rapido.
