# RAPPORTO REVISIONE · Scienza e cultura dell’alimentazione · «I derivati» (lez. 6)

Tag `alb-alimentazione-III-IV-lez06`. Lezione divisa in **2 Parti** (60 min di docente + inserti Kore = 84 min, oltre i 65).
- Parte 1: sigla, copertina, introduzione, uova, latte: 58.39 min, 163 MB.
- Parte 2: sigla, spiegone, yogurt, formaggi, glossario, ripasso finale, mappa finale, verifica, sigla finale, compiti: 25.73 min, 83 MB. **Più corta di 50 minuti**: non si è allungata (regola §3.6); la master può decidere di spostare il latte nella Parte 2.

## Esito controlli (misure)
| Controllo | Parte 1 | Parte 2 |
|---|---|---|
| `controllo_rapido.py` | **OK** | **OK** |
| Volume | -16.3 LUFS | -16.2 LUFS |
| Picco | -1.0 dBTP | -1.9 dBTP |
| Pause mute oltre 2,5 s | 0 | 0 |
| Fotogrammi = durata × 30 | sì (105109 = 105109) | sì (46315 = 46315) |
| Formato | 1920×1080 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica | idem |
| Scatto jingle quiz (`controllo_jingle`, atteso +0,5 s) | Q1 +0,034 s, Q2 +0,040 s | Q3 +0,023 s, Q4 +0,015 s |
Il primo giro del controllo rapido aveva dato DA CORREGGERE (picco +0,2 dBTP; 6 pause mute: maschere di titoli, quiz e mappe con code dei jingle silenziose). Corretto: suoni `trans`/`repaso` sotto le mappe finali, `trans` su titoli e quiz, limitatore sul picco; controllo ripetuto: ESITO OK.
Il foglio dei fotogrammi e il json sono accanto ai video e **sono stati guardati**.

## Scelte da confermare (master)
- **Titoli delle 5 mappe**: nessuna ha la domanda del docente come titolo; ho scritto io le domande con le sue parole.
  - M1 «Com’è strutturato l’uovo e quali proprietà tecnologiche ha?»
  - M2 «Com’è fatto il latte, come viene trattato e come viene prodotto?»
  - M3 «Come si produce lo yogurt e quali tipi esistono?»
  - M4 «Come si producono i formaggi e come si classificano?»
  - M5 «Che cosa abbiamo imparato sui derivati?»
- **Mappe**: le parole sono le sue; i riquadri grandi sono stati divisi in sotto-riquadri usando i suoi sottotitoli; ho aggiunto le glosse S/M/L/XL (piccole, medie, grandi, grandissime). **Il testo delle mappe M1, M2 e M4 è a 30 px, non 34**: con 34 px la struttura della docente non entrava nello schermo. M3 e M5 sono a 36 px.
- **Quiz** (4×5 domande, `da_approvare/quiz_argomenti.json`), **verifica** (`verifica.json`, 9 domande: il file Excel ne ha 9, non 10) e **compiti**: da approvare dalla master. Quiz scritti da me dalle frasi della docente; la voce non li legge.
- **Titolo della lezione** «I derivati» (dal PDF).
- **Nome della materia**: il PDF dice «Scienze e cultura dell’alimentazione», la master e i compiti «Scienza e cultura dell’alimentazione» (usato).
- **Spiegone** (Parte 2): ripasso con voce Kore di uova e latte con le immagini; non ripete le mappe (sono nella Parte 1).
- Non c’è la scheda «ora torniamo dalla professoressa»: i testi voci inviati non ne hanno; il ritorno è marcato da dissolvenza e `trans.wav`.
- **Numeri di pagina**: le schede Kore bianche riprendono il numero dell’ultima pagina della docente; i riquadri-immagine in mezzo a una pagina hanno il numero della pagina che interrompono.

