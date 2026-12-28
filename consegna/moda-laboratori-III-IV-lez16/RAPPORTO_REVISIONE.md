# RAPPORTO DI REVISIONE · Laboratori tecnologici ed esercitazioni · «Lavorazione»

## Correzioni 28/12 (consegna `_v2`)
Controllo finale del 28/12: 3 difetti BLOCCANTI (più «stesso schema probabile» sulle altre schede). Corretti solo quelli; montaggio, parole del docente, voci e audio non toccati.

**Causa.** Nelle schede quiz e verifica la risposta giusta veniva evidenziata in verde (e le altre attenuate) negli ultimi 3,2 s di ogni domanda. Controllo fatto su **tutte** le schede, non solo sulle tre segnalate: l'errore c'era in **tutte** le 5 domande di Q1, Q2, Q3, Q4, Q5 (25 domande) e in **tutte** le 12 della verifica (VF). Prima della correzione: 30 fotogrammi a 2 fps con verde in ogni quiz (3 s × 5 domande) e 72 nella verifica (3 s × 12).

| Difetto | Dove (video `_v1`) | Fatto | Verificato |
|---|---|---|---|
| Parte 1, 15:00 – quiz Q1, domanda 2 (B «Circa 3 mm» in verde, altre attenuate) | Q1 inizia a 14:33,5 | **Corretto**: nessuna opzione evidenziata né attenuata; la scheda resta neutra fino alla fine della domanda | sì: foglio con un fotogramma per ognuna delle 15 domande della Parte 1 (tutti neutri); scansione del verde a 2 fps su Q1–Q3: 0 pixel verdi |
| Parte 2, 34:28 – verifica, domanda 3 («1,5 cm» in verde) | VF inizia a 33:48,9 | **Corretto** (come sopra) | sì: fotogramma neutro; scansione a 2 fps su tutta la verifica: 0 pixel verdi |
| Parte 2, 35:28 – verifica, domanda 8 (A in verde) | idem | **Corretto** (come sopra) | sì: idem |
| Stesso schema su Q1–Q5 e VF | P1: Q1, Q2, Q3; P2: Q4, Q5, VF | **Corretto ovunque** (37 domande: 15 in Parte 1, 22 in Parte 2) | sì: foglio dei 15 + 22 fotogrammi, tutti neutri; scansione del verde: 0 su tutte le 6 schede; prova di controllo dello stesso scanner sul `_v1`: 30/30/30/30/30/72 fotogrammi con verde |

**Come.** Le schede sono state ri-renderizzate con la scena `dark.html` del montaggio (stessi dati, stesso ordine delle opzioni, stessa pagina, ma senza rivelazione: `t_rev` = infinito) e sovrapposte al video `_v1` solo negli intervalli delle domande (da 3,2 s prima della fine di ogni domanda fino alla sua fine). Il resto del video è quello del `_v1`; poi ricodifica unica x264 veryfast CRF 19, AAC **copiata senza ricodificare**. Allineamento dei fotogrammi sul video misurato per ogni scheda (scarto ±1 fotogramma).
- L'ordine delle 6 opzioni della verifica (mescolate nel montaggio con un generatore casuale) è stato ricostruito leggendo il video `_v1` per tutte le 12 domande e controllato: l'indice della risposta giusta coincide in tutte le 12 con quello del generatore.
- Fuori dagli intervalli corretti i fotogrammi nuovi e vecchi sono uguali (scarto medio di grigio ≈ 0,1 su 255, rumore di ricodifica); dentro, cambia solo l'area delle opzioni.
- **Audio identico bit per bit** al `_v1` (md5 del flusso AAC uguale in entrambe le Parti): jingle `quiz.wav` a +0,5 s e tutte le voci invariati, quindi scarto come prima. Durata invariata: Parte 1 3094,06 s, 92819 fotogrammi; Parte 2 2258,93 s, 67768 fotogrammi. `timeline_*_v2.json`, `scheda_pubblicazione_*_v2.json`, `.vtt` e `compiti.json` non cambiano nei tempi (durata uguale al nuovo video).
- Non è stato usato il ripiego del fotogramma precedente: le schede sono state ri-renderizzate davvero.

**Misure dei video `_v2`.** `controllo_rapido.py`: **ESITO OK** in entrambe le Parti (json e fogli in consegna, fogli guardati). Parte 1: 232 MB, −16,0 LUFS, picco −1,6 dBTP; Parte 2: 219 MB, −16,1 LUFS, picco −1,8 dBTP; 1920×1080, 30 fps; nessuna pausa muta; nessuna schermata ferma oltre 3 minuti. Pezzi da 90 MB con sha256 (primo rigo: il video intero).
- Controllo leggero separato (script indipendente dal montaggio: scansione dei pixel verdi a 2 fps nelle 6 schede, foglio di tutte le 37 domande, confronto con il `_v1`): nessun difetto residuo sul punto corretto.

**Non verificato / limiti.**
- Il resto del rapporto (sezioni sotto) è quello del 27/12 e non è stato rifatto: tagli del docente, voci, tempi delle card, sincronismo non sono stati rimisurati (non toccati; audio identico).
- Scansione del verde fatta solo sulle 6 schede quiz/verifica (le uniche scene con la rivelazione nel montaggio), non su tutto il video.
- Le Migliorie del controllo (tavole tagliate, mappe con scritte piccole, scheda «Compiti» scura, ecc.) **non** sono state toccate: erano non bloccanti.
- Il video è una ricodifica del `_v1` (una generazione in più); sul foglio dei fotogrammi non si vedono differenze.
- I file del `_v1` (pezzi, sha256, json del controllo, foglio) sono stati tolti dal ramo e sostituiti dai `_v2`; restano nella storia del ramo (commit `3a2eac0`).
Tag `moda-laboratori-III-IV-lez16` · docente: Prof.ssa Caputi · 23/12

