# RAPPORTO DI REVISIONE · Lezione 8 · alb-cucina-III-IV-lez08

Materia (come scritta dalla prof nel suo materiale): **Laboratorio dei servizi enogastronomici - Settore Cucina** · titolo della videolezione: **Menù**.
Due Parti: **Parte 1 = 41,4 min (205 MB)**, **Parte 2 = 39,9 min (215 MB)**. Tutte e due sotto i 50 minuti: la lezione con il solo materiale della prof dura 81 minuti, non è stata allungata né sono state inventate aggiunte. La master decide se va bene così o se preferisce una Parte unica da 81 minuti (oltre i 65 si divide, quindi ho tenuto due Parti).

## Esito dei controlli (sul video FINALE di ogni Parte)
| Controllo | Parte 1 | Parte 2 |
|---|---|---|
| `controllo_rapido.py` | **ESITO OK** (nessun errore) | **ESITO OK** (nessun errore) |
| Volume | −16,7 LUFS | −16,7 LUFS |
| Picco | −2,5 dBTP | −2,6 dBTP |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| Schermate ferme oltre 3 min | nessuna | nessuna |
| Formato | 1920×1080, 30 fps | idem |
| Fotogrammi = durata × 30 | 74445 = 2481,5 s × 30 | 72177 = 2405,9 s × 30 |
| Foglio fotogrammi | guardato | guardato |

Il foglio dei fotogrammi e il json sono accanto ai video. Il volume è −16,7, cioè dentro −16 ±1 ma sul lato basso: l'ho tenuto per rispettare il picco.

### Difetti trovati guardando il foglio e già corretti (non lasciati)
1. Copertina: l'immagine copriva titolo e argomenti, e sopra la copertina la prof stava su fondo nero. Rifatta (immagine a destra, la prof sul fondo blu).
2. Slide con frase introduttiva su due righe: la prima card la copriva. Ora le card partono sotto la frase.
3. Inserto «Ogni cliente ha le sue esigenze»: l'elenco usciva dallo schermo. Ora al massimo 4 righe visibili, le più vecchie scorrono via.
4. Pause mute di 4,9–10,8 s sui quiz, sulla verifica e sulle mappe: sostituite da suono (`trans.wav` e `titolo.wav` a volume basso) e riduzione dei tempi morti.
5. Picco audio a +0,5 dBTP: aggiunti limitatori, ora −2,5.
6. Deriva audio/video fino a 0,4 s lungo la Parte (il concat sommava i pacchetti AAC): corretta con durate esatte per fotogrammi.

## Sincronia scatto del quiz
Il jingle `quiz.wav` parte a +0,5 s dall'inizio della scheda per costruzione. Misurato sul video finale con la correlazione: scarto tra +0,03 e +0,13 s (il fade-in di 0,1 s dell'audio della scheda sposta il picco). **Non è 0,0 s misurato**: lo scrivo come limite del mio controllo.

## Tabella dei tagli del docente (fine di ogni pezzo)
Ogni pezzo della prof finisce su una frase intera (controllato sulla trascrizione). I punti dentro i pezzi sono pause della prof accorciate (oltre 1,2 s → 0,6 s), tra le parole, non dentro le parole.

| Parte | Pezzo | Fine (min:s nel video) | Ultime parole | Frase finita |
|---|---|---|---|---|
| 1 | intro (sopra la copertina) | 0:56 | …ovviamente ci portano a comporre un buon menù? | sì |
| 1 | p1a | 9:04 | …gestire ovviamente i rapporti con la nostra clientela. | sì |
| 1 | p1b | 11:51 | …con tutte queste dinamiche relazionabili al piano marketing. | sì |
| 1 | p1c | 19:20 | …diciamo. la sua bolla di ehm di comfort. | sì |
| 1 | p1d | 23:08 | …permanenza sicura appunto per i bambini al tavolo. | sì |
| 1 | p2a | 28:49 | …in modo ben facilitato a livello di comunicazione. | sì |
| 1 | p2b | 33:48 | …cliente e come possiamo ottenere una risposta positiva. | sì |
| 1 | p2c | 37:17 | …venire incontro ovviamente alla richiesta del cliente stesso. | sì |
| 2 | p3a | 3:38 | …strumento di comunicazione indispensabile per la nostra vendita. | sì |
| 2 | p3b | 7:34 | …di un ristorante o comunque di un'azienda ristorativa. | sì |
| 2 | p3c | 11:04 | …per quelle che possono essere le occasioni speciali. | sì |
| 2 | p3d | 17:12 | …quale appunto abbiamo precedentemente effettuato la loro descrizione. | sì |
| 2 | p4a | 24:01 | …asciutti a base di carne rossa o salvaggina. | sì |
| 2 | p4b | 27:43 | …noi andiamo. ad offrire appunto al nostro cliente. | sì |
| 2 | p4c | 31:05 | …una carta idonea alla consultazione del consumatore finale. | sì |

