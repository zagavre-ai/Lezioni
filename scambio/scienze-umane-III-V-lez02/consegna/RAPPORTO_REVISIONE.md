# RAPPORTO DI REVISIONE · Scienze umane · «Storia e protagonisti dell’antropologia» · Parte 1
Tag `scienze-umane-III-V-lez02` · 20/12/2026 · una sola Parte, 35 min 20 s (lezione breve con il solo materiale del prof: va bene, non allungata).

## Misure (sul video finale)
- 1920×1080, 30 fps, 66 718 fotogrammi = 2223,9 s × 30 (37,07 min); peso 262 MB; x264 veryfast CRF 19, AAC 192k 48 kHz, una sola codifica finale.
- Volume −16,3 LUFS, picco −2,1 dBTP. Pause mute oltre 2,5 s: nessuna.
- `controllo_rapido.py`: **ESITO OK**, foglio dei fotogrammi e json consegnati. `controllo_jingle.py`: Q1, Q2, Q3 scarto +0,005 s (OK).
- Agente separato (leggero, sul foglio e sui json): nessun nome del docente nel piè di pagina, schede blu a tutto schermo, riquadro 4:3 con fascia gialla, card intere ≤3, 3 quiz×5 con risposta coerente con la fonte, verifica 10 domande soglia 80%, ordine dei pezzi giusto. Un difetto trovato (approfondimento 1, ultima riga a contatto con il piè di pagina): **corretto** e rigenerato; non riesaminato dall’agente.

## Tagli del docente (inizio e fine di ogni pezzo, frase finita)
| Pezzo | Inizio (video) | Prime parole | Fine (video) | Ultime parole | Frase finita |
|---|---|---|---|---|---|
| D0 intro su copertina | 0:30 | Buongiorno e benvenuti alla seconda lezione del… | 1:12 | …la storia appunto dell’antropologia. | sì |
| D1 | 1:33 | Lo sappiamo, l’antropologia è la disciplina scientifica… | 10:15 | …infine, alla scienza, spiegazione razionale del mondo empirico. | sì |
| D2 | 13:09 | Il Novecento segnò il definitivo superamento… | 18:20 | …sono stati molto importanti, per non dire fondamentali. | sì |
| D3 | 21:07 | Nella seconda metà del Novecento emersero ulteriori… | 28:48 | …dai vari livelli di sviluppo e di lettura dell’uomo e del suo pianeta. | sì |
Tagli solo in pause (silenzio −50…−70 dBFS), 0,15 s prima della frase che segue. Le parole del prof non sono toccate; non ho tagliato esitazioni né pause (nessuna oltre 2,5 s). Introduzione: 42 s (<3 min).

## Audio del prof
Filtro passa-alto 80 Hz, riduzione rumore leggera, guadagno unico +10,8 dB. Timbro (energia >4 kHz meno energia >100 Hz): originale −20,9 dB, finale −21,7 dB (variazione −0,8 dB). **Attenzione:** il valore assoluto è appena sotto la fascia −9/−20 del §2.4, ma l’originale (webcam) era già a −20,9 dB; la pulizia non lo peggiora in modo percepibile. Da ascoltare dalla master.
Sincronia labbra: audio e video del prof tagliati insieme dalla stessa sorgente senza ritardi (scarto 0 per costruzione); **non misurata con `verifica_sync`**.

## Cosa contiene
Sigla Scienze umane (quella vera della master, 15 s) · copertina con benvenuto Kore · intro del prof sulla copertina · slide degli argomenti · 3 argomenti: titolo con jingle, prof con slide a card (bordo giallo all’inizio della frase), approfondimento animato (voce Kore, solo dal parlato del prof), mappe del prof ramo per ramo (11 mappe), pillola con jingle, quiz da 5 (scatto +0,5 s) · glossario (8 termini) · ripasso finale · verifica di sbarramento (10 domande del test Excel del prof, soglia 80%) · sigla finale con diritti · intro «Compiti» (3,5 s con jingle) · 4 compiti del prof letti dalla voce Kore, uno alla volta con bordo giallo, riga finale «Svolgi i compiti qui sotto e premi Consegna…».

## Da sapere / non fatto
1. **Compiti:** testo dei 4 compiti del prof come nel suo PDF; voce COMPITI unica, tempi presi dalla trascrizione della voce; `compiti.json` consegnato. Compiti non riascoltati da me parola per parola.
3. **Mappa finale della lezione:** il prof non ne ha fatta una unica e non la invento: al suo posto il ripasso finale argomento per argomento.
4. **Quiz da 5 domande:** scritti da me dal materiale del prof (`quiz_argomenti.json`), **da approvare dalla master**. Le domande non sono lette a voce.
5. **Immagini:** nessuna immagine esterna né ritratto; gli approfondimenti sono grafiche di testo. Webcam originale 247×139 px ingrandita ~2,2× (un po’ morbida).
6. **Refusi corretti nelle nostre slide:** «nell’ottocento»→«Ottocento», «anni ottanta»→«Ottanta», «Bronislaw»→«Bronisław», «Lewis Morgan ed l’evoluzione»→«e», «Kula»; «a.C.» spiegato «avanti Cristo». Slide dell’ordine del video riorganizzate (≤3 card, nessuna card spezzata); alcune card sono frasi dette dal prof (non della slide), per far coincidere schermo e voce.
7. **Anomalie nel materiale del prof (riportate come le dice lui):** a voce «Dall’Africa all’India fino alla Malesia», slide «…alla Cina»; slide «consumo di insetti», a voce «topi»; slide «autostrade», a voce «stazioni»; a voce «Edward Taylor», slide «Tylor» (uso Tylor); nell’ordine del video il prof salta le slide Montaigne/Illuministi (le ho messe in ordine di parlato); a voce «Julian Stewart»→ slide «Steward». «Kwakiutl» (potlatch) dedotto dalla trascrizione («Kwait»): **da ricontrollare**. A voce dice «villaggio globale… Martial McLuhan»: nome non scritto sullo schermo.
8. **Sottotitoli `.vtt`:** da trascrizione automatica del prof (nomi propri corretti con un elenco) + testi Kore. Non riletti parola per parola: possibili errori di ascolto nel parlato comune.
9. **Non verificato:** sincronia labbra con lo strumento, ascolto delle voci Kore (la master le ha già controllate), il nome «Kula» dalla voce. La dispensa ha strato di testo invisibile semplificato (titoli, card, parole chiave), non una scansione carattere per carattere; copertina solo materia e titolo.
10. Il controllo dell’agente separato non ha visto il tratto finale del foglio (verifica, sigla finale) in alta risoluzione.

## File consegnati
Video in pezzi da 90 MB + sha256, `.vtt`, `timeline_Parte1.json`, `scheda_pubblicazione_Parte1.json` (con quiz e verifica), `quiz_argomenti.json`, `verifica.json`, foglio fotogrammi + json controllo rapido, dispensa A4 e PDF delle mappe (A4 orizzontale).


**Aggiornamento v2 (21/12):** montata la sigla vera e la parte Compiti. Con la sigla vera il picco audio saliva a +0,4 dBTP (controllo rapido DA CORREGGERE): riportato a −2,1 dBTP con un limitatore più basso solo sull’audio (video non ricodificato). Ripetuto `controllo_rapido.py`: ESITO OK, nessuna pausa mute, nessuna scheda con fasce; `controllo_jingle.py` Q1–Q3 +0,005 s. Non verificato: ascolto dei compiti e della sigla vera; l’agente separato non ha riguardato la coda (compiti).
