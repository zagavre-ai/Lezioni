# Storia V · La Prima guerra mondiale · Parte 2 · v2

## Correzioni 28/12
Partenza: video 1080p della pagina (Vimeo 1253100814). Il ramo `revisione-storia-V-lez04` non esisteva. Il materiale è stato trascritto con `trascrivi.py` (trascrizione di P2 da 25:00 e di P3 fino a 16:00).

**Verifica del bloccante (fatta).** Il docente spiega l'argomento 6 a cavallo di due Parti. In P2 arriva fino alle donne (36:31). Guerra sui mari e genocidio degli armeni li dice in P3 (7:58-10:59 e 12:30-13:59), e lì le slide «06 · LA GUERRA TOTALE» sono sincronizzate con il parlato. Quindi l'ordine di P3 è quello del docente e non si tocca. Il difetto vero era in P2: pillola e quiz Q6 trattavano punti non ancora detti. Decisione della master (29/12 07:20): correggere solo P2 e SP3_3.

| Difetto | Stato |
|---|---|
| P2 pillola a 3 punti | **FATTO.** Tolti i punti 4 (guerra sui mari) e 5 (armeni): video e voce Kore da 2266,4 a 2279,5 s del vecchio video, cioè 13,1 s. Il taglio cade nel silenzio dopo «…emancipazione femminile.» (la voce finisce a 2265,75). Dopo il punto 3 la tabella resta ferma 1,4 s, poi dissolvenza di 0,43 s sulla scheda del quiz. Silenzio massimo 2,1 s prima dello scatto del quiz. |
| P2 card 4 «guerra sui mari» ferma fino a 36:31 | **GIÀ A POSTO, nessuna modifica.** Nei fotogrammi la card 4 è visibile ma mai accesa: resta accesa la card 3 fino all'approfondimento (≈36:32). Non c'è un'accensione anticipata da togliere. |
| Quiz Q6 domande 4 e 5 | **FATTO nel testo**, da mettere in pagina (la master): `quiz_Q6_P2.json`, Q6 completo di 5 domande. Le domande 1-3 sono invariate. La 4 (libertà civili sospese, leggi eccezionali, libertà di stampa) e la 5 (propaganda con manifesti, cartoline, uffici stampa) sono parole del docente in P2, a 33:02 e 34:56 della trascrizione. |
| Soste P2 | `soste_storia-V-lez04-p2.json`: Q4 794,33, Q5 1716,67 (invariati), **Q6 2269,57** (prima 2282,67). Verificato con fotogramma: la scheda quiz inizia a 2267,77 e 2267,77+1,8 = 2269,57. Durata nuova 2314,37 s (prima 2327,43). |
| SP3_3 (ripasso a inizio P3) | **TESTO RISCRITTO e inviato** a `voci-storia-V-lez04`, e la master è avvisata. **NON MONTATO in P3**: aspetta la voce. P3 resta com'è (versione vecchia). |

## Consegna
- `video/Storia_V_Lez4_Parte2_1080p_v2.mp4.part00-02` (`cat` per riunirli) e `SHA256.txt`. Riunito: 1920×1080, 30 fps, x264/AAC 48 kHz.
- Ricodificati con x264 veryfast CRF19 solo 153 fotogrammi (5 s) attorno al taglio. Il resto del video è copiato senza ricodifica. L'audio è stato ricodificato AAC 192k 48 kHz, tutto uguale tranne il taglio.
- `timeline_Parte2_v2.json`, `Storia_V_Lez4_Parte2_1080p_v2.vtt`, `soste_storia-V-lez04-p2.json`, `compiti.json`, `quiz_Q6_P2.json`, `controllo_rapido_P2_v2.json` e il foglio fotogrammi.

## Cosa NON è stato fatto o verificato
- **P3 non toccata:** SP3_3 da montare quando c'è la voce; la durata nuova sarà più corta (≈ 25 s contro 42 s), quindi le soste di P3 si spostano.
- **P1 non toccata.**
- **timeline/scheda_pubblicazione non rigenerate con `scheda_da_timeline.py`:** mancano le scene originali (il ramo revisione non esiste più). `timeline_Parte2_v2.json` è ricavata dalla pagina con tempi scalati. `scheda_pubblicazione_Parte2` non fatta.
- **Sottotitoli:** il `.vtt` è ricavato dai sottotitoli della pagina (parlato del docente e voci Kore). Non è rifatto sul video finale e può avere i tempi del docente imprecisi dopo il taglio. Dopo il taglio i tempi sono scalati di 13,1 s.
- **Non verificati:** sincrono labbra, timbro (invariati: il parlato del docente non è stato toccato); audio solo ricontrollato nel silenzio del taglio.
- **Migliorie del controllo non toccate** (approfondimento «Il fronte interno» con la carta del fronte mediorientale, compiti su fondo bianco, ecc.).

## Controllo rapido P2 v2
LUFS −16,5; picco −1,3 dBTP; 1920×1080 30 fps; 256 MB; nessun nome nel piè di pagina; nessuna scheda con fasce. ESITO «DA CORREGGERE» solo per una pausa muta di 3,4 s a 38:12 sulla scheda del glossario. È la stessa pausa già segnalata (era 38:25), non bloccante, non toccata. Per il bloccante nessun errore. Il foglio fotogrammi è consegnato ma non l'ho riguardato scheda per scheda.
