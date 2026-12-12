# Rapporto di revisione · Chimica applicata e nobilitazione dei materiali per i prodotti della moda · «Lavorazione»

Lezione `moda-chimica-III-IV-lez09` · Tecnico Sistema Moda III e IV anno · due Parti.

## Consegna
| File | Durata | Peso |
|---|---|---|
| `Chimica_Lez9_Parte1_1080p.mp4` | 54 min 13 s | 277 MB |
| `Chimica_Lez9_Parte2_1080p.mp4` | 22 min 42 s | 122 MB |

Parte 1: sigla, copertina, introduzione della prof, argomenti 1–4 (Filatura, Tessitura, Finissaggio: trattamenti ad umido, Trattamenti meccanici).
Parte 2: sigla, spiegone della Parte 1, argomento 5 (Fissazione e trattamenti speciali), glossario, ripasso finale, verifica di sbarramento, sigla finale con avviso dei diritti, intro «Compiti», compiti letti da Kore.
La lezione dura circa 77 minuti: divisa alla fine dell'argomento 4 (regola oltre 65 minuti). La Parte 2 è sotto i 50 minuti per scelta: è la parte finale della lezione e non si allunga con materiale inventato.
Video a pezzi da 90 MB con sha256 in `video/`; per rimetterli insieme: `cat Chimica_Lez9_Parte1_1080p.mp4.parte_* > Chimica_Lez9_Parte1_1080p.mp4`.