## Anomalie nel materiale della docente (riportate come le dice lei)
- «sterilizzazione classica» **almeno 12 minuti** nel PDF contro **circa 20 minuti** nella lezione (la trascrizione sembra dire circa 18).
- Caseina **77,9%** nel PDF e **78%** nella mappa 2.
- Formaggi grassi **oltre 42%**, semigrassi **20–40%**.
- Mappa 2 raggruppa «Sterilizzazione / UHT → 120–150°C».
- Altre formulazioni dubbie: «è che questi fermenti», «durante la stalla», «ioni di zolfo/ferro», «latte desodato (privo di sodio)», punti elenco doppi «potere coagulante/colorante» (uniti).

## Refusi nel materiale della docente (corretti SOLO nelle nostre slide/mappe/compiti)
valori nutrizionale → nutrizionali; poichè → poiché; perchè → perché; «lr impurità» → «le impurità»; «Altri derivate» → «derivati»; «un’uovo» → «un uovo» (compiti); VARIETA → VARIETÀ (mappa 3).

## Tagli del docente proposti (decide Sara)
Fine di ogni pezzo (minuto sul video originale, ultime parole, frase finita sì/no):

| Pezzo | Inizio (min:s) | Fine (min:s) | Ultime parole | Frase finita |
|---|---|---|---|---|
| INTRO | 0:01 | 0:51 | …essere per esempio la vidina all'interno delle uova. | sì |
| U1 | 0:52 | 18:38 | …il pH sarà sempre più elevato. | sì |
| U2 | 18:40 | 22:12 | …rende l'alimento appunto più pesante per la digestione. | sì |
| U3 | 22:15 | 30:17 | …che possono presentarsi appunto da individuo ad individuo. | sì |
| L1 | 30:18 | 41:03 | …il latte uniforme, bianco e soprattutto maggiormente digeribile. | sì |
| L2 | 41:04 | 46:53 | …che dovrebbe essere alla struttura normale del latte. | sì |
| L3 | 46:57 | 51:02 | …per essere utile all'alimentazione dei bambini dell'TAN. | sì |
| Y | 51:03 | 55:42 | …deve essere effettuata da almeno 125 ml una. | sì |
| F1 | 55:43 | 57:36 | …la formatura, la salatura e infine la maturazione. | sì |
| F2 | 57:37 | 65:10 | …il consumo settimanale compreso tra 5 e 6. | sì |

- Il segmento «In ogni caso…» (L, minuto 46:53–46:57 dell’originale) è stato **tolto come riempitivo**; nessun altro taglio di parole. Tutte le parole restanti sono intatte.
- Nessun taglio a metà frase: i pezzi cominciano e finiscono su frase intera (confermato sulla trascrizione); i tagli cadono nelle pause (−0,15 s prima della frase che segue).
- **Pause oltre 1,2 s accorciate a 0,6 s** (solo tra due frasi), 48 punti:

| Blocco | Minuto originale | Pausa originale (s) | Portata a (s) |
|---|---|---|---|
| U1 | 3:12 | 1.4 | 0,6 |
| U1 | 3:45 | 1.3 | 0,6 |
| U1 | 5:44 | 1.3 | 0,6 |
| U1 | 7:29 | 2.5 | 0,6 |
| U1 | 8:18 | 1.6 | 0,6 |
| U1 | 9:30 | 1.6 | 0,6 |
| U1 | 11:06 | 1.3 | 0,6 |
| U1 | 12:01 | 1.6 | 0,6 |
| U1 | 13:33 | 1.3 | 0,6 |
| U1 | 15:52 | 1.7 | 0,6 |
| U2 | 20:53 | 1.7 | 0,6 |
| U3 | 22:52 | 1.7 | 0,6 |
| U3 | 23:47 | 1.6 | 0,6 |
| U3 | 26:14 | 1.3 | 0,6 |
| U3 | 27:18 | 1.3 | 0,6 |
| U3 | 27:57 | 1.2 | 0,6 |
| U3 | 28:22 | 1.4 | 0,6 |
| U3 | 28:59 | 1.4 | 0,6 |
| U3 | 29:07 | 1.7 | 0,6 |
| U3 | 29:45 | 1.6 | 0,6 |
| L1 | 30:59 | 2.2 | 0,6 |
| L1 | 31:44 | 1.9 | 0,6 |
| L1 | 32:23 | 1.6 | 0,6 |
| L1 | 32:50 | 1.3 | 0,6 |
| L1 | 33:12 | 1.7 | 0,6 |
| L1 | 35:00 | 1.3 | 0,6 |
| L1 | 37:08 | 1.6 | 0,6 |
| L1 | 37:50 | 1.8 | 0,6 |
| L1 | 38:22 | 1.3 | 0,6 |
| L1 | 39:40 | 1.4 | 0,6 |
| L2 | 43:03 | 2.2 | 0,6 |
| L2 | 45:21 | 1.4 | 0,6 |
| L2 | 46:24 | 1.9 | 0,6 |
| L3 | 50:16 | 1.5 | 0,6 |
| Y | 52:05 | 1.8 | 0,6 |
| Y | 53:59 | 1.7 | 0,6 |
| Y | 54:14 | 1.6 | 0,6 |
| Y | 54:16 | 2.8 | 0,6 |
| Y | 55:20 | 1.4 | 0,6 |
| F1 | 56:13 | 1.8 | 0,6 |
| F2 | 58:41 | 1.3 | 0,6 |
| F2 | 59:59 | 1.7 | 0,6 |
| F2 | 62:45 | 2.0 | 0,6 |
| F2 | 63:23 | 1.3 | 0,6 |
| F2 | 63:36 | 1.5 | 0,6 |
| F2 | 63:43 | 1.2 | 0,6 |
| F2 | 63:46 | 1.6 | 0,6 |
| F2 | 64:08 | 1.9 | 0,6 |

