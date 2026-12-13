# RAPPORTO v2 (14/12): correzioni dopo il controllo della master del 13/12 17:33
Corretti SOLO i punti elencati; il resto è invariato rispetto alla prima consegna (sotto).
1. **Schermate della prof vuote:** la prima card di ogni pezzo è ora visibile fin dal primo fotogramma (attenuata finché la prof non comincia la frase, poi bordo giallo). Verificato sui minuti segnalati (T1b, T2a, T3a: card presente a +1–2 s).
2. **Mappe:** ogni mappa mostra fin dall'inizio lo scheletro tenue dei riquadri (senza testo) e le frecce; poi i riquadri si riempiono ramo per ramo con la voce, il riquadro acceso in giallo finché la voce parla, e alla fine la mappa intera ferma 4 s (prima il giallo restava acceso sull'ultimo riquadro). Layout rifatto per le mappe 1, 3 e 4 (riquadri sovrapposti).
3. **Ripassi e quiz:** il ripasso mostra subito tutte le righe (4–6), attenuate, che si accendono con la voce (testo ridotto a 30–44 px per farle stare tutte, mai sotto 30). La scheda quiz e la verifica mostrano «5 domande · per continuare serve almeno l’80%» (verifica: «Test finale · per continuare serve almeno l’80%»).
4. **«Lo sapevi?»/approfondimenti:** la prima card è visibile subito e le due card successive sono già in vista, attenuate. La prima frase della voce Kore è proprio «Lo sapevi?» (testo della master): il testo seguente compare con la voce.
5. **Parte 2:** era già sul ramo `revisione-moda-chimica-III-IV-lez10` (cartella senza _v2: `Chimica_Lez10_Parte2_1080p.mp4.parte_00` + sha256, vtt, timeline, scheda, foglio, json). Probabilmente era stato guardato il ramo `consegna-moda-chimica-III-IV-lez10`, che è la versione vecchia. La v2 ha entrambe le Parti nella cartella `revisione-moda-chimica-III-IV-lez10_v2`.
Controllo rapido v2: Parte 1 ESITO OK, Parte 2 ESITO OK (LUFS −16,3; picco −2,1/−2,2 dBTP; nessuna pausa mute; nessuna schermata ferma oltre 3 min). Durate 49,5 e 26,8 min. Dispensa e PDF mappe rifatti (copertina e piè di pagina invariati).
Non verificato in v2: ascolto delle voci, sincronia labbra, controllo separato (non ripetuto: modifiche solo grafiche).

---
# RAPPORTO prima consegna
# RAPPORTO DI REVISIONE · Chimica applicata e nobilitazione dei materiali per i prodotti della moda · «Ausiliari» (Prof.ssa Caputi)
Tag: `moda-chimica-III-IV-lez10` · 2 Parti · modello «Gonna» · voci Kore e acquerelli della master del 12–13/12.

