# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Lavorazione»
Tag `moda-laboratori-III-IV-lez16` · docente: Prof.ssa Caputi · 23/12

## 1. Stato della consegna
- **Parte 1 CONSEGNATA** (sigla, copertina, introduzione, argomenti 1–3: allacciature, colletti, maniche e polsini).
- **Parte 2 NON consegnata.** È montata e codificata, ma due voci Kore sono sbagliate e la master le deve rifare: `A4_APPR` (la prof dice «scostamento di 2,5 cm», la voce dice solo «due centimetri»: manca «e mezzo») e `A4_INS` (la voce ripete due volte «funzionale ed estetico, l'atteggiamento funzionale ed estetico»). Richiesta già inviata con `--serve_master`. Quando arrivano sostituisco solo quelle due schede, ricodifico e consegno la Parte 2 (con compiti, glossario, verifica, mappe finali).
- Durata Parte 1: 51,6 minuti. Parte 2: circa 37,7 minuti (sotto i 50: il materiale della prof è questo, non si allunga e non si inventa).

## 2. Misure Parte 1 (video finale `Laboratori_Lez16_Parte1_1080p.mp4`)
| Controllo | Esito |
|---|---|
| `controllo_rapido.py` | **ESITO OK** (json e foglio dei fotogrammi in consegna; foglio guardato) |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz |
| Durata / peso | 3094,1 s (51:34) · 237 MB (3 pezzi da 90 MB con sha256) |
| Fotogrammi | 92819 contro 92822 attesi (durata×30): scarto di 3 fotogrammi (0,1 s su 51 minuti) |
| Volume / picco | −16,0 LUFS · picco vero −1,6 dBTP |
| Pause mute oltre 2,5 s | nessuna |
| Schermate ferme oltre 3 minuti | nessuna |
| Jingle del quiz (`controllo_jingle.py`) | Q1 +0,002 s · Q2 −0,005 s · Q3 −0,001 s: **OK** (tolleranza 0,05 s) |
| Nome del docente nel piè di pagina | nessuno (solo materia e «Pagina N»); il nome è solo nella fascia gialla |
| Controllo dell'agente separato (leggero, su foglio, json, vtt, pdf) | fatto; ha trovato 2 difetti reali (titolo della copertina coperto dall'immagine; tondo vuoto nella dispensa): **corretti**, video e dispensa rifatti. Resto OK. |
| Sottotitoli `.vtt` | 338 cue, rifatti sul video finale; i testi dei pezzi della prof vengono dalle card (termini corretti del PDF), quelli delle voci Kore dai testi approvati con i tempi della voce |

**Timbro della voce della prof.** Filtro: passa-alto 70 Hz + riduzione leggera del rumore. Rapporto energia sopra 4 kHz / sopra 100 Hz: originale −7,7 dB, pulito −8,3 dB (scarto 0,6 dB). Con l'altro metodo di misura usato all'inizio: −9,0 dB sia sull'originale sia sul pulito. **Il timbro non è cambiato, ma il valore assoluto sta al limite alto della fascia −9/−20 dB**: lo riporto perché è borderline.

**Non verificato / limiti dichiarati**
- Sincronismo labbra-voce: per costruzione (audio e video presi dagli stessi istanti del file originale, estremi sul reticolo a 1/30 s). Non l'ho misurato con uno strumento separato.
- Il controllo dei difetti «fermo immagine del docente» fatto da `controllo_finale.py` segnala come fermi i pezzi della prof perché la slide è fissa e si muove solo il tondo: non è un difetto, ma il controllo di quello strumento non è «OK» su quel punto.
- Controllo al millesimo degli schemi in vettoriale (§8): nel materiale ci sono solo le **tavole del libro della prof, mostrate come immagini** (con ingrandimento guidato), non ridisegnate. Le tre mappe sono ridisegnate in vettoriale; **non c'è stato un controllo separato a 4× delle mappe**.
- Tempi delle card rispetto alla voce: allineamento automatico sulla trascrizione (99 card su 163 agganciate alla trascrizione, 8 ancore manuali, le altre interpolate sui caratteri). Controllo a campione su 97 card agganciate: in 82 il prof dice parole della card entro 8 s dall'accensione; in 15 il controllo automatico non basta (card accese pochi secondi prima o dopo). **Non garantisco ±1 s su tutte le card**: se la master vuole la precisione, si può sistemare card per card.
- Un pezzo della prof dura 11 minuti senza inserti animati (`A2b`, colletti): ci sono figure con ingrandimento guidato ogni 17 s circa, ma non una animazione Kore; il taglio deve cadere a fine frase e lì non ne ho trovati altri. Se Sara vuole un inserto in più, lo propongo dopo la frase finale del minuto 24:00 circa.

## 3. Tabella dei tagli del docente (Parte 1)
Le ultime parole sono quelle della trascrizione automatica (può avere errori di ascolto); la frase è intera sul testo. Tagli nelle pause, fra una frase e l'altra; pause oltre 1,2 s accorciate a 0,6 s solo tra due frasi.