## Card non lette dalla docente (non messe: punteggio d’allineamento < 0,3)
- (8:24) Infine, circa il 65% dei lipidi sono composti da acidi grassi insaturi, che contribuiscono a bilanciare l'apporto di grassi saturi.
- (20:58) Una leggera cottura può essere utile dal punto di vista nutrizionale poiché ci permette di inattivare l'avidina (sostanza antinutrizionale); inoltre il calore favorisce l’assimilazione delle proteine da parte del nostro organismo.
- (28:17) Queste proprietà dipendono dalla natura chimica delle proteine dell'albume e dei lipidi del tuorlo:
- (30:02) Queste caratteristiche, quindi, rendono l'uovo un prodotto unico, capace di agire contemporaneamente come nutriente d'eccellenza e come pilastro tecnico per innumerevoli preparazioni alimentari.
- (36:38) Il resto della frazione proteica è composto dalle sieroproteine, in particolare la lattoalbumina (9,9%) e la lattoglobulina (3,4%).
- (36:38) I lipidi sono compresi mediamente al 3,5%, anche se questo valore può variare dal 3,3% al 6,3% a seconda di fattori come razza e alimentazione dell'animale.
- (63:41) Entrambi questi prodotti sono esempi di coagulazione acida (o acido-termica), a differenza della maggior parte dei formaggi che sfrutta la coagulazione presamica tramite il caglio.

## Schemi vettoriali (cartamodelli/schemi, §8)
Tre schemi ridisegnati (codice sul guscio, prova della soluzione salina, derivati del latte). Controllo fatto da un **agente separato** a 3–4× sul confronto con gli originali (img piccole: 501×294, 358×186, 644×442):
- Primo giro: difetti in tutti e tre gli schemi, di cui 5 bloccanti (frecce del codice spostate di una casella; uova nei bicchieri; freccia del latte intero → formaggio diagonale e sopra una scritta). **Tutti corretti** e rifatti; i residui sono lievi: etichette in blu grassetto (palette BES) invece del nero, uovo vettoriale invece della foto, bicchieri e frecce con forme semplificate. Nello schema del latte le scritte delle frecce verticali sono ruotate come nell’originale ma piccole (22 px): sullo schermo risultano sotto i 30 px.
- **Il secondo controllo dello stesso agente non è stato rifatto**: il controllo «al millesimo» sui disegni corretti **non è arrivato in fondo** → non scrivo OK. Le scritte dei tre schemi sono identiche (verificato dall’agente nel primo giro).
- Le due foto delle uova all’occhio (fresco/freschissimo; invecchiato/alterato) sono ingrandite 3× dall’originale (357×132, piccole): migliorate con ingrandimento di qualità e nitidezza, restano morbide.