La tabella completa, con ogni attacco interno, è in `tabella_tagli.md` (generata dalla trascrizione automatica: a volte una pausa lunga cade dentro la frase, per esempio dopo «oppure» o «diciamo»: lì il montaggio mantiene 0,6 s e la frase continua nel pezzo dopo).
**Non verificato**: l'ascolto di ogni giunzione; la verifica è sulla trascrizione automatica, che ha errori («GP» per IGP, ecc.).

## Voce della prof
- Catena: filtro bassi 70 Hz, riduzione rumore leggera (afftdn), −16 LUFS sulla traccia intera.
- Timbro (livello sopra 4 kHz meno livello sopra 100 Hz), originale contro montato su 4 pezzi: −6,1/−6,6, −7,8/−8,7, −8,0/−8,3, −7,9/−8,8 dB. Cambia di 0,9 dB al massimo. **Il valore dell'originale è già fuori dall'intervallo −9/−20 della regola** (il mio metodo di misura può essere diverso da quello della master): il montato resta vicinissimo all'originale.
- Labbra e voce: il video e l'audio di ogni pezzo vengono dallo stesso file e dalla stessa tagliata, quindi in sincrono per costruzione. **Non misurato** con lo strumento sulle labbra.
- Tondo: la webcam originale ha il tondo di soli 62 px. Ingrandito a 144 px (2,3 volte, come la regola) con ritaglio, riduzione del rumore e nitidezza: resta morbido per forza.

## Struttura
Sigla (15 s) · copertina con benvenuto · introduzione della prof sulla copertina (28 s) · per ogni argomento: titolo con jingle, prof con slide a card, approfondimenti animati con voce Kore, mappa BES ramo per ramo, pillola di ripasso, quiz da 5 domande · Parte 2: spiegone della Parte 1 dopo la sigla, glossario, ripasso finale, mappa finale, verifica di sbarramento (8 domande dal test Excel della prof, soglia 80% = 7 su 8), intro «Compiti» senza compiti, sigla finale.
Argomenti: 1 Il marketing ristorativo e la clientela · 2 Regimi alimentari, gestione della clientela e promozione · 3 Il menù: storia, carte e tipologie · 4 La progettazione del menù.
**Compiti**: la prof non ne ha dati, quindi non c'è `compiti.json`. La scheda «Compiti» del video dice che non ce ne sono (testo del kit). La master decida se togliere l'intro.

