# CORREZIONI dopo il controllo finale (28/12/2026, sera)

Sei una chat di **correzione**. Leggi il `CLAUDE.md` del ramo `main`, poi gli esiti del controllo sul ramo `controlli-28-12`, cartella `esiti/` (A.md Mazzotti, B.md e B2.md Caputi moda, C.md e C2.md Caputi alberghiero). Parli con Sara in italiano, con frasi brevi e dandole del tu, ma le domande le fai alla master.

## Regola principale
- **Correggi solo i difetti segnati BLOCCANTE** delle tue lezioni. Le migliorie no, a meno che stiano nella stessa scena che rifai comunque.
- **Mai rifare il montaggio intero** (§12): tocca solo le scene sbagliate. Le parole del docente non si toccano.
- Se un bloccante è «da verificare» o «dubbio», prima verificalo. Se non è vero, scrivilo nel rapporto e non toccare niente.

## Da dove partire
1. Se esiste il ramo `revisione-<tag>`, parti da lì: ultimo `_vN`, timeline, scene, voci.
2. Se il ramo non c'è più (Mazzotti, alcune Chimica), il video da correggere è quello della pagina: `gh-pages`, `videolezioni/<tag>-pN/index.html`, `CFG.vimeo`. Scaricalo alla **qualità più alta, 1080p**, come ha fatto la chat di controllo A. Mai ripartire dal 720p.
3. Il materiale della prof è nelle release della lezione o della materia.

## Come correggere i casi più frequenti
- **Compiti muti o mancanti nel video:**
  - nell'ultima Parte, dopo la sigla finale, va l'intro «Compiti» con il jingle, poi i compiti del docente uno alla volta con il bordo giallo;
  - li legge una voce Kore `COMPITI` con le parole esatte del docente;
  - si chiude con la riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti»;
  - il testo dei compiti sta nella pagina (`CT.ap`), in `videolezioni/compiti_lezioni.json` di `gh-pages`, o nei file del docente.
  - Se le immagini ci sono già e manca solo la voce, aggiungi solo l'audio (remux), senza ricodificare il video.
- **Mappe con pause mute oltre 5 s:** accorcia la pausa a 4 s sulla mappa intera, oppure aggiungi la voce che legge il ramo.
- **Testo troppo piccolo**, per esempio le pagine antologiche come immagine intera:
  - ingrandisci a tutto schermo la parte di testo letta dal docente, oppure dividila in più schermate, con il testo vero ad almeno 30 px;
  - non tagliare le parole del docente.
- **Immagine sbagliata** (un'altra opera o un altro luogo): sostituiscila con quella giusta in alta risoluzione (Wikimedia Commons), con la fonte nel rapporto.
- **Soste della pagina sbagliate o durata diversa:** non toccare la pagina. Scrivi i tempi giusti in `soste_<tag>-pN.json` sul ramo `revisione-<tag>`, nella forma `{"Q1": t, …, "VF": t}`, dove t sono i secondi di inizio della scheda quiz o verifica + 1,8. Verifica ogni tempo con un fotogramma. Le pagine le aggiorna la master.
- **Segnaposto rimasti nel video** (per esempio «acquerello in arrivo»): metti l'immagine vera. Se l'immagine non c'è, scrivi il testo per `immagini.json` e avvisa la master.

## Voci e immagini
Le genera **solo la master**. Scrivi i testi in `testi_voci.json` (o `immagini.json`) sul ramo `voci-<tag>` e avvisa con `python3 kit/tools/stato.py <tag> --serve_master "..." --invia`. Mentre aspetti, vai avanti con le altre lezioni.

## Consegna
- Sul ramo `revisione-<tag>` (crealo se manca):
  - video nuovo `…_vN+1` a pezzi da 90 MB, con sha256 dei pezzi;
  - `timeline_ParteN_vN+1.json` e `scheda_pubblicazione_ParteN_vN+1.json` rigenerati sul video finale;
  - `compiti.json`;
  - `RAPPORTO_REVISIONE.md`, con la sezione «Correzioni 28/12»: difetto per difetto, cosa hai fatto, cosa no.
- Prima `controllo_rapido.py`, che deve dare ESITO OK, poi il controllo di un agente separato leggero.
- Codifica: x264 veryfast, CRF 19, AAC 192k. Ricodifica solo le Parti toccate.
- Commit senza firma, a nome di Sara. Mai video sul ramo `main`.

Lavora in primo piano, con più agenti in parallelo (un agente per lezione). Scadenza: **domani 29/12 alle 10**. Se non ce la fai, scrivilo subito alla master.

## Aggiunta 28/12, 21:30: immagini deformate (BLOCCANTE)
In Economia 5 la copertina ad acquerello (`IMG_COPERTINA.png`, 1376×768) nel video è **schiacciata**: è stata stirata dentro un riquadro quasi quadrato (circa 800×860) senza mantenere le proporzioni, e la figura risulta magra e allungata.
- **Regola:** ogni immagine mantiene le proporzioni originali (*contain*, mai *stretch*). Se il riquadro ha un'altra forma, l'immagine si centra con un margine bianco, oppure si cambia la forma del riquadro. Mai tagliarla.
- **Controllo:** confronta il rapporto larghezza/altezza dell'immagine nel video con il file originale (`scambio/<tag>/img/*.png` sul ramo `voci-<tag>`). Uno scarto oltre il 3% è difetto bloccante.
- **Correzione:** rifai solo le scene con le immagini deformate.
