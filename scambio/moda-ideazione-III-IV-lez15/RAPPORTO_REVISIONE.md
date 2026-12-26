# Rapporto di revisione · Ideazione, progettazione e industrializzazione dei prodotti di moda · «Il ‘500 europeo» (Prof.ssa Caputi)

Tag `moda-ideazione-III-IV-lez15`. Una sola Parte: **54 min 06 s** (3245,97 s, 97 379 fotogrammi = durata × 30), 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, **232 MB**, una sola codifica video. Il materiale della docente dura 34 min; con sigle, approfondimenti, mappe, ripassi e quiz si arriva a 54 min.
File: `Ideazione_Lez15_Parte1_1080p.mp4.parte_00…02` + `.sha256` (riunire con `cat`), `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json`, `compiti.json`, `verifica.json`, `quiz_argomenti.json`, `foglio_fotogrammi_*.jpg`, `controllo_rapido_*.json`, `Dispensa_…pdf`, `Mappe_…pdf`.

## Misurato (arrivato in fondo)
| Controllo | Esito |
|---|---|
| `controllo_rapido.py` sul video finale | **ESITO OK** (nessun errore; LUFS −16,2; picco −3,1 dBTP; pause mute oltre 2,5 s: nessuna; nessun nome nel piè di pagina; nessuna scheda con fasce; titolo in copertina 2/2 parole; nessuna schermata ferma oltre 3 min) |
| Foglio dei fotogrammi | guardato: fondo bianco, schede blu scuro a tutto schermo, tondo con fascia gialla, card intere a 40 px, mappe con legenda, sigla finale e «Compiti» |
| Scatto `quiz.wav` (controllo_jingle.py) | Q1 +0,002, Q2 −0,008, Q3 −0,011, Q4 −0,006, Q5 +0,001 s (tutti OK, limite 0,05) |
| Timbro della voce (energia >4 kHz rispetto a >100 Hz) | originale −10,0 dB, finale −11,0 dB (richiesto tra −9 e −20) |
| Volume | −16,2 LUFS, picco −3,1 dB |
| Tagli del docente | tabella sotto, 9 pezzi, tutti finiti su frase intera |
| Sottotitoli | `.vtt` fatto sul video finale, 428 blocchi, solo sulla voce della docente (come `sub_finale.py`); termini corretti a mano: gorgiera, fraise, haut-de-chausses, verdugale, tambour, picadillos, baviera |
| Voci Kore | 32 voci della master, tutte con somiglianza di trascrizione e bordo finale 0,0 (`controllo_voci.json` della master); date e numeri verificati nelle trascrizioni (diversi solo cifre/lettere equivalenti) |
| Controllo separato (agente diverso da chi ha montato) sulle mappe 1–5 | parole, struttura, frecce, legenda: tutto uguale all'originale, tranne i refusi corretti |

### Tagli dei pezzi della docente (fine di ogni pezzo)
| Pezzo | Fine (min:s) | Ultime parole | Frase finita | Ampiezza ultimi 50 ms |
|---|---|---|---|---|
| D1 | 1:51 | …società italiana, ma anche quella, diciamo, europea generale. | sì | 0.019 |
| D2 | 6:28 | …arrivare sul punto del ginocchio in modo aderente. | sì | 0.016 |
| D3 | 12:04 | …Applicate sull'acconciature si rivolgono all'utilizzo delle piume. | sì | 0.04 |
| D4 | 19:33 | …capelli vengono portati corti fino all'altezza degli orecchia. | sì | 0.016 |
| D5 | 23:08 | …arricchire le collezioni di questi grandi stilisti contemporanei. | sì | 0.012 |
| D6 | 29:35 | …abbiamo visto per le gorgere utilizzate dagli uomini. | sì | 0.027 |
| D7 | 32:22 | …Viene, diciamo riproposto appunto nella sfilata del Novecento. | sì | 0.022 |
| D8 | 40:05 | …comporta un comportamento diciamo naturale della figura stessa. | sì | 0.015 |
| D9 | 46:46 | …porre l'uomo appunto in un angolo e all'ombra. | sì | 0.008 |

