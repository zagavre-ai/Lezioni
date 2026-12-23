# Rapporto di revisione · Scienza e cultura dell'alimentazione · «Grassi e oli» (Parte 1, unica)

Tag `alb-alimentazione-III-IV-lez07`. Docente: Prof.ssa Piera Caputi. Modello: Gonna (prof nel tondo ripulito, fascia gialla, card intere, schede blu, mappe BES ramo per ramo).

## Misure sul video finale
| Voce | Valore |
|---|---|
| File | `Scienza_e_cultura_dell_alimentazione_Lez7_Parte1_1080p.mp4` (5 pezzi da 90 MB + sha256) |
| Formato | 1920×1080, 30 fps, x264 veryfast CRF 19, AAC 192k 48 kHz |
| Durata | 67,79 min (4067,1 s) |
| Peso | 389,4 MB (371 MiB), sotto i 400 |
| Volume | −16,7 LUFS, picco −1,2 dBTP |
| Pause mute oltre 2,5 s | nessuna (controllo rapido) |
| Controllo rapido | **ESITO OK** (foglio dei fotogrammi e json consegnati) |
| Jingle dei quiz | scarto da −0,004 a +0,015 s (5 quiz) |
| Fotogrammi | 122008 = 4067,07 s × 30 (la traccia audio supera il video di 0,06 s) |

Struttura (47 pezzi): sigla · copertina · introduzione della prof · 5 argomenti (titolo con jingle, prof con slide, approfondimento animato, mappa, pillola, quiz da 5 domande) · glossario · ripasso finale · mappa finale · verifica di sbarramento · sigla finale con avviso diritti · intro «Compiti» · compiti letti dalla voce Kore.
Pagine numerate: da 2 a 134. Piè di pagina: solo materia e «Pagina N».

## Cose da decidere (master)
1. **Parte unica di 67,8 min**: oltre i circa 65. Non ho diviso perché la seconda Parte richiede lo «spiegone» con voce Kore, che non c'è. Se si divide, serve un testo/voce in più.
2. **Codifica**: per stare sotto i 400 MB ho aggiunto `-tune animation` (sempre x264 veryfast CRF 19) alle schede blu, mappe e inserti; i pezzi della prof sono senza tune. Senza, il file pesava 433 MB.
3. **Nome della materia**: nelle slide della prof è «Scienze e cultura dell'alimentazione»; nei compiti, nella sigla e nell'avvio è «Scienza e cultura dell'alimentazione». Ho usato **«Scienza e cultura dell'alimentazione»**.
4. **Titolo in `scheda_pubblicazione_Parte1.json`** contiene «Lezione 7», come chiede il controllo dell'ispettore. Nel video e nei PDF non c'è nessun numero di lezione.
5. **Quiz**: le 25 domande di `quiz_argomenti.json` le ho scritte io dal materiale della prof: vanno approvate dalla master. `verifica_finale.json` ha le 9 domande dell'Excel (qui con 5 risposte sbagliate invece di 3).
6. **Timbro della voce**: rapporto tra acuti (>4 kHz) e tutto sopra 100 Hz: originale −5,7 dB, pulito −6,6 dB (misura su 2 minuti a 5:00). La pulizia sposta il timbro di soli 0,9 dB; il valore assoluto è fuori dalla fascia −9/−20 perché la registrazione originale è già più brillante. Non ho altro modo di confrontare: se la regola va letta diversamente, dirlo.

## Tagli della prof (per ogni pezzo: fine e frase)
Tabella in `tabella_tagli.md` (minuto nel video, ultime parole, frase finita). Tutti i pezzi finiscono su frase intera, controllati sulla trascrizione automatica. I tagli sono nelle pause, la coda ha 0,35 s e la dissolvenza è nel silenzio.
Pause della prof oltre 1,2 s portate a 0,6 s (26 pause, circa 22 s tolti). Gli intercalari («ehm») non sono stati tolti. **Proposte di taglio: nessuna.**