## Verificato (arrivato in fondo)
- `controllo_rapido.py` su entrambe le Parti: **ESITO OK** (json e foglio dei fotogrammi in consegna). Il foglio è stato guardato: fondo bianco, prof nel tondo con la fascia gialla, schede in blu scuro a tutto schermo, nessuna fascia, mappe con legenda, nessun nome nel piè di pagina.
- Formato 1920×1080, 30 fps, x264 CRF 19, AAC 192k 48 kHz, una sola codifica video. Pesi sotto i 400 MB.
- Volume −16 LUFS (±0,1), picco vero ≤ −1,5 dBTP (limitatore leggero sull'audio dopo la normalizzazione; il video non è ricodificato in questo passaggio).
- Lunghezza video = lunghezza audio per ogni pezzo (controllo `vfy` su tutti i pezzi, 0 differenze).
- Nessuna pausa muta oltre 2,5 s, comprese mappe, quiz e schede. Nessuna schermata ferma oltre 90 s (il massimo è la chiusura A5c, circa 83 s, con l'ultima slide).
- Timbro della voce (acuti sopra 4 kHz meno volume sopra 100 Hz) sul file finale: Parte 1 −10,1 dB e Parte 2 −11,0 dB (originale −7,8 e −8,9): dentro −9/−20.
- Tabella inizio e fine di ogni pezzo della prof: `tabella_tagli.md`. Tutti i pezzi cominciano e finiscono su frase intera (controllato sulla trascrizione). Durante il lavoro un taglio tra argomento 3 e 4 cadeva a metà frase («…un trattamento sempre meccanico | che viene effettuato…»): corretto spostando l'inizio dell'argomento 4 a «Arriviamo così alla garzatura.».
- Pause della prof oltre 1,2 s accorciate a 0,6 s solo tra due frasi intere. Nessun altro taglio.
- Sottotitoli `.vtt`: parole della prof dalla trascrizione automatica con correzione dei termini tecnici (decatizzo, crabbing, follatura, marezzatura, purgo-fola, torsione, subbio, a fusi, cellulosiche, garzi, garzatura, liccio). Voci Kore dal testo approvato.
- Dispensa A4 orizzontale (`Dispensa_Chimica_Lez9.pdf`): copertina con materia e titolo, pagine identiche alle slide del video, testo invisibile selezionabile, piè di pagina solo materia e numero di pagina. `Mappe_Chimica_Lez9.pdf`: copertina con «MAPPE» e le cinque mappe.
- `quiz_argomenti.json` (5 quiz da 5 domande, quelli approvati dalla master), `verifica_finale.json` (13 domande del test Excel, soglia 80%), `compiti.json`, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json` misurati sul video finale.

## NON verificato
- Sincronia labbra-voce misurata: non fatta con una misura; il parlato e il tondo vengono dallo stesso file originale tagliato insieme (stesso intervallo per audio e video).
- Ascolto di ogni voce Kore con nome straniero: non fatto da me. I testi sono confrontati con la trascrizione di ogni voce.
- Il controllo del punto «10 card con la trascrizione»: fatto sulle frasi allineate in automatico (146 su 166 frasi allineate, 20 con tempo interpolato): la master controlli a campione.
- Sottotitoli della prof: possibili errori residui della trascrizione automatica su parole comuni; non riletti interamente.
- Jingle quiz a 0,0 s: il jingle è messo a +0,5 s dall'inizio della scheda per costruzione; non rimisurato con `controllo_jingle.py` (richiede un percorso della macchina della master).
- Sincronia delle labbra e jingle non misurati (vedi sopra).

## Note sui tagli
- Nella tabella `tabella_tagli.md` la riga D5a/D5b (Parte 2, 9:19,9) è un confine tra due pezzi **contigui**: non c'è nessun taglio né nessun inserto, l'audio e il video proseguono senza interruzione. La trascrizione automatica ha messo un punto dentro la frase («…in modo molto lento. fino appunto a temperatura ambiente.»); il confine serve solo a cambiare slide.
- Riga D0: «Doper visto» è un errore della trascrizione automatica per «Dopo aver visto»; l'inizio è su una frase intera. Nei sottotitoli è corretto.
- D4a termina con «Arriviamo quindi alla sudatura» (la trascrizione automatica ha scritto male la parola; la prof dice «asciugatura»): frase finita.
- Nella Parte 2 il pezzo D5c (circa 83 s) ha una sola card con la stessa slide mentre la prof fa il riepilogo: è sotto i 90 s di Caputi ma oltre i 60 s di una card sola (difetto non bloccante noto).

## Scelte per la fedeltà alla prof (nel dubbio)
- Le immagini sono gli acquerelli della master; `IMG_A4_calandra`, `IMG_A4_ramosa`, `IMG_A5_mercerizzazione`, `IMG_A5_seta` non sono usate (la mercerizzazione contiene la parola «ALCALINO» dentro l'immagine). Nello spiegone la calandra non compare.
- Nessuna mappa finale unica: la prof non l'ha fatta, quindi non l'ho inventata. Ripasso finale argomento per argomento al suo posto.
- Mappe: nessuna aveva la domanda come titolo. Ho scritto la domanda con le parole della prof: «Che cos'è la filatura?», «Che cos'è la tessitura?», «Come si fa il finissaggio con i trattamenti ad umido?», «Quali sono i trattamenti meccanici del tessuto?», «Che cos'è la fissazione e quali sono i trattamenti speciali?» (la master li ricontrolli).
- Voci: l'introduzione A1_INTRO diceva il nome della prof (difetto bloccante): ho tolto l'ultima frase (`A1_INTRO_T`). F2_SBARRAMENTO diceva «dieci domande» mentre il test ne ha 13: ho tolto la prima frase (`F2_T`). Glossario: voce GL1 del 15/11 tagliata. Spiegone: costruito con le voci RIP1–RIP4 perché le voci `_R2` non erano ancora arrivate. Se arrivano, si può sostituire.
- Il glossario ha 9 termini (filatura, titolo, ordito e trama, finissaggio, follatura, garzatura, calandratura, decatizzo, mercerizzazione), tutti dalle sue slide.

## Anomalie nel materiale della prof (riportate come le dice lei, non cambiate)
- «sgramatura meccanica» per il carbonizzo degli stracci (forse «sgranatura»).
- «decatissaggio» in una parte del PDF contro «decatizzo» nel resto.
- Subbio dell'ordito «anteriormente» e avvolgipezza «posteriore»: da verificare.
- Nelle mappe e nel testo: abbreviazione «Den» e «Td» per il titolo in denari.
- La prof dice «burgofola»: nelle nostre grafiche è «Purgo-fola» come nel suo PDF.

## Refusi corretti nelle nostre grafiche e nei sottotitoli
decatizzo (decatizio), crabbing (crebbing), follatura (affollatura), marezzatura (amarezzatura), purgo-fola, torsione, subbio, «a fusi», cellulosiche, garzi, garzatura, liccio.

## Tagli oltre le pause (solo proposti, decide Sara)
- Introduzione D0: 1 min 50 s, resta sotto i 3 minuti.
- Nessun altro taglio proposto: la prof parla in modo continuo e le sue frasi sono utili. Le pause lunghe sono già accorciate.

## Immagini e fonti
Solo acquerelli generati dalla master (`img/`), ad alta risoluzione, ritagliati al contenuto con margine. Nessuna foto di persone e nessuna immagine dal web.

## Controllo del §11 con un agente separato
Fatto da un agente che non ha montato la lezione, solo su foglio dei fotogrammi, json del controllo rapido e file di consegna. Ha trovato: segnaposto non compilati nel rapporto, assenza di questa sezione, e due righe della tabella dei tagli da spiegare (D5a/D5b, D0). Tutto corretto sopra: nessun difetto sui video. Non verificabile da quei file: quiz e titoli di argomento della Parte 1 non campionati dal foglio, dimensione scritte delle mappe (le scritte sono 34 px+ per costruzione), jingle e sincronia labbra.