Tagli solo nelle pause tra due frasi (pause oltre 1,2 s portate a 0,6 s), dissolvenze di 30 ms nel silenzio. Nel pezzo D3 (che nella prima codifica terminava sull'inizio della frase dopo, «Perché») la fine è stata anticipata di 0,17 s: ora termina sulla frase intera (ampiezza ultimi 50 ms 0,04 = fine della parola «piume»). Interventi tolti dal parlato: 6 brevi riempitivi («Um», incespicamenti) per un totale di pochi secondi.

## Correzioni fatte sulle nostre slide, mappe e dispensa (la master le ricontrolla)
«haute-de-chausser»→**haut-de-chausses**; «verdugade»→**verdugale**; «Stubben»→**Stubbes**; «accottellati»→**accoltellati**; «Martin Sitbon»→**Martine Sitbon**; mappa 2 «ABBIGLIAMENO»→ABBIGLIAMENTO; «Haute-de-chausses»→«Haut-de-chausses»; opzione del test «Banco» (per «Bianco») non usata.

## Anomalie nel materiale della docente (restano come dice lei: per la master e Sara)
- Slide: matrimonio del 1533 «tra Caterina de' Medici e il futuro sovrano francese **Enrico quarto**» (si tratta di Enrico II): riportato come dice lei, non detto a voce da lei.
- Stesse misure 84,5×62,5 cm per l'Infanta (1580) e per il ritratto Dorset (1616).
- Ritratti di Maria de' Medici e Luigi XIII datati «1611» nelle sue slide.
- Il titolo ha l'apostrofo aperto: «Il ‘500 europeo» (come nei suoi file).
- Le sue mappe non hanno una domanda come titolo: **titoli scritti da noi** con la domanda dei suoi compiti (mappe 1–5), da confermare.
- **Mappa finale (map6) costruita da noi** con sole parole delle sue 5 mappe; le scatole «Effetto: Forme sempre più rigide e geometriche» e «Influenza italiana, poi spagnola» sono una sintesi di sue parole (nelle sue mappe: «Irrigidimento progressivo delle forme», «Geometrizzazione del corpo», «influenza italiana», «influenza spagnola»). Se non va bene si toglie.
- Dalle card sono state tolte 5 slide (frasi mai dette a voce, elenco in `scartate.json` nel nostro archivio): nei pannelli compaiono solo frasi che la docente dice.
- Nel suo test Excel l'opzione «Banco» sembra un refuso di «Bianco».

## Cosa NON è stato verificato / limiti onesti
- **Pronuncia dei nomi stranieri e latini nelle voci Kore** (pourpoint, haut-de-chausses, schaube, picadillos, Stubbes…): la verifica con trascrizione automatica non la prova (il trascrittore sbaglia anche parole corrette). Da ascoltare a cura della master.
- **Sincronia labbra-voce**: per costruzione (stesso intervallo per video e audio, nessuno stiramento, partenza 0,000 s, durata audio/video entro 0,02 s). Misura numerica indicativa su due pezzi (correlazione movimento tondo / energia voce, poco affidabile): scarto −0,02 e −0,03 s rispetto all'originale; sul primo pezzo la correlazione era troppo bassa per concludere. **Non dimostrato entro 0,04 s.**
- **Accensione delle card ±1 s**: calcolata con l'allineamento automatico frase↔trascrizione; guardata sul foglio dei fotogrammi, ma non ho fatto i 10 controlli puntuali con la trascrizione.
- **Schermo fermo oltre 90 s (regola Caputi)**: nella parte della docente la schermata con le card resta uguale anche fino a ~105 s (pezzo D9, 2 card che si accendono a turno) e a ~65–70 s in altri; cambia l'evidenziazione, non il contenuto. Il controllo rapido (3 min) è OK; il limite di 90 s **non è rispettato strettamente in un caso**. Proposta alla master/Sara: inserire un inserto animato dopo la frase tecnica nel punto D9 (serve altra voce Kore).
- **Voce Kore lenta/lunga**: gli approfondimenti animati (Lo sapevi?) durano 40,5–54 s (rispettano 40–60 s); i riepiloghi illustrati (mini) 34–43 s.
- Picchi audio: 29 punti dove la voce della docente supera 0,9 di fondo scala sono stati attenuati di 4,4 dB per ±0,13 s (e c'è un limitatore a −4,4 dB): nessun taglio, ma una leggerissima attenuazione di picchi nella voce. Timbro misurato sopra.
- Mappa 6 e mappa 4 sono state ridisegnate dopo il controllo separato (testo fuori scatola, «II» orfano): ricontrollate a occhio su un fotogramma, **non ripassate dall'agente separato**.
- **«Parole chiave» (max 5) nella colonna destra: non fatte.**
- Dispensa: pagine = fotogrammi del video a stato finale (92 pagine, copertina con solo materia e titolo, nessun numero di lezione né nome del docente); testo invisibile ricavato con riconoscimento ottico (può contenere errori, soprattutto sulle schede blu). PDF delle mappe: copertina + «MAPPE» e le 6 mappe, **come immagini** (non vettoriale puro).
- Schemi nostri (busto/verdugale, due triangoli) disegnati da noi, non copie di uno schema della docente: il controllo millesimale del §8 non si applica a copie; non c'è stato confronto con originale.
- Nessuna immagine presa da Wikimedia o dal web: figurini e illustrazioni sono gli acquerelli generati dalla master (10, tutti a 1376×768; ritagliati i margini bianchi) e le immagini del materiale della docente.
- Sottotitoli solo sulla voce della docente, non sulle voci Kore.
- Il tondo misura 280 px a 1080p (circa 2,2 volte il tondino originale ridimensionato a 1080p).

## Tempi
Presa 23/12 ~20:04 UTC; voci arrivate 25/12; consegna 25/12 sera.