## Refusi corretti nelle nostre slide e anomalie del materiale
Corretti nelle nostre slide e mappe: «morcia» → morchia; «arachido» → arachico. Refusi del PDF della prof non riportati: «margherina», «55%9», «VAlle d'Aosta». Termini sentiti male dal riconoscimento corretti a mano (circa 250 card).
Riportati **come li dice la prof**, senza correggere (la master li porta a Sara):
- acidità dell'olio lampante: a voce «pari e superiore al 2%», PDF «superiore al 2%» (in slide «superiore al 2%»);
- vitamine del burro: a voce «A, D e K», PDF A, D, E, K;
- fusione del lardo: a voce 35–45 °C, PDF 38–45 °C;
- panna centrifuga: a voce «si abbassa dello 0,05%», PDF «allo 0,05%»;
- panna spray «>48%» ma «80% di panna intera»;
- punto di fumo dell'olio di arachide 180 °C (e nell'Excel «alto contenuto di acido oleico»);
- Excel: domanda 9 con due risposte sbagliate uguali (10%), tolto il doppione; domanda 6 «Olio di cacao» tra le risposte sbagliate (si dice burro di cacao); in tutto 9 domande;
- compito 5: «clicca su pastorizzazione, maturazione, zangolatura e lavaggio» letto e scritto come lo dice la prof.

## Voci Kore e immagini (dalla master)
25 voci. Somiglianza con il testo tra 0,913 (RIPASSO_FINALE) e 1,0, bordi finali 0,0. Ho letto le trascrizioni: le differenze sono errori del riconoscimento (es. «sanse», «gras»), non parole cambiate. **Non ho ascoltato le voci**: pronuncia di «deep frying» e dei nomi scientifici **non verificata**. Compiti e pillole confrontati sulle trascrizioni: tornano.
Acquerelli 1376×768: copertina, drupa, bottiglie, semi, frittura, burro. `IMG_SEMI` ha un bordo di tavolo di legno attorno al foglio (soggetti interi, non tagliati).

## Mappe
Le 5 mappe della prof, stesse parole e struttura (confrontate a vista), ridisegnate in vettoriale: colori BES con legenda, testo 34 px, costruite ramo per ramo con la voce, riquadro acceso in giallo; la mappa intera resta ferma circa 3,7 s. Aggiunte mie, dichiarate: espansione delle sigle («kcal/g» → chilocalorie al grammo, «AGE», «EVO») e il titolo scritto con maiuscole normali. Il titolo della mappa 1 è quello della prof.

## Dispensa e PDF delle mappe
`Dispensa_Grassi_e_oli.pdf`: 168 pagine A4 orizzontale, fotogrammi 1920×1080 del video (stessa grafica e ordine) con strato di testo invisibile. Copertina con solo materia e titolo. Le slide sono immagini, non vettoriali.
`Mappe_Grassi_e_oli.pdf`: copertina con «MAPPE», materia e titolo, poi 5 mappe **vettoriali** con testo selezionabile.

## Sottotitoli
`.vtt` (1151 blocchi, nessuno oltre 7 s) costruito sul video finale con i tempi del montaggio e i testi corretti delle card e delle voci. Non è una nuova trascrizione automatica del video finale.

## Non verificato / limiti
- Sincronia labbra e voce: audio e tondo sono tagliati dalla stessa linea temporale agli stessi fotogrammi, quindi scarto zero per costruzione; **non misurato** con uno strumento.
- Nome della prof mai detto né scritto nelle animazioni: controllato sui testi, non ascoltando.
- Non ho controllato fotogramma per fotogramma: ho guardato il foglio dei 24 fotogrammi e alcune scene.
- Consegna oltre le 2 ore e mezza: ho aspettato le voci dalla sera al mattino (concordato con la master).

## Controllo dell'agente separato (leggero, sui file della consegna)
Trovati: (1) `titolo` della scheda di pubblicazione con «Lezione 7»: lasciato per richiesta dell'ispettore, da confermare; (2) sottotitoli con 152 blocchi oltre 8 s: **corretti** (ora nessuno oltre 7 s); (3) a 46:36 sul foglio le «Parole chiave» sono vuote e la card sbiadita: è una dissolvenza di fine slide, residuo da guardare. Tutto il resto controllato OK: quiz, verifica, compiti, dispensa (168 pagine A4, niente nome del docente né numero di lezione), mappe, timeline, sha256. Non verificati dall'agente: sigla, copertina, quiz singoli, verifica e sigla finale (non sul foglio).