| Pezzo | Parte | Fine nel video (min:s) | Ultime parole del prof (dalla trascrizione) | Frase finita |
|---|---|---|---|---|
| INTRO | 1 | 3:15.8 | «…anche una funzione specifica per il capo ultimo.» | sì (frase intera sul testo) |
| A1a | 1 | 5:55.9 | «…evitare... di prendere diciamo la composizione della fodera.» | sì (frase intera sul testo) |
| A1b | 1 | 12:49.4 | «…questo caso otterremo appunto la nostra allacciatura nascosta.» | sì (frase intera sul testo) |
| A2a | 1 | 17:35.4 | «…con scollature profonde e infine il colletto montante.» | sì (frase intera sul testo) |
| A2b | 1 | 29:31.1 | «…fustelle. Che assicurano un taglio netto e preciso.» | sì (frase intera sul testo) |
| A2c | 1 | 34:33.3 | «…effettuare la nostra cucitura e infine la ribattitura.» | sì (frase intera sul testo) |
| A2d | 1 | 36:11.3 | «…oppure è stato realizzato in un unico pezzo.» | sì (frase intera sul testo) |
| A3a | 1 | 42:19.1 | «…sezione dedicata appunto alla nostra piegatura del braccio.» | sì (frase intera sul testo) |
| A3b | 1 | 48:13.0 | «…a perdere ovviamente qualità e quindi valore economico.» | sì (frase intera sul testo) |
| A3c | 1 | 49:53.8 | «…rivoltato dritto per concedere una parte estetica maggiore.» | sì (frase intera sul testo) |

## 4. Tagli proposti per Sara (non eseguiti)
Non ho tolto nulla oltre alle pause. Nella parlata della prof restano incespicamenti che si possono tagliare solo se Sara lo decide: «quando abbiamo a che fare con gli abiti. Scusatemi,…» (segmenti 104–105 della trascrizione), un «Um» a 119 s, «Quisto» a 2335 s (tempi dell'originale).

## 5. Anomalie nel materiale della prof (non toccate, solo riportate)
- Mappa 1: la sigla **CTM** non è spiegata né dalla prof né sulle slide. Sullo schermo resta «CTM»; la voce dice «C T M» (testo approvato). Chiesto alla master l'esteso.
- Nel parlato dice «Barbery», sulla slide c'è «Burberry» (corretto nella nostra grafica).
- Parole in PDF: «vis a vis» (nelle nostre grafiche «vis à vis»), «chimono» (forma accettata, lasciata come nel PDF), «siallato» (nelle card «sciallato»).
- Il brief della master dice «Tecnico Istituto Moda», il materiale dice «Tecnico Sistema Moda»: ho scritto come nel materiale.
- La fascia del piè di pagina dice «ESERCITAZIONI» (plurale, come nel titolo dei compiti) mentre il modello Gonna scrive «ESERCITAZIONE».
- Misure e numeri riportati come li dice la prof, senza calcoli; sono stati ricontrollati: 3 mm, 1,5 cm e 3 cm (sormonti), 0,7–1 cm (cuciture), 2–4 mm (termoadesivo), 4 cm e 2,5 cm (spacchi), 18 e 45 cm (maniche).

## 6. Titoli delle mappe scritti dalla chat (come da regola, dichiarati)
- Mappa 1: «Che cosa si intende per standardizzazione dei processi nell'industria dell'abbigliamento?» (domanda dei compiti della prof).
- Mappa 2: «Quali sono i componenti tecnici del capo?» — scritta da me con le parole della prof.
- Mappa 3: «Come si confeziona un capo?» — scritta da me con le parole della prof.
Mappe: stesse strutture e parole della prof, ridisegnate in vettoriale, colori BES con legenda, costruite ramo per ramo con la voce, ferme 4 s alla fine. Argomenti 2 e 3 chiudono con la pillola (la prof non ha mappe per loro).

## 7. Voci e immagini
- 27 voci Kore + 8 acquerelli arrivati dalla master. Ogni voce trascritta e confrontata parola per parola con il testo approvato: tutte corrispondono salvo `A4_APPR` e `A4_INS` (da rifare); le altre differenze sono numeri scritti in cifre dalla trascrizione o errori di ascolto («ciceria», «zbieco»). Bordi di tutte le voci sotto 0,03.
- Quiz e domande di verifica (12 dal test Excel della prof): i quiz da 5 domande sono scritti da me, da approvare.
- Immagini: acquerelli della master (1376×768); tavole della prof dal suo PDF alla massima risoluzione disponibile (rese dalla pagina del PDF). Nessuna immagine da archivi esterni.

## 8. Dispensa e mappe
- `Dispensa_Lavorazione_Parte1.pdf`: A4 orizzontale, 69 pagine identiche al video, strato di testo invisibile; copertina con solo materia e titolo.
- `Mappe_Lavorazione.pdf`: A4 orizzontale, copertina con «MAPPE», materia e titolo.