## 1. Stato della consegna (aggiornato 27/12)
- **Parte 1 e Parte 2 CONSEGNATE.** Parte 1: sigla, copertina, introduzione, argomenti 1–3 (51,6 min). Parte 2: spiegone della Parte 1, argomenti 4–5 (spacchi e tasche; cicli di confezione), glossario, ripasso finale, mappa finale, verifica di sbarramento (12 domande, soglia 80%, `verifica_finale.json`), sigla finale, intro Compiti e compiti (37,7 min: sotto i 50, il materiale della prof è questo, non si allunga).
- Voci `A4_APPR` e `A4_INS` rifatte dalla master il 27/12 e montate. Trascritte con la mia trascrizione: `A4_INS` giusta; `A4_APPR` ora dice «scostamento di 2,5 cm» come la prof. **Non verificato:** la trascrizione legge «sormonto consigliato è di 4,5 cm» dove il testo approvato dice «quattro centimetri»; la durata della parola (circa 0,9 s) è quella di «quattro centimetri» e il «,5» sembra un errore di ascolto, ma va riascoltata dalla master.
- **Tavole del libro della prof ridisegnate a mano in SVG** (30 tavole, 3 agenti disegnatori; tutte le scene con figure rifatte in Parte 1 e Parte 2). Dettagli nella sezione 9.
- Misure audio: Parte 1 −16,0 LUFS, picco vero −1,6 dBTP; Parte 2 −16,1 LUFS, −1,8 dBTP. Formato 1920×1080 30 fps. Pesi 236 MB e 223 MB. `controllo_rapido`: ESITO OK per entrambe, nessuna pausa muta, nessuna schermata ferma oltre 3 minuti, nome del docente mai nel piè di pagina (Parte 2: il titolo «0/1 parole» è normale: la Parte 2 non ha copertina).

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

### Parte 2 (fine di ogni pezzo del docente)
| Pezzo | Parte | Fine nel video (min:s) | Ultime parole del prof (dalla trascrizione) | Frase finita |
|---|---|---|---|---|
| A4a | 2 | 8:00.7 | «…ad ottenere un effetto pulito nella resa finale.» | sì (frase intera sul testo) |
| A4b | 2 | 13:54.5 | «…attraverso l'utilizzo di una cugitura lineare di precisione.» | sì (frase intera sul testo) |
| A5a | 2 | 18:27.7 | «…sezioni che vanno a completare il capo stesso.» | sì (frase intera sul testo) |
| A5b | 2 | 23:02.2 | «…consegnare il capo precedentemente richiesto o comunque ordinato.» | sì (frase intera sul testo) |
| A5c | 2 | 28:34.1 | «…quale abbiamo bisogno comunque ci vengono appunto richiesti.» | sì (frase intera sul testo) |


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

## 9. Tavole ridisegnate in vettoriale (decisione di Sara, 27/12)
- 30 tavole in `tavole_svg/pNN.svg`: linee vere (`path`, `line`, `rect`), testo vero in Figtree, nessuna immagine incorporata (controllato: 0 `<image>`). Colori originali. Disegnate a mano (nessun tracciamento automatico) da 3 agenti; le scene sono state rese di nuovo con le tavole SVG (sia Parte 1 sia Parte 2); durante le tavole larghe le «Parole chiave» si nascondono per non sovrapporsi.
- **Controllo da un agente separato** (non ha disegnato): 1° controllo a 4× su 30 tavole: 14 OK, 16 da correggere; correzioni; 2° controllo a 4×: 28 OK, 2 da correggere (p06, p22) più 3 difetti nuovi (p36, p37, p42); correzioni; 3° controllo su queste 5 pagine: tutte OK. Rapporti: `controllo_4x.md`, `controllo_4x_bis.md`, `controllo_4x_ter.md`; log dei disegnatori `log_A.md`, `log_B.md`, `log_C.md` (refusi corretti per pagina e scritte dubbie).
- **Non verificato:** il «controllo al millesimo» è fatto **a vista**, non con misura strumentale: rette strutturali entro circa 1,5–3 px; curve di schizzi e sagome spesso oltre i 2 px (stimate fino a circa 10 px nei casi peggiori, giudicate minori). Il carattere Figtree sostituisce il serif della sorgente (larghezze diverse, righe adattate). Bordi ondulati e ricci più regolari dell'originale; ferro da stiro e forbici più semplici; p51 maniche e polsini più angolari; p08/p09 fase 4 e p18 (pizzo) al limite.
- **Scritte ricostruite perché illeggibili nella sorgente (da confermare alla master o sul PDF della prof):** p06 righe grigie sotto AL2d/e/f; p17 «G3»/«C4 e C3»; p18 tutto COs3; p29 MA4 e MA5 («1.5-5 cm»); p31 PO2; p35 didascalie; p42 «Fused interfacing» (sorgente «Pused»), fase 1 e «TAGLIARE CENTRETO»; p48 «Stirare le punte» (sorgente «Slicare»); p50 operazioni 24, 25, 28, 29, 33; p49 «del davanti destro» (sorgente «dei davanti destro»: correzione grammaticale). p03: ultima riga «Tf1» (ingrandendo la sorgente). p25: tolta una riga duplicata della sorgente. Numeri e misure sono come nella sorgente.
- p08 e p09 contengono la stessa tavola (una a scala diversa).