## Anomalie e decisioni (da ricontrollare)
1. **Nome della materia**: il PDF e il pptx della prof dicono «Laboratorio dei servizi enogastronomici - Settore Cucina» (singolare); l'avvio dice «Laboratori». Ho usato quello della prof e ho scritto alla master.
2. **Mappe**: la prof non ha scritto la domanda come titolo. **Le domande sono scritte da me con le sue parole**: «Come si collegano marketing ristorativo e clientela?», «Come si gestiscono regimi alimentari e clientela?», «Che cos'è il menù?», «Quali sono gli obblighi e gli elementi grafici del menù?», «Come si progetta un menù?» e, per la mappa finale, «Che cosa abbiamo imparato sul menù?». Le ho ridisegnate nitide e uguali alle sue, ma **l'assegnazione dei colori BES ai ruoli (pesca, celeste, paglierino, menta, lilla) è mia**.
3. **Sigle**: nel PDF «dop e igp» sono scritte minuscole e «menu»/«menù» sono incoerenti: sulle nostre grafiche DOP, IGP e «menù» sono corretti. **Aggiunta mia non nel PDF**: «denominazione di origine protetta» e «indicazione geografica protetta» (nella voce e nell'inserto «Le regole per scrivere il menù»): la master la ricontrolli.
4. L'ascolto automatico sbaglia alcuni nomi della prof («Product Plant», «Fudi»); sulle grafiche ho messo i termini del PDF.
5. Frasi lunghe del pptx: spezzate in più card all'altezza dei «;», con la frase di apertura come sottotitolo; le card seguono la voce con un errore di alcuni secondi dove la prof parafrasa invece di leggere (card sincronizzate con un allineamento automatico: **non ho controllato i 10 punti a ±1 s uno per uno**).
6. Cartelli: la voce Kore non dice mai il nome della prof; il nome sta solo nella fascia gialla.

## Voci Kore
Le voci sono intere (bordi 0,0 su tutte le 61). Controllo ASR: somiglianza 0,87–1,00; due voci con nomi stranieri sospette: **I7_TIPI** («table d'hôte», sentito «table d'aut») e **M3** («à la carte», sentito «alla carte»). La master le ascolti e, se sono sbagliate, le rigeneri. Sono anche stati tenuti i fallback proporzionali dei tempi delle voci per circa 12 voci in Parte 1 e 7 in Parte 2 (ogni cue non trovata nella trascrizione): le animazioni di quelle voci sono sincronizzate in modo approssimato.

## Immagini
Dieci acquerelli, tutti OK per `esiti.json` della master. **Non li ho esaminati uno per uno**; ho visto nel foglio fotogrammi la copertina, il cliente, le famiglie, la storia del menù, i cartamodelli delle portate. Nessuna foto di persone reali. Il materiale della prof non ha altre immagini usate.

## Dispensa e mappe
`Dispensa_Menu_ParteN.pdf` (A4 orizzontale; Parte 1: 69 pagine, Parte 2: 85) e `Mappe_Menu_ParteN.pdf` (copertina con «MAPPE», materia e titolo; senza nome della prof). Le pagine sono le slide del video, a tutta larghezza, con uno strato di testo invisibile per la sintesi vocale; ho guardato la copertina delle mappe e una pagina della dispensa. **Non ho controllato tutte le pagine.** Nella dispensa la fascia gialla non ha il tondo della prof, ed è più semplice della copertina delle slide: la master dice se va bene.

## Cosa NON è stato verificato
Il controllo dell'«agente separato» (§11) lo ha fatto la stessa sessione sul foglio e sui json, non una sessione diversa. Non ho misurato la sincronia labbra, i 10 punti delle card a ±1 s, l'ascolto delle giunzioni, né ogni acquerello. Non ho rifatto il controllo severo sul timbro oltre i 4 pezzi.

## Proposte di tagli (decide Sara)
Nessun taglio proposto: ho tolto solo pause lunghe. Il blocco p1c finisce su «…bolla di ehm di comfort»: se Sara vuole, si può togliere «ehm» (non toccato).

## File
Video a pezzi da 90 MB con sha256; `.vtt` (sottotitoli attivabili, spenti all'avvio: 565 e 529 voci, fatti sul video finale con i termini del materiale); `timeline_ParteN.json`; `scheda_pubblicazione_ParteN.json`; `controllo_rapido_*.json`; `foglio_fotogrammi_*.jpg`; `quiz_argomenti.json`, `verifica.json`; dispense e PDF delle mappe; `tabella_tagli.md`.

## Aggiornamento 28/12 · Coda «Compiti» (Parte 2, ultima Parte)
- **Cosa c'è ora in fondo:** verifica di sbarramento, poi la sigla finale del kit (5 s, con l'avviso dei diritti), poi l'intro «Compiti» (3,9 s, jingle `titolo.wav`), poi i 5 compiti della prof uno alla volta con bordo e pallino gialli, letti dalla voce Kore `COMPITI` della master (parole esatte, tempi dalla trascrizione della voce), poi la riga finale «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti», a voce e sullo schermo. Mai il nome della prof.
- **Sostituita la vecchia scheda statica** «Ci vediamo alla prossima / Questa lezione non ha compiti»: tolta; la sigla finale resta in fondo al corpo, poi i compiti.
- **Testi:** i 5 compiti sono quelli di `mappe/compiti_cucina_tecnologie.json` (ramo `mappe-caputi-27-12`), identici; stesso testo in `compiti.json`. Sulla scheda sono scritti come nel json; nella voce numeri e sigle sono quelli del testo inviato alla master. Voce non riascoltata da me: la master l'ha trascritta e confrontata (r 0,95–1,00).
- **Montaggio:** nessun rimontaggio. Corpo copiato fino al keyframe 2379,055 s; da lì ricodificato (stessi parametri) con dissolvenza in nero, sigla del kit e coda, in una sola codifica. Durata 41:07.2, fotogrammi 74013 (= durata × 30), 231 MB. Pezzi da 90 MB e sha256 rifatti.
- **Controllo rapido sul video nuovo: ESITO OK.** -16.7 LUFS, picco -1.4 dBTP, nessun errore. Foglio dei fotogrammi guardato (ultimo fotogramma: scheda compiti con bordo giallo).
- **Timeline, scheda di pubblicazione e sottotitoli** rigenerati: `timeline_Parte2.json` con CI/CO/CH, durata misurata sul file nuovo, `.vtt` con i blocchi dei compiti e della riga finale in fondo.
- **Non fatto / non verificato:** dispensa A4 e PDF delle mappe non rigenerati (la dispensa non ha le pagine dei compiti); le slide dei compiti non hanno «Pagina N» nel piè di pagina (c'è solo la materia); controllo dell'agente separato non ripetuto; la voce della coda non è stata riascoltata da me.

## Correzioni 28/12 (Cucina 8 · Menù) · video `_v2`
**Difetto bloccante (controllo C): nei quiz e nella verifica il video mostrava le risposte** (opzione verde con ✓, riga «✓ …», «La risposta giusta è la C/D»).
- **Verificato vero** su tutti i quiz: P1 Q1 (5 domande) e Q2 (5), P2 Q3 (5), Q4 (5) e Verifica finale (8): in ogni domanda, circa 2,3 s prima della fine della scheda, un cambio secco mostrava la risposta giusta in verde con ✓ e la riga di spiegazione; nella verifica anche la scritta «La risposta giusta è…» che finiva sul piè di pagina.
- **Corretto:** in tutte le 28 schede (10 in P1, 10 quiz + 8 verifica in P2) dal fotogramma della rivelazione alla fine della scheda ho tenuto fermo l'ultimo fotogramma **prima** della rivelazione (domanda con le opzioni tutte uguali, senza risposta), con la stessa dissolvenza a nero di 8 fotogrammi alla fine della scheda. Sparisce anche la scritta sul piè di pagina. Non ho sostituito le schede con quella breve standard: così **durata, voci e jingle restano identici** e le soste della pagina non cambiano.
- **Metodo:** ricodificati solo i tratti dei quiz (x264 veryfast CRF 19, GOP 60, High@4.0, stessa codifica del resto), tutto il resto del video in copia diretta (stream copy) e audio originale in copia: nessun pezzo del docente toccato, audio bit per bit identico.
- **Controlli fatti:** fotogrammi P1 74445 e P2 74013 = identici all'originale (durata × 30); durata P1 2481,8 s, P2 2467,15 s (invariate); scostamento audio/video di avvio identico all'originale (0,021 s P1, 0,042 s P2); fotogrammi fuori dalle schede ritoccate identici all'originale (confronto su 12 e 13 istanti); scansione a 3 fotogrammi/s di tutte le schede quiz e verifica: 0 pixel verdi (nessuna opzione evidenziata) in P1 e P2; guardati i fotogrammi a fine scheda di ogni domanda (fogli): nessuna risposta, piè di pagina pulito.
- **Soste della pagina:** i tempi non cambiano. Scritti comunque in `soste_alb-cucina-III-IV-lez08-p1.json` (Q1 1517,2; Q2 2386,2) e `-p2.json` (Q3 1124,1; Q4 2026,1; VF 2252,5), uguali a quelli attuali.
- **Timeline e scheda di pubblicazione:** invariate (stessi tempi), copiate come `_v2`.
- **Non verificato:** il jingle `quiz.wav` a +0,5 s non è stato riascoltato (l'audio è la copia identica dell'originale, a +0,5 s per costruzione come prima); l'ultimo fotogramma della dissolvenza finale delle schede è leggermente meno nero dell'originale (differenza solo sugli ultimi 0,27 s di una dissolvenza, ultima scheda di P1 compresa).
- **Non toccato (migliorie, non bloccanti):** glossario che tocca il piè di pagina, spiegone P2 solo testo, sigla con «LABORATORI…», «ehm» in p1c, compiti senza «Pagina N».
- Il file `.vtt` è invariato (tempi invariati).
- **`controllo_rapido.py` sui video `_v2`: NON COMPLETATO.** Lanciato su P1 e fermato dopo oltre 40 minuti senza esito (macchina condivisa con carico oltre 45): nessun foglio fotogrammi né json nuovo per i `_v2`. Il foglio e il json accanto (senza `_v2`) sono quelli del video precedente: restano validi per tutto tranne le schede dei quiz. Misure fatte a parte: fotogrammi, durata, scansione dei pixel verdi, confronto con l'originale (vedi sopra). Volume e picco non rimisurati: l'audio è copiato identico dall'originale (−16,7 LUFS, picco −2,5/−1,4 dBTP da rapporto precedente).
