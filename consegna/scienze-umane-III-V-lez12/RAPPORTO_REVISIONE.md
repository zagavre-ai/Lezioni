# RAPPORTO DI REVISIONE · Scienze umane · Norme, istituzioni, devianze e controllo (Parte 1, unica)

## Misure (sul video finale)
- Formato 1920×1080, 30 fps, x264 veryfast CRF 22, AAC 192k 48 kHz, **323 MB**, durata **52.57 min** (una sola Parte).
- Volume **-16.2 LUFS**, picco **-1.6 dBTP**.
- `controllo_rapido.py`: **ESITO OK**, nessuna pausa muta oltre 2,5 s, nessuna schermata identica oltre 3 min, nome del docente assente dal piè di pagina.
- `controllo_jingle.py`: tutti i 6 scatti del quiz a +0,5 s, scarto massimo 0,01 s.
- Timbro del prof (rapporto acuti >4 kHz / 100 Hz–4 kHz, primo minuto dopo la copertina): originale −16,3 dB, finale −16,5 dB (limite −9/−20).
- Labbra/voce: il prof è montato con gli stessi fotogrammi e lo stesso audio dell'originale (taglio fotogramma per fotogramma), nessun fermo immagine; scarto non misurato con lo strumento dedicato.
- Voci Kore: trascritte dalla master (somiglianza 0,92–1,00, bordi 0,0). Pronuncia dei nomi stranieri (stateways, mores, folkways, labeling theory) **non ascoltata da me**: da controllare.

## Struttura
Sigla (15 s) · copertina con voce Kore · intro del prof (18 s) · 6 argomenti (titolo, prof con slide, approfondimento, mappa del prof ramo per ramo, pillola, quiz 5 domande) · glossario · ripasso finale · mappa finale · verifica di sbarramento (10 domande dall'Excel, soglia 80%) · sigla finale con avviso diritti · intro Compiti · compiti (4) letti da Kore.
Tempi in `timeline_Parte1.json` (verifica a 3056,4 s, compiti a 3069,9 s).

## Tagli del prof (inizio e fine di ogni pezzo)
| Pezzo | Fine (minuto video) | Ultime parole | Frase finita |
|---|---|---|---|
| D0 | 0:58 | …conoscenze. nel campo e nel mondo della sociologia. | sì |
| D1 | 6:26 | …si generano le istituzioni. Anzi andiamo ulteriormente avanti. | sì |
| D2 | 15:44 | …la propria sensibilità personale. la trasformazione delle istituzioni. | sì |
| D3 | 22:37 | …senso di frustrazione e sfiducia verso le istituzioni. | sì |
| D4 | 27:34 | …di più. Avanti, diciamo così, come potete vedere. | sì |
| D5 | 37:23 | …il proprio comportamento deviante e isolandosi dalla normalizzità. | sì |
| D6 | 47:06 | …comprendere. la portata dell'analisi della società e dell'uomo. | sì |

| Pezzo | Inizio (minuto video) | Prime parole |
|---|---|---|
| D0 | 0:40 | Buongiorno e benvenuti alla lezione Norme, Istituzioni, Devianze.… |
| D1 | 1:02 | Allora. Le famose norme comportamentali, famose perché riguardano… |
| D2 | 8:18 | Poi torniamo un attimo indietro. Che cosa sono… |
| D3 | 17:31 | Allora, quando le istituzioni assumono ampie dimensioni? E… |
| D4 | 24:22 | Ora entriamo in un altro capitolo, in un… |
| D5 | 29:18 | Le forme di devianza, adesso ci spostiamo su… |
| D6 | 39:18 | Parliamo infine di controllo sociale. Per arginare la… |

Pause oltre 2,5 s accorciate a 1 s in 4 punti (319, 788, 1212, 1346 s del sorgente circa).

## Verificato dall'agente separato (leggero, sul foglio dei fotogrammi)
Piè di pagina, schede blu, riquadro 4:3 con fascia, card ≤3, legenda mappe, tagli a fine frase: nessun difetto. Non verificabili sul foglio (li ho guardati io su 10 fotogrammi: copertina senza riquadro, titolo, quiz, pillola, glossario, verifica, sigla finale, Compiti: OK). Non ho fatto controllo severo fotogramma per fotogramma.

## Da segnalare alla master (non bloccanti, a mio parere)
1. **Slide ripetute** (il prof rilegge le slide in ordine sparso): «La trasformazione delle istituzioni» compare nell'argomento 2 (parlato a 395–471 s) e di nuovo nell'argomento 3 (941–999 s); «Che cosa sono le istituzioni?», «Status e ruoli», le slide di Merton e del carcere tornano più volte nello stesso argomento. Ho mostrato la slide dove il prof ne parla, nell'ordine delle sue parole.
2. «Norme implicite ed esplicite» è nell'argomento 2 (il prof la riprende a 471–521 s); «Forme moderne di devianza» è divisa: femminicidio nell'argomento 4, cybercrime nell'argomento 5.
3. Alcune card restano accese a lungo perché il prof spiega a parole prima di leggere la slide (es. slide 2, circa 2 min sulla prima card).
4. Il prof ha quasi sempre una sola card della slide in corso per volta; la frase introduttiva che finisce con «:» è mostrata in piccolo sopra le card, non come card.
5. **Immagine del prof piccola**: la webcam nel video originale è 246×138 px, ingrandita a 412×309 (ritagliata 4:3): risulta morbida.
6. Refuso corretto nelle slide: «devianze:» → «deviante:» (slide «La teoria dell'etichettamento»). Nelle parole del prof restano forme come «normalizzità» (sottotitoli).
7. Sottotitoli `.vtt`: parte docente da trascrizione automatica con correzione dei termini (Sumner, mores, stateways, folkways, Lemert, Becker); **da rileggere**. Le parti Kore sono dai testi.
8. Dispensa A4 e PDF mappe: senza riquadro del prof né fascia col nome; testo invisibile presente; la dispensa ha 28 pagine slide, numerate come nel video.
9. Nelle mappe il colore «celeste/lilla» non è usato (il prof non ha date né conseguenze); legenda con i soli colori usati. «presentano» sulla mappa delle istituzioni è scritto una sola volta (due frecce nella mappa del prof).
10. Nelle schede il nome dell'etichetta «Giorgio Mazzotti · PROF. DI SCIENZE UMANE» è in maiuscolo nella seconda riga.
11. Quiz per argomento (6×5) scritti da me dal materiale del prof: **da approvare dalla master**.
12. Nessun numero della lezione nei materiali; nessun «già visto» negli approfondimenti.

## Non verificato
Ascolto di tutte le voci; labbra/voce con strumento; controllo severo dell'agente separato sul video; ogni sottotitolo.
