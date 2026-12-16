# Rapporto di revisione · Tecnologie (Prof.ssa Caputi) · «Nobilitazione, Parte II» · moda-tecnologie-III-lez07

Materiale della prof: video 68,2 min (oltre i 65) → **2 Parti**, tagliate alla fine di un argomento.
Montaggio rifatto da zero nel modello Gonna / grafica del 22/11 (fondo bianco, card intere, schede blu, prof nel tondo ripulito con fascia gialla). Riusati dal 22/11 solo trascrizione, quiz e voci giuste.

## Misure (file finali `Tecnologie_Lez7_Parte{1,2}_1080p.mp4`)
| | Parte 1 | Parte 2 |
|---|---|---|
| Argomenti | 1–5 | 6–9 |
| Durata | 40,65 min | 41,57 min |
| Fotogrammi (durata×30) | 73164 = attesi | 77076 = attesi |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz | idem |
| Peso | 175 MB | 175 MB |
| Volume | −16,2 LUFS | −16,2 LUFS |
| Picco vero | −1,7 dBTP | −1,7 dBTP |
| Timbro (>4 kHz / >100 Hz), originale −19,1 dB | −19,9 dB | **−20,4 dB** (0,4 dB oltre il −20 indicato; 1,5 dB dall'originale; lontano da −25) |
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Jingle quiz (scarto) | +0,003 s (Q1–Q5) | +0,003 s (Q6–Q9) |

Il foglio dei fotogrammi di entrambe le Parti è stato aperto e guardato: piè di pagina solo materia + «Pagina N», schede titolo/ripasso/glossario/quiz in blu a tutto schermo, card intere a 3 al massimo, bordo giallo sulla card in corso, nessun nome della prof fuori dalla fascia gialla, nessuna pausa muta oltre 2,5 s.
Il controllo del picco ha richiesto un secondo passaggio: il primo montaggio aveva +2 dBTP (limitatore a campioni, non sovracampionato). Ora limitatore a 192 kHz; l'audio è stato rimontato sul video già codificato (video identico, nessun rifacimento).

## Struttura
Sigla → copertina (titolo esatto «Nobilitazione, Parte II», voce di benvenuto) → per argomento: titolo con jingle, prof con slide, approfondimento animato, pillola di ripasso con jingle, scheda quiz (5 s, jingle) → glossario → ripasso finale. La Parte 2 si apre con lo **spiegone** della Parte 1 (voce Kore, acquerelli della Parte 1) e si chiude con la **verifica di sbarramento** (scheda + jingle; le 12 domande del test Excel in `verifica_finale.json`, soglia 80% = 10/12) e la sigla finale con avviso dei diritti.
Argomenti: 1 Trattamenti e sistemi di macchine · 2 Durata e obiettivi delle nobilitazioni · 3 Mercerizzazione, calandratura e lucidatura · 4 Marezzatura, ceratura e stabilità dimensionale · 5 Le nobilitazioni che agiscono sul pelo · 6 Uso del prodotto e mano del tessuto · 7 Solidità del colore e prove · 8 Controlli, sicurezza e norme tecniche · 9 Tutela del consumatore e casi reali.
Quiz (5 domande × 9 argomenti) dal materiale della prof, approvati dalla master: `quiz_argomenti_ParteN.json`.

## Tagli della prof: tabella (fine di ogni pezzo)
Un solo pezzo continuo per argomento; tagli solo su pause tra frasi, ai fotogrammi (1/30 s), audio tagliato in modo identico (sincronia per costruzione). Pause > 1,2 s accorciate a 0,6 s **solo dopo fine frase** (. ? !).
| Arg. | Minuti nel video-prof | Ultime parole | Frase finita |
|---|---|---|---|
| 1 | 0.0 → 3.8 (orig. 0:00–3:48) | …effettuare le lavorazioni richieste sui nostri vari tessuti. | sì |
| 2 | 3.8 → 12.3 (orig. 3:49–12:16) | …sia inoltre rimosso successivamente con un lavaggio adeguato. | sì |
| 3 | 12.3 → 22.1 (orig. 12:16–22:06) | …dei rigati. In questo caso parliamo dei Sears. | sì |
| 4 | 22.1 → 30.2 (orig. 22:06–30:09) | …immesso da dei tubi posti in apposite camera. | sì |
| 5 | 30.2 → 33.1 (orig. 30:09–33:03) | …in qualche modo di migliorare questo processo stesso. | sì |
| 6 | 33.1 → 38.8 (orig. 33:03–38:46) | …ci aiuta a distruggere i batteri sotto l'unica. | sì |
| 7 | 38.8 → 47.4 (orig. 38:46–47:23) | …dei grigi che possiamo vedere appunto qui accanto. | sì |
| 8 | 47.4 → 57.3 (orig. 47:24–57:19) | …stesso che va ad acquistare quel determinato materiale. | sì |
| 9 | 57.3 → 68.2 (orig. 57:19–68:10) | …andare ad ottenere a ciclo di lavorazione ultimato. | sì |
(Le parole «Um», «sotto l'unica», «dei Sears» sono come le trascrive il riconoscimento vocale; l'audio non è modificato.)
Inizio dei pezzi: tutti cominciano su frase intera (controllato sulla trascrizione: es. «Procediamo con il discorso…», «La mercerizzazione invece subentra nel 1791…», «La goffratura…», «In realtà c'è da dire che…»); nella tabella sopra il pezzo 3 mostra «mercizzazione» perché il riconoscimento vocale aveva spezzato la parola «La».

## Proposte di taglio (decide Sara — NON eseguite)
La prof ripete spesso gli stessi concetti e usa riempitivi («diciamo», «Um»). Non ho tagliato nulla oltre alle pause. Se Sara vuole accorciare, le Parti sono già sotto 42 min, quindi non c'è necessità di tagli.

## Cose da sapere / NON conformi (dichiarate)
1. **Parti più corte di 50 min** (40,65 e 41,57): la lezione ha solo 68 min di prof, le schede quiz sono segnaposto di 5 s (quiz sulla piattaforma) e le voci Kore sono brevi. Non allungato (CLAUDE.md §3.6).
2. **Nessuna mappa**: il PDF della prof è solo testo, nessuna mappa → nessuna mappa inventata (§6). Ogni argomento chiude con la pillola; niente mappa finale e niente PDF delle mappe.
3. **Compiti (v2, 16/12)**: la prof li ha mandati dopo la prima consegna. Aggiunti in fondo alla Parte 2, dopo la sigla finale: intro «Compiti» di 3,5 s con jingle, una sola voce Kore `COMPITI` con i 5 compiti (parole esatte di `compiti.json`), un compito alla volta col bordo giallo (tempi dai silenzi della voce: 0, 11,2, 22,9, 34,2, 47,6 s; guardati 3 fotogrammi), riga finale `COMPITI_FINE`. Il resto della Parte 2 è invariato. `compiti.json` consegnato. Il numero di lezione del titolo del PDF della prof non compare nel video.
4. **Pillole con meno di 4 righe**: argomento 1 e argomento 3 hanno 2 righe (voci disponibili).
5. **Approfondimenti animati di 17–32 s** (voci Kore più corte dei 40–60 s richiesti): A1, A2, A3 (lino/prato) e A3b (mercerizzazione), A4 (lana cotta), A5 (cardo), A6 (loto), A7–A9. Sono solo dal materiale; in alcuni non c'è immagine.
6. **Voci pillola difettose, ancora da rifare**: `A3_R1` (coda in più «il carbonissato…») e `A3_R2` (pronuncia «carbonissaggio» errata) sono usate nella pillola dell'argomento 2 della Parte 1. Rigenerazione richiesta alla master (`A3_R1_R2`, `A3_R2_R2` in `testi_voci.json`, non ancora arrivate): quando arrivano si rifà **solo la Parte 1** (circa 25 min). Le altre 84 voci sono state trascritte e confrontate: nessun'altra difettosa (differenze solo su gergo del riconoscimento vocale).
7. **Pronuncia dei nomi stranieri** (crock meter, Martindale, Random Tumble Pilling Tester, Solarbox…) NON verificata ascoltando.
8. **Una card sola oltre 60 s** nell'argomento 9 (77,5 s); argomento 1: 47 s. (non bloccante)
9. **Tondo della prof**: 192 px, circa 1,4× il tondino originale; la qualità è limitata dall'origine (62 px di diametro).
10. **Timbro Parte 2** −20,4 dB (vedi tabella).
11. **Sincronia labbra/voce**: garantita dal taglio identico di video e audio, **non misurata** con strumento.
12. **Le 10 verifiche card/trascrizione** (bordo giallo ±1 s): allineamento automatico PDF↔parlato con ancore; non fatte a campione a mano.
13. **Verifica di sbarramento**: nel video solo scheda introduttiva con jingle; le domande sono nel json (come la consegna accettata di Laboratori lez5).
14. Acquerelli non usati: `IMG_T2_calandra`, `chintz`, `marezzato`, `mantella`, `operaio` (inclusi nello spiegone solo alcuni). Fonte immagini: acquerelli generati dalla master; nessuna immagine web, nessuna foto di persone.

## Refusi e anomalie del materiale della prof
- Il PDF è testo; le slide mantengono le sue frasi intere (maiuscola iniziale ripristinata dove l'elenco puntato era minuscolo).
- Sottotitoli: i termini sbagliati dal riconoscimento vocale sono corretti con il vocabolario del PDF (es. «mercerizzazione», «carbonissaggio», «Martindale», «crock-meter»). La prof parla «dei Sears» nel parlato: nei sottotitoli è lasciato come la trascrizione indica; da ricontrollare dalla master.
- Numeri e misure riportati come li dice/scrive la prof, senza calcoli (es. «1791» mercerizzazione, 20%, 40% di resistenza, 20 ore, 5 kg per 4 ore a 37 °C, 7.000 / 14.000 / 20.000 cicli).
- Il test Excel (12 domande) usato tale e quale.

## File consegnati
Video a pezzi da 90 MB con sha256, `.vtt` (544 e 559 cue; spenti all'avvio), `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `quiz_argomenti_ParteN.json`, `verifica_finale.json`, fogli dei fotogrammi e `controllo_rapido_*.json`, dispense A4 (`Dispensa_Tecnologie_Lez7_ParteN_A4.pdf`, testo selezionabile, copertina con solo materia e titolo, piè di pagina materia + pagina).


## v2 (16/12)
Solo Parte 2 ricodificata con il pezzo Compiti. Parte 1 invariata. controllo_rapido Parte 2: ESITO OK; jingle quiz +0,003 s; timeline, scheda e vtt rigenerati (i compiti non hanno sottotitoli: voce Kore). La sigla finale ora non è più l'ultimo pezzo: seguono intro e compiti (come CLAUDE.md §3.4).
