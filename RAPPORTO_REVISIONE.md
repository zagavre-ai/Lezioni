# Rapporto di revisione · Letteratura V · Lezione 7 · Parte 1

File nuovo: **Letteratura_Lez7_Parte1_1080p_v2.mp4** (28/12/2026, circa 19:00 ora italiana), 3 pezzi da 90 MB (`.part00–02`, sha256 in `SHA256.txt`; unire con `cat`). Durata 3072,64 s (prima 3082,58 s), 92178 fotogrammi = durata × 30, 210 MB.
Base: Vimeo 1252936537, rendition 1080p (mai 720p). Il tratto 0–3006,07 s è copiato senza ricodificare; solo gli ultimi ~66 s (da 50:06) sono ricodificati (x264 veryfast CRF 19, AAC 192k, 48 kHz).

## Correzioni 28/12
**1. [BLOCCANTE] 50:09–51:22 · compiti muti (73 s senza voce) → FATTO**
- Voce `COMPITI.wav` (Kore, già sul ramo `voci-letteratura-V-lez07`, 58,75 s, −16,3 LUFS) tagliata in 5 pezzi nelle sue pause (compito 1, 2, 3, 4, riga «Svolgi i compiti…»), ognuno con dissolvenza di 30 ms, e messa sul tratto dei compiti.
- Ogni compito parte quando il bordo giallo passa su di lui (+0,3/0,5 s): compito 2 a 50:19,8, compito 3 a 50:33,8, compito 4 a 50:49,2, «Consegna» a 51:19,4 (tempi verificati sui fotogrammi). Il fermo-card del compito 1 è stato accorciato (tagli su schermata statica, nessun taglio sul docente); i compiti 3 e 4 sono stati allungati di 1,4 s e 3,5 s ripetendo tratti fermi della stessa card, perché la voce era più lunga delle card originali.
- Pause mute nel tratto: massimo 2,39 s (soglia 2,5 s). Il video finisce 1 s dopo la voce.
- Testo della voce confrontato con `CT.ap` della pagina: **uguale parola per parola** (4 compiti, più le etichette «Compito uno…» e la riga «Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti»). Nessun nome del docente.
- NON VERIFICATO: la trascrizione automatica della voce (qui non c'è un programma di trascrizione). Mi fido del confronto dei testi e dell'esito della master (`vox/ESITI.txt`: «COMPITI OK»). Ascolto a orecchio non fatto.

**2. [MIGLIORIA, non toccata] sigla finale con avviso diritti / intro «Compiti»** — l'intro «Compiti» con il jingle c'è già (50:03–50:09), non toccata. La sigla finale con avviso diritti resta come prima.
**3. [MIGLIORIA, non toccata] schede bianche con una sola card; contatori «(1/3)».**
**4. [MIGLIORIA, non toccata] copertina in maiuscolo.** Il controllo rapido riconosce 6 parole su 7 (OCR del maiuscolo con apostrofi), segnalazione non bloccante.

## Controllo rapido
`controllo_rapido_Letteratura_Lez7_Parte1_1080p_v2.json`: **ESITO OK** (arrivato in fondo): 1920×1080 30 fps, −16,1 LUFS, picco −1,2 dBTP, nessuna pausa muta oltre 2,5 s, nessun nome del docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 3 min. Foglio dei fotogrammi guardato: tratto finale con compiti in blu scuro e bordo giallo.

## File di consegna
- `timeline_Parte1_v2.json`, `scheda_pubblicazione_Parte1_v2.json` (durata misurata sul video nuovo): la timeline originale non c'era più, l'ho **ricostruita dalla pagina** (CFG.tappe/stops). Tutti gli inizi di argomento, quiz e verifica sono prima del tratto toccato: **invariati**, quindi nessun `soste_…json` necessario (Q1 582,43; Q2 1146,87; Q3 2219,5; Q4 2803,5; VF 2997,6). Voce `COMPITI` non è nella timeline: tempi nel rapporto.
- `compiti.json` con i 4 compiti (da `CT.ap`).
- La durata del video cala di 9,9 s: la pagina ha `CFG.dur` 3082.67; **la master deve aggiornarla a 3072.64** quando mette il video nuovo su Vimeo.

## Non fatto / non verificato
- Nessuna delle migliorie. Non verificati (come nel controllo A): tagli a metà frase del docente (non toccati: il tratto ricodificato inizia a 50:06 sulla scheda «Compiti», dopo il docente), sincrono, timbro, pronunce Kore.
- Controllo di un agente separato: non fatto.