## Voci Kore
- 21 voci, tutte arrivate; trascritte e confrontate con il testo: somiglianza 0,85–1,00 con errori solo del riconoscimento (sigle, nomi latini). Bordi finali 0,0. Nel montaggio dissolvenze 30–40 ms.
- **Non ascoltate** da me: pronuncia di Streptococcus thermophilus, Lactobacillus bulgaricus, DOP/STG, UHT/HTST, Mesopotamia → la master controlla all’ascolto. La trascrizione di M4_FORMAGGI («DioP», «Mascher… Scarpone») e di P2 mostra ambiguità del riconoscitore: da riascoltare.
- COMPITI: letti dalla voce Kore con le parole esatte del docente, tutti i compiti in una sola voce; ultima riga «Svolgi i compiti qui sotto…».

## Docente: audio, sync, card
- Pulizia: passa-alto 70 Hz, riduzione leggera del rumore, −16 LUFS (limite di picco con limitatore). Timbro (rapporto acuti >4 kHz / tutto >100 Hz): originale −20,0 / −15,4 / −18,1 dB, finale −20,9 / −16,5 / −19,3 dB su 3 tratti da 40 s: nei limiti −9…−20 tranne il primo tratto (−20,9, di 0,9 dB sotto; l’originale è già a −20,0). Misura su soli 3 punti.
- Sincronia: il video e l’audio del docente sono presi con lo stesso filtro `select/aselect` dalla stessa sorgente: nessuno scarto per costruzione. **Non misurata** al fotogramma con un test indipendente.
- Card: onset della card agganciato alla trascrizione (±1 s, allineamento automatico). **I 10 punti di controllo della trascrizione non sono stati fatti.** Alcuni stati card restano 60–88 s (non bloccante).
- Webcam della docente a 124 px (circa 2× il tondino originale), ritaglio dall’originale 852×480 (piccola): nitida ma morbida.

## File in consegna
- Video (a pezzi da 90 MB con sha256), `.vtt` (docente: trascrizione automatica con correzione dei termini noti; voci Kore: dal testo; non rivisti a mano), `timeline_Parte*.json`, `scheda_pubblicazione_Parte*.json` (durata misurata sul video finale).
- `quiz_argomenti.json`, `verifica.json`, `compiti.json`.
- Dispensa A4 orizzontale (copertina con solo materia e titolo, strato di testo invisibile) e PDF delle mappe (copertina con «MAPPE»). Pagine delle schede blu = fotogramma del video (ripasso, titolo, quiz); riquadri-immagine inclusi.
- `foglio_fotogrammi_*.jpg` e `controllo_rapido_*.json` per ogni Parte.

## Cosa NON è stato verificato
Pronuncia delle voci all’ascolto; sincronia labiale con misura indipendente; 10 punti card/trascrizione; secondo controllo «al millesimo» degli schemi corretti; leggibilità reale dei sottotitoli sul video; dispensa pagina per pagina (generata dagli stessi fotogrammi del video).

## Controllo separato §11 (agente leggero, sui fogli e sui json)
Esito: nessun difetto bloccante certo. Non bloccanti segnalati:
- Parte 2, 19:50: il fondo grigio sul foglio è la dissolvenza di 0,4 s a fine mappa (mappa su fondo bianco): non è il modello vecchio.
- Sottotitoli con 3 righe: corretti dopo il controllo (ora al massimo 2 righe da 42 caratteri; 937 cue in Parte 1, 405 in Parte 2).
- Lo spiegone della Parte 2 mostra «Pagina 1» (ripartiva dalla numerazione delle schede Kore), poi si passa a pagine 63+: da uniformare nella dispensa.
- Parte 1, 18:14: la foto delle quattro uova tocca il titolo (immagine del docente, slide immagine).
- Il testo interno delle mappe resta a 30 px (M1, M2, M4): vedi sopra.
Non verificato dall’agente: copertina e sigla 0–25 s, sigla finale con avviso dei diritti, schede titolo/quiz, quiz da 5 domande, voce Kore senza nome del docente.