## 1. Misure sui video finali (una sola codifica x264 veryfast CRF 19, AAC 192k 48 kHz, 1920×1080, 30 fps)
| | Parte 1 | Parte 2 |
|---|---|---|
| Durata | 49,5 min | 26,8 min |
| Peso | 149 MB (2 pezzi da 90 MB) | 88 MB (1 pezzo) |
| Volume | −16,3 LUFS | −16,3 LUFS |
| Picco vero | −2,1 dBTP | −2,2 dBTP |
| Pause mute oltre 2,5 s | nessuna | nessuna |
| `controllo_rapido.py` | **ESITO OK** | **ESITO OK** |
| Timbro (acuti >4 kHz meno >100 Hz), sul video intero | −11,1 dB | −11,4 dB |
Il timbro sull'originale della prof era −9,6 dB (dentro −9…−20). Il picco vero è stato portato a ≤ −1 dBTP con un secondo passaggio solo sull'audio (il video non è ricodificato).
Scatto del jingle `quiz.wav` rispetto a inizio scheda + 0,5 s: quiz1 +0,026 s, quiz2 +0,019, quiz3 +0,016, quiz4 +0,039, quiz5 +0,036, verifica +0,025 (misurato per correlazione; non è 0,0 esatto ma entro 0,04 s: la costruzione è sample-accurate, lo scarto viene dall'arrotondamento della timeline).
Totale della lezione 76 min: si divide in due Parti alla fine di un argomento (dopo l'argomento 3). La Parte 1 dura 49,5 min (mezzo minuto sotto i 50) e la Parte 2 26,8 min: la lezione ha solo il materiale della prof e non si allunga (regola §3.6).

## 2. Struttura
- **Parte 1:** sigla 15 s · copertina «Ausiliari» con voce di benvenuto · introduzione della prof sopra la copertina (58 s, sotto i 3 min) · argomenti 1–3, ciascuno con titolo+jingle, prof con slide, approfondimento animato Kore a metà argomento, mappa ramo per ramo, pillola di ripasso (jingle), quiz da 5 domande · sigla finale.
- **Parte 2:** sigla · spiegone Kore della Parte 1 (84 s, con le mappe) · argomenti 4–5 (approfondimenti, mappe, pillole, quiz) · glossario animato (9 termini) · ripasso finale · mappa finale · verifica di sbarramento (test xlsx della prof, soglia 80%) · sigla finale con avviso dei diritti · intro «Compiti» (3,5 s, jingle) · compiti letti da Kore.
- Transizioni: `trans.wav` e dissolvenza a ogni cambio di pezzo. Nessun riquadro/tondo della prof nell'introduzione animata (spiegone, glossario, compiti, titoli).
- Pagine numerate in tutto il filmato (Pagina 1…76); piè di pagina = materia + «Pagina N», senza nome del docente. Il nome compare solo nella fascia gialla.

## 3. Tagli dei pezzi della prof: tabella di fine pezzo
Tagli solo nelle pause (0,15 s prima della frase che segue), dissolvenze solo nel silenzio. Tolte solo le pause oltre 1,2 s (portate a 0,6 s) tra due frasi. I minuti sono nel video originale della prof (3582 s).
| Pezzo | Dal… al… | Inizio | Ultime 8 parole | Frase finita |
|---|---|---|---|---|
| INTRO | 0.0→1.0 min (tempo originale) | Nelle diverse lezioni abbiamo più volte … | …quindi con quelli che sono gli addensanti artificiali. | sì |
| T1a | 1.0→15.6 min (tempo originale) | Le denzanti artificiali sono eteri che … | …polari come gli ossidrili carbonili e così via. | sì |
| T1b | 15.7→21.9 min (tempo originale) | Le sostanze antisporco, ovviamente lo dice … | …quale abbiamo già parlato, quindi queste sostanze antisettiche. | sì |
| T2a | 22.0→27.1 min (tempo originale) | Gli oleanti tessili, invece sono delle … | …sul tessuto che viene rifinito utilizzando il fular. | sì |
| T2b | 27.1→27.6 min (tempo originale) | Questo è un apparecchio che possiede … | …formazione del tessile | sì |
| T3a | 27.7→29.5 min (tempo originale) | Arriviamo quindi ai nostri detergenti. I … | …origine possiamo distinguere detargenti naturali e detergenti sintetici. | sì |
| T3b | 29.5→42.1 min (tempo originale) | I detergenti sintetici in realtà possono … | …la vita degli organismi che ci vivono sopra. | sì |
| T4 | 42.1→51.1 min (tempo originale) | Arriviamo quindi al candeggiante. Il candeggiante … | …poi viene a sovrapporsi alla gialla, annullandola definitivamente. | sì |
| T5a | 51.1→54.2 min (tempo originale) | I saggi analitici invece vengono utilizzati … | …rispetto all'inizio del test. | sì |
| T5b | 54.3→59.7 min (tempo originale) | Dellaisi dell'estratto di tetracloruro di carbonio … | …stesso con l'incidenza della luce e così via. | sì |
Nota T2b: la trascrizione automatica non mette il punto dopo «formazione del tessile», ma la frase è finita (segue pausa e poi «Arriviamo quindi ai nostri detergenti»). Il confine candeggio (T3→T4) cade dentro un segmento della trascrizione: ho tagliato alla pausa vera subito dopo «…che ci vivono sopra» e riaperto su «Arriviamo quindi al candeggiante».
Un controllo ancora da fare: il confine non misura la pausa a 0,15 s ma sull'energia; vedi §7.

## 4. Anomalie e refusi nel materiale della prof (da ricontrollare dalla master)
Corretti nelle nostre slide/mappe e quiz (ortografia, accenti, nomi):
- «COONA» → «COONa»; «Mitim» → «Mitin» (nome commerciale, probabile refuso); indici/pedici chimici resi in pedice (H₂O₂, SO₂, Na₂S₂O₄, K₂S₂O₈).
- Mappa 1 del docente: «TECADDENSANTI» (parola unita) → resa «ADDENSANTI».
Non toccati, solo segnalati:
- Il PDF ripete la sezione sugli addensanti due volte (frasi duplicate, usate una volta sola).
- Formula dell'acido oleico nel PDF (CH₃(CH₂)₁₄CH₂COOH) non torna con l'acido oleico: riportata com'è nel testo, non mostrata nelle schede.
- «perborace» (per perborato), «gammesano» nel testo: lasciati come nel PDF dove citati; nelle nostre schede «perborato di sodio».
- La prof non legge il PDF alla lettera: le card sono le frasi del PDF (corrette) accese quando lei dice quel concetto (allineamento a 126 frasi su 163; le altre non vengono dette e non compaiono).
- Per T5b la prof chiude con 155 s di commento senza testo nel PDF: ho aggiunto tre card con le sue frasi trascritte (parole sue, solo ortografia sistemata) per non tenere ferma la schermata.

## 5. Scelte mie, da approvare
- Titolo delle mappe scritto da me come domanda con le parole della prof (le mappe sono 1–5 della prof, ridisegnate in vettoriale, colori BES con legenda). Mappa finale = argomenti della lezione, costruita dai suoi titoli.
- Titolo della lezione «Ausiliari» (dal nome del file della prof).
- Sigle: ABS, AOS, LAS, FR e UV rispiegate ogni volta nelle card e nelle mappe.
- Nome unico del file dei compiti `compiti.json`; nel `scheda_pubblicazione_Parte2.json` ho aggiunto le chiavi `verifica_s` e `compiti_s`.
- Sottotitoli `.vtt`: fatti sul video finale, solo la voce della prof (561 + 248 blocchi); parole corrette con il vocabolario del PDF (`correzioni_sottotitoli.json`). Le voci Kore NON sono sottotitolate.

## 6. Proposte di taglio alla prof (decide Sara)
Nessun taglio proposto: ho tolto solo pause. La prof usa spesso «Um» e riprese; se si volesse stringere la Parte 1 sotto 50 min non serve, è già sotto.

## 7. Cosa NON è stato verificato (o solo in parte)
- Sincronia labbra-voce: non misurata (il tondo e la voce restano nel pezzo originale; nessuno scostamento introdotto dalla costruzione).
- Ascolto a orecchio delle voci Kore: no. Controllo fatto solo sui punteggi di somiglianza della master e, a campione, trascrivendo A2 (numeri «4–5 %» letti correttamente). Non ci sono nomi stranieri/latini nelle voci.
- Pause: la misura dei tagli (0,15 s) è per costruzione, non misurata a campione su tutti.
- Controllo dell'agente separato: fatto in forma leggera su fogli e json (§8). Il foglio del `controllo_rapido` ha 24 fotogrammi per Parte.
- `controllo_finale.py` e `controllo_jingle.py` del vecchio kit puntano a percorsi che non esistono (v5): non usati; sostituiti dal `controllo_rapido.py` (§11 CLAUDE.md) e dalla mia misura del jingle.
- Dettagli ancora visibili da migliorare (non bloccanti): immagini acquerello 1376×768 (copertina un po' piccola, con etichetta «DETERSIVO DELICATO» sul flacone); mappa 1: il riquadro Addensanti arriva vicino al piè di pagina; il riquadro «Macchine» di Apprettatura entra in dissolvenza (normale, costruzione).
- Schermata ferma: l'intervallo massimo tra due card della prof è 83 s (T1a), sotto il limite di 90 s di Caputi; verificato sui tempi delle card, non frame per frame.

## 8. Controllo dell'agente separato (leggero)
Agente separato, che non ha montato: guarda fogli, json, ffprobe e pdftotext. Esito: nessun difetto bloccante. Segnalati e corretti: (a) 155 s di schermata ferma in T5b → aggiunte tre card, ora il massimo è 58 s; (b) pezzo T2b «frase finita no» → falso allarme (§3). Segnalato e non corretto: immagine del microscopio nell'approfondimento 5 (acquerello della master, IMG_A5_analisi; fonte master).

## 9. File della consegna
Video a pezzi da 90 MB con sha256, `.vtt`, `timeline_ParteN.json`, `scheda_pubblicazione_ParteN.json`, `compiti.json`, `Test_Chimica_Lez10.xlsx` (identico a quello della prof), `Quiz_Chimica_Lez10.txt`, `Dispensa_Chimica_Lez10.pdf` (A4 orizzontale, testo invisibile, 77 pagine compresa la copertina), `Mappe_Chimica_Lez10.pdf` (copertina MAPPE + 6 mappe), `foglio_fotogrammi_*.jpg` e `controllo_rapido_*.json`, `tabella_pezzi.json`, `correzioni_sottotitoli.json`.
