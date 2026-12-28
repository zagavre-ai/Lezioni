# Esiti · Controllo finale A · Mazzotti (28/12/2026)

Aggiornato: 28/12 15:01 UTC · lezioni controllate: 11 · PRONTE 0 · MIGLIORIE 9 · BLOCCANTI 2

## Cosa ho verificato e cosa no
**Come ho controllato.** Ogni Parte è stata guardata sul video caricato su Vimeo (quello che vedono gli alunni, `CFG.vimeo` della pagina su `gh-pages`), in versione 720p (non il file 1080p del ramo `revisione`). Quindi il peso del file e i 1080p **non** sono stati misurati; i px delle scritte sono letti dal 720p.

**Verificato su tutte le Parti** (quando manca, lo dice la riga della lezione):
- Pagina: durata del video Vimeo uguale a `CFG.dur` (tolleranza 2 s); presenza delle soste Q/VF; ultima Parte con VF e compiti (`CT.ap`).
- Fotogrammi a `stop.t` e `stop.t + 2` per ogni sosta: scheda quiz/verifica giusta.
- `controllo_rapido.py` (versione del kit, con OCR): volume LUFS, picco, pause mute oltre 2,5 s, nome del docente nel piè di pagina, schede con fasce, schermate identiche oltre 3 min.
- Struttura ricostruita dalle schede scure (OCR del titolo), schede bianche, tratti fermi.
- Foglio di 24 fotogrammi + inizio/coda del video, guardati da un agente: sovrapposizioni, riquadro del docente, fondo bianco, piè di pagina, sigla finale, intro «Compiti».

**NON verificato** (non si vede dai fotogrammi o richiede ore di trascrizione per ogni Parte):
- tagli a metà frase del docente ai punti di giunzione (nessuna trascrizione fatta);
- prime e ultime parole delle voci Kore, nomi stranieri pronunciati bene, nome del docente **detto** dalla voce;
- sincrono labbra e voce; timbro della voce (−9/−20 dB);
- sottotitoli (da istruzione);
- lezioni sul ramo `revisione-<tag>`: non ho confrontato il file del ramo con quello su Vimeo, solo la durata di Vimeo con la pagina;
- le **risposte** dei quiz sono controllate solo sui fotogrammi delle schede quiz alle soste, non su tutto il video;
- mappe «costruite ramo per ramo» solo dove i fotogrammi campione lo mostrano.


---

RIGA: Psicologia · Lez. 1 · Introduzione alle scienze umane · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 44:46-45:41] MIGLIORIA · In coda non c'è la sigla finale con l'avviso dei diritti (la scritta dei diritti compare solo in fondo alla scheda «Verifica finale» a 44:33); dopo la verifica si passa direttamente ai Compiti (4 compiti presenti, riga finale «Svolgi i compiti… Consegna» presente). Intro «Compiti» di ~3,5 s con jingle non distinguibile dai fotogrammi.
- [P1 ~14:00-17:00, ~35:00-37:00] MIGLIORIA (indizio) · struttura.json segna tratti quasi fermi di 56-59 s ripetuti (nessuno oltre 60 s): nessuna card sola oltre 60 s dimostrabile.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2743 s); LUFS −16,0, picco −1,0, nessuna pausa muta oltre 2,5 s, nessun nome docente nel piè di pagina, nessuna scheda con fasce; tutte le 5 soste Q1–Q5 cadono sulla scheda QUIZ dell'argomento giusto, VF sulla scheda «Verifica finale / Verifica di sbarramento»; nessuna risposta mostrata sulle schede; copertina con titolo esatto e senza riquadro del docente nei primi secondi, poi riquadro 4:3 con fascia gialla (nome solo lì); fondo bianco, schede pillola/quiz/glossario/ripasso finale blu scuro a tutto schermo; 3 card al massimo per slide; approfondimenti animati visti per 4 argomenti su 5; 4 pillole; mappa; glossario; ripasso finale; 4 compiti; nessun numero di lezione visibile.
NON VERIFICATO: parole del docente tagliate, sincrono labiale, timbro voce, voci Kore e pronuncia, nome del docente detto dalla voce, bordo giallo a tempo con la trascrizione, costruzione ramo per ramo della mappa, jingle, approfondimento dell'argomento 2 (non campionato dai fotogrammi), sottotitoli.

---

RIGA: Psicologia · Lez. 2 · La psicologia: nascita e sviluppi · Parti: 2 · ESITO: BLOCCANTE
DIFETTI:
- [P2 0:20-1:30] BLOCCANTE · Spiegone d'apertura della Parte 2 («Ripasso della parte precedente»): titolo e sottotitolo si sovrappongono, più titoli di argomenti scritti uno sopra l'altro («Che cos'è la mente», «Le origini…», «…Phineas Gage», «…psicologia scientifica») e il sottotitolo («Platone e Aristotele · Cartesio…») diventa illeggibile. Visibile in tre fotogrammi diversi (0:40, 0:45, 1:30), quindi persistente, non una dissolvenza.
- [P1 7:22, 8:16, 32:49, 40:41, 41:23, 47:58, 48:34, 52:57] MIGLIORIA · 8 pause mute oltre 2,5 s (4,7 s a 7:22, 4,8 s a 40:41, 4,7 s a 47:58; le altre 2,7-2,9 s): cadono sulle mappe (mappa ferma + silenzio) e sulle schede quiz.
- [P2 8:56, 9:42, 15:35, 16:31, 19:36, 20:21, 27:29, 28:13, 31:03, 31:07] MIGLIORIA · 10 pause mute 2,8-4,8 s (mappe e schede quiz; 3,1 s sulla Verifica finale a 31:07).
- [P1 14:26-17:08, 25:00-27:25, 41:40-44:00] MIGLIORIA (indizio) · struttura.json segna tratti quasi fermi di 162, 125, 144 s: probabile una sola card accesa oltre 60 s (a 14:21 resta accesa la terza card di una slide); si conferma solo come schermata con poca variazione.
- [P2 5:12-7:52] MIGLIORIA · Slide «Comportamentismo e cognitivismo»: la stessa card («La mente riceve input dal mondo esterno…») resta accesa da 6:08 a 7:30, tratto fermo di 160 s; una card sola oltre 60 s.
- [P1 7:23, 40:42, 47:59; P2 8:52, 15:36, 19:37, 27:30] MIGLIORIA (lieve) · Mappe: testo dei riquadri a misura giusta (verificato su ingrandimento, ~34-36 px), ma le etichette sulle frecce («che studia», «e coinvolge», «la quale rende possibile») sono molto più piccole (~20 px a 1080p); legenda a 5 colori presente.
- [P2 15:36] MIGLIORIA · Titolo della mappa «Quali sono i principali correnti psicologiche?»: probabile refuso di genere («le principali correnti»).
- [P2 29:20] MIGLIORIA (lieve) · Glossario: testo piccolo e ultima voce «Psicologia dell'emergenza» con la definizione che sfora il riquadro in basso.
- [P2 31:20-32:43] MIGLIORIA · Compiti: testo piccolo (stima ~24 px a 1080p). Sigla finale con avviso dei diritti non presente in coda (dopo i compiti il video finisce); intro «Compiti» di ~3,5 s non distinguibile.
- [P2 3:24, 6:08] MIGLIORIA (lieve) · Parole chiave «H.I.P.» senza spiegazione accanto (la sigla è spiegata nel testo della card solo a 4:46 e nei compiti).
DIFETTI BLOCCANTI: solo spiegone Parte 2 (sovrapposizione testo).
VERIFICATO: durata video = pagina (P1 3180,3 s; P2 1965,5 s); LUFS −16,1 e picco −1,7/−1,9; nessun nome docente nel piè di pagina; nessuna scheda con fasce; P1: 6 soste Q1–Q6 tutte sulla scheda QUIZ giusta, nessuna risposta mostrata, copertina con titolo esatto (docente solo dopo), docente 4:3 con fascia gialla, 6 argomenti con pillola, approfondimenti per 5 argomenti su 6 (visti: parola psicologia, Phineas Gage, hardware/software, primo laboratorio, due scuole), mappe presenti, fondo bianco/blu scuro; P2: spiegone presente, Q7–Q10 e VF sulle schede giuste, approfondimento+pillola+mappa per tutti gli argomenti, glossario, 4 compiti con riga finale «Svolgi i compiti… Consegna»; nessun numero di lezione; max 3 card per slide.
NON VERIFICATO: parole del docente tagliate, sincrono labiale, timbro, voci Kore e pronuncia, nome docente detto, bordo giallo a tempo, costruzione ramo per ramo delle mappe, jingle, sottotitoli, approfondimento dell'argomento 2 della Parte 1 (non campionato).

---

RIGA: Psicologia · Lez. 3 · La percezione: la mente e la realtà · Parti: 1 · ESITO: BLOCCANTE
DIFETTI:
- [P1 3:28-52:05, tutte le slide del docente] BLOCCANTE · Testo delle card minuscolo: stima ~10-14 px a 1080p (verificato con ingrandimento a 3:28: una riga di testo alta pochi pixel, metà schermo vuoto), ben sotto i 30 px e molto più piccolo delle lezioni 1-2; in tutte le slide, ad esempio: 10:25, 19:40, 21:59, 26:37, 35:53, 42:50, 45:09, 52:05), molto più piccolo delle lezioni 1-2 e sotto i 30 px; le card occupano una striscia sottile con metà schermo vuoto. Testo non leggibile a dimensioni normali.
- [P1 49:46, 52:05] BLOCCANTE (stesso difetto) · «Ricapitolando» e ripasso finale con testo delle card illeggibile.
- [P1 8:00-47:48, ogni sosta Q1-Q7 a t+2] MIGLIORIA · Due secondi dopo la sosta il fotogramma mostra una sovrapposizione: la scheda quiz in dissolvenza con una scheda «Pausa del video · Quiz N» e il tasto play, con titoli accavallati («Quiz 1» sotto il titolo). La sosta a t cade sulla scheda quiz giusta; la sovrapposizione dura poco ma i testi si mescolano.
- [P1 54:09-55:32 e fine] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dopo i compiti il video finisce (in coda c'è solo la riga «Svolgi i compiti… Consegna»). Intro «Compiti» (54:24) presente, compiti 4/4 presenti e leggibili.
- [P1 4:33-6:27, 15:11-17:18, 29:30-31:41] MIGLIORIA (indizio) · tratti quasi fermi di 114, 127, 131 s (slide con una sola card accesa e immagine ferma): probabile card sola oltre 60 s.
- [P1, in generale] MIGLIORIA · Nessuna mappa del docente in tutta la lezione (7 argomenti, solo pillole): coerente con la regola «se il docente non ha fatto la mappa non si inventa», ma da confermare con il materiale; la master lo sappia.
DIFETTI BLOCCANTI: testo card illeggibile (slide e ripassi).
VERIFICATO: durata video = pagina (3334,3 s); LUFS −16,8 (entro ±1), picco −1,9, nessuna pausa muta, nessun nome docente nel piè di pagina (piè «Psicologia · Pagina N»), nessuna scheda con fasce; soste Q1-Q7 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale» col titolo della lezione; nessuna risposta mostrata; copertina con titolo esatto, argomenti numerati, docente 4:3 con fascia gialla solo dopo; schede di titolo argomento, pillole e ripasso finale blu scuro a tutto schermo; approfondimento animato per tutti e 7 gli argomenti, pillola per tutti; immagini del docente nitide (vaso di Rubin, mela, Müller-Lyer); compiti 4 con intro; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, glossario (278 s, non campionato dal foglio), sottotitoli.

---

RIGA: Psicologia · Lez. 4 · La memoria · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 1:30] MIGLIORIA (da verificare) · Nel fotogramma a 1:30 la slide «Gli argomenti della lezione» mostra solo il titolo e il resto bianco/vuoto; potrebbe essere l'inizio dell'animazione della presentazione degli argomenti, ma lo schermo è quasi vuoto nel campione. Nessuna scheda bianca oltre 2 s tranne una di 2 s a 38:05 (passaggio al titolo Compiti).
- [P1 37:51-38:04] MIGLIORIA · Al posto della sigla finale del kit c'è una scheda «Grazie per l'attenzione» con l'avviso dei diritti (OCR a 2271 s, 13 s), non visibile nel campione e che coincide con la sosta VF: non confermabile se sia muta o sia la sigla vera. Intro «Compiti» (38:04) presente.
- [P1 37:52] MIGLIORIA (lieve) · La scheda della Verifica finale riporta in alto «PAUSA DEL VIDEO · QUIZ» (non «Verifica») e ha una grafica diversa dalle schede quiz (puntini, punto interrogativo sullo sfondo).
- [P1 8:56, 25:10] MIGLIORIA (lieve) · Gli approfondimenti animati sono su fondo bianco e non su scheda blu scuro; a 8:56 resta un pallino verde isolato in basso, a 25:10 lo schermo è quasi vuoto (una sola scritta gialla): probabile frame di animazione in corso.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2339,1 s); LUFS −16,1, picco −3,0, nessuna pausa muta oltre 2,5 s, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale»; nessuna risposta mostrata; copertina con titolo «LA MEMORIA» esatto, senza riquadro del docente nei primi secondi e con docente 4:3 + fascia gialla dopo; schede pillola, riepilogo finale, glossario, compiti intro blu scuro a tutto schermo; max 3 card per slide; mappe presenti (2) con legenda; riepilogo finale; compiti 4 con riga finale «Svolgi i compiti… Consegna»; pillole e approfondimenti presenti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo, schede titolo dei singoli argomenti 2-4 (non rilevate nel campione), sottotitoli.

---

RIGA: Psicologia · Lez. 5 · Il pensiero e l'intelligenza · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 46:47-46:50 e coda] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: il video termina sulla scheda «Consegna / Svolgi i compiti…» (ultimi 100 s: solo compiti). Intro «Compiti» (45:09) presente, 4 compiti presenti e leggibili.
- [P1 8:46, 16:34, 39:59] MIGLIORIA (lieve) · Gli approfondimenti animati sono su fondo bianco (non scheda blu scuro) e nei fotogrammi campionati lo schermo è quasi vuoto (un solo riquadro piccolo in alto a sinistra e una didascalia): probabili frame di animazione in corso, ma schermo molto vuoto.
- [P1 28:17] MIGLIORIA (lieve) · Mappa «Come si misura l'intelligenza?» campionata mentre è in costruzione (3 riquadri) e occupa solo la parte sinistra dello schermo; legenda a soli 3 colori in alto a destra. Testo dei riquadri a misura giusta (~38 px).
- [P1 8:46-39:59] MIGLIORIA (da verificare) · Mappa del docente vista solo per l'argomento 3; per gli altri argomenti e per la mappa finale non ne compare nessuna nel campione (potrebbero non esistere nel materiale del docente).
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2809,0 s); LUFS −16,5, picco −1,4, nessuna pausa muta oltre 2,5 s, nessuna scheda bianca oltre 2 s, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 60 s; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale / Verifica di sbarramento»; nessuna risposta mostrata; copertina con titolo esatto, argomenti, senza riquadro docente nei primi secondi, poi docente 4:3 con fascia gialla (nome solo lì); slide «Gli argomenti della lezione» con voce che evidenzia; max 3 card per slide, testo leggibile; pillole di ripasso e riepilogo in blu scuro a tutto schermo; glossario; 4 compiti uno alla volta con riga finale «Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo, mappa finale (non campionata), sottotitoli.

---

RIGA: Psicologia · Lez. 6 · Le teorie sull'apprendimento · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 29:16] MIGLIORIA · Durante l'approfondimento «Costruire la conoscenza» (struttura: 28:25-29:52) il fotogramma campionato mostra uno schermo scuro quasi vuoto con solo il logo in filigrana, nessun testo: probabile transizione o buco dell'animazione; l'audio non risulta muto (nessuna pausa muta), ma lo schermo è vuoto.
- [P1 17:09, 33:18] MIGLIORIA (lieve) · Approfondimenti «Dal cane di Pavlov alla Skinner box» e «Due metodologie»: poche scritte molto piccole (etichette «1 · PRIMA», «COOPERATIVE LEARNING»: stima ~16-20 px a 1080p) e metà schermo vuoto.
- [P1 46:47-47:02] MIGLIORIA (lieve) · Dopo la sigla finale «Grazie per l'attenzione» con l'avviso dei diritti si passa direttamente al Compito 1: non si vede la scheda intro «Compiti» di ~3,5 s nei fotogrammi campionati (l'intro potrebbe essere nei 15 s non campionati).
- [P1 4:04-5:48, 26:45-28:25] MIGLIORIA (indizio) · tratti quasi fermi di 104 e 100 s: probabile una card sola accesa oltre 60 s.
- [P1 intera lezione] MIGLIORIA (da verificare) · Nessuna mappa in nessun argomento né mappa finale (solo pillole e ripasso): coerente con «se il docente non ha fatto la mappa non si inventa», da confermare col materiale.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2907,0 s); LUFS −16,5, picco −1,3, nessuna pausa muta, nessuna scheda bianca, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q6 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Metti alla prova»; nessuna risposta mostrata; copertina con titolo esatto, argomenti, senza riquadro docente nell'introduzione animata e docente 4:3 con fascia gialla dopo; max 3 card per slide, testo leggibile; pillole/ripasso finale/glossario/compiti in blu scuro a tutto schermo; approfondimento per tutti gli argomenti; sigla finale con diritti; 4 compiti con riga «Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, pillole degli argomenti 3-5 (non individuate nel campione, forse unite agli approfondimenti), sottotitoli.

---

RIGA: Psicologia · Lez. 7 · Il metodo di studio · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 39:43-41:23] MIGLIORIA · In coda non c'è la sigla finale con l'avviso dei diritti né la scheda intro «Compiti» di ~3,5 s: dopo la Verifica finale (39:43) si passa direttamente alla slide bianca «I compiti del docente». I 4 compiti ci sono (evidenziati uno alla volta), ma il video finisce sul Compito 4 senza la riga finale «Svolgi i compiti qui sotto e premi Consegna…» (non visibile negli ultimi 100 s).
- [P1 18:06, 37:04] MIGLIORIA (lieve) · Testi sovrapposti in dissolvenza campionati in due punti: a 18:06 la seconda card della slide «I diversi tipi di stile cognitivo» ha il testo accavallato con quello della card precedente; a 37:04 «GLOSSARIO» è sovrapposto a un altro titolo («…NALE», dal «Ripasso finale»). Possibile dissolvenza lunga o titolo non rimosso.
- [P1 35:21] MIGLIORIA (lieve) · Il ripasso finale argomento per argomento non è una scheda blu scuro come nelle altre lezioni: compare solo la slide del docente «In sintesi» con una sola card («Il supporto della tecnologia e della rete»); manca il ripasso degli altri argomenti nel campione.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2483,4 s); LUFS −16,1, picco −1,5, nessuna pausa muta, nessuna scheda bianca, nessun nome docente nel piè di pagina, nessuna scheda con fasce, nessuna schermata ferma oltre 76 s; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica – Verifica di sbarramento»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nei primi secondi, poi docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile; 3 mappe del docente con domanda come titolo e legenda a 5 colori (testo dei riquadri grande); pillole di ripasso, glossario, 4 compiti; approfondimento per l'argomento 1 (tre rappresentazioni di Bruner); nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, approfondimenti degli argomenti 2-4 (non visti nel campione), sottotitoli.

---

RIGA: Psicologia · Lez. 8 · Bisogni, motivazioni, emozioni · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 7:31] MIGLIORIA · Slide «La piramide dei bisogni di Maslow»: l'immagine della piramide del docente è piccola, dentro una card stretta; le scritte dentro l'immagine (titolo e 6 livelli) sono illeggibili a dimensione normale (immagine piccola, non ingrandita a tutta larghezza).
- [P1 39:00-40:05] MIGLIORIA (lieve) · Dopo la sigla finale con l'avviso dei diritti (2320-2329 s) si passa direttamente a «Compito 1 di 4» senza una scheda intro «Compiti» di ~3,5 s distinguibile nei fotogrammi campionati.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2407,2 s); LUFS −16,5, picco −1,7, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Bisogni, motivazioni, emozioni»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nell'introduzione animata, poi docente 4:3 con fascia gialla; schede titolo argomento con 3 s ciascuna; max 3 card per slide, testo leggibile; approfondimento animato, pillola e quiz per tutti i 4 argomenti; mappe con domanda come titolo e legenda a 5 colori; glossario animato (10 voci), ripasso finale, sigla finale con diritti, 4 compiti uno alla volta e riga finale «Svolgi i compiti… Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, sottotitoli.

---

RIGA: Psicologia · Lez. 9 · Le principali teorie della personalità · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 0:28-3:35] MIGLIORIA · Introduzione del docente sopra la copertina: la copertina resta ferma dal ~0:20 fino alla scheda titolo del primo argomento a 3:35 (tratto fermo di 166 s da 0:28, struttura.json), cioè ~3 min 15 s: al limite o sopra i 3 minuti previsti.
- [P1 5:15] MIGLIORIA · Il controllo rapido segnala «schermata identica oltre 3 minuti: 5:15 per 3,8 min»; nel foglio le slide a 5:07, 7:09, 9:12, 11:15 cambiano titolo e card, quindi probabile falso positivo sul layout, ma altri tratti quasi fermi di 172 s (24:25-27:17, mentre i fotogrammi 25:35 e 27:38 cambiano slide). Indizi, non confermati.
- [P1 18:07, 31:23, 36:53, 45:11] MIGLIORIA (lieve) · Due secondi dopo ogni sosta Q il fotogramma mostra la scheda quiz in sovrapposizione con la scheda «PAUSA DEL VIDEO · QUIZ» (tasto play, titoli accavallati). La sosta a t è sulla scheda giusta.
- [P1 17:24-18:05, 30:00-31:21, 36:00-36:51, 44:30-45:09] MIGLIORIA (da verificare) · Le schede «Pillola di ripasso» risultano di soli 7-9 s in struttura.json (nelle altre lezioni 30-50 s) e non compaiono in nessuno dei 24 fotogrammi: possibili ripassi troppo brevi per il testo, oppure assenti.
- [P1 48:13-49:06] MIGLIORIA (lieve) · Dopo la sigla «Grazie per l'attenzione» (48:06, nera, col logo e l'avviso dei diritti) si passa direttamente alla slide dei compiti: nessuna scheda intro «Compiti» di ~3,5 s nei fotogrammi campionati. Nel Compito 4 la frase «Svolgi i compiti qui sotto e premi Consegna…» è accodata al testo del compito e poi ripetuta come riga finale.
- [P1 47:28-47:43] MIGLIORIA (lieve) · Mappa finale «Che cosa ha elaborato Freud?» limitata a Freud (non copre Adler, Jung, Horney, Erikson, tratti): solo i contenuti della mappa del docente, ma è una «mappa finale della lezione» parziale; da confermare col materiale.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2948,2 s); LUFS −16,2, picco −1,6, nessuna pausa muta, nessuna scheda bianca, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – Le principali teorie della personalità»; nessuna risposta mostrata; copertina con titolo esatto e senza riquadro docente nei primi secondi; docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile, tabella Big Five intera; mappe con domanda come titolo, legenda a 5 colori, testo dei riquadri ~33 px; glossario; sigla finale con diritti; 4 compiti con riga «Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo, approfondimenti animati (non campionati: nessun frame «APPROFONDIMENTO» nei 24 fotogrammi), sottotitoli.

---

RIGA: Psicologia · Lez. 10 · Il linguaggio e le sue forme · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 audio] MIGLIORIA · Picco a −0,6 dBTP (limite −1 dBTP): superamento di 0,4 dB, il controllo rapido lo segnala come ERRORE; LUFS −16,0 corretto.
- [P1 31:48] MIGLIORIA · La scheda della sosta VF è intitolata «Quiz 0» con «PAUSA DEL VIDEO · QUIZ» e sottotitolo «Verifica finale»: etichetta sbagliata («Quiz 0») al posto di «Verifica di sbarramento»; la sosta cade comunque sulla scheda della verifica (10 domande, serve almeno l'80%) e ha grafica diversa dalle altre schede.
- [P1 31:51-32:06] MIGLIORIA (lieve) · La sigla finale è una scheda nera con la sola riga dei diritti (senza «Grazie per l'attenzione»/logo come nel kit di altre lezioni) e subito dopo parte «Compiti» senza scheda intro di ~3,5 s distinguibile nei fotogrammi.
- [P1 intera lezione] MIGLIORIA (da verificare) · Una sola mappa (a 31:11, «Lo sviluppo del linguaggio», che copre solo l'argomento 4) e nessuna mappa finale della lezione; coerente con «solo mappe del docente», da confermare col materiale.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (1996,3 s); LUFS −16,0, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma, nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q5 su scheda QUIZ dell'argomento giusto; VF su una scheda di verifica (con etichetta sbagliata, vedi sopra); nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente nei primi secondi, docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile (~35 px); approfondimento animato e pillola per tutti i 5 argomenti; glossario animato; slide «Gli argomenti di oggi»; 4 compiti con riga finale «Svolgi i compiti… Consegna»; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo della mappa, ripasso finale argomento per argomento (non campionato), sottotitoli.

---

RIGA: Psicologia · Lez. 11 · La comunicazione · Parti: 1 · ESITO: MIGLIORIE
DIFETTI:
- [P1 audio] MIGLIORIA · Picco a −0,9 dBTP (limite −1 dBTP): scostamento di 0,1 dB, il controllo rapido lo segnala come ERRORE; LUFS −16,1 corretto.
- [P1 32:45-33:00] MIGLIORIA · Manca la sigla finale con l'avviso dei diritti: dopo la sosta «Verifica finale» (32:45) si passa direttamente ai compiti, e non si vede la scheda intro «Compiti» di ~3,5 s. I 4 compiti ci sono, uno alla volta, con riga finale «Svolgi i compiti… Consegna» (ultimi fotogrammi: 34:17-34:23).
- [P1 12:25, 21:37, 24:14, 30:38] MIGLIORIA (lieve) · Due secondi dopo ogni sosta Q il fotogramma mostra la scheda quiz in sovrapposizione con «PAUSA DEL VIDEO · QUIZ» (tasto play, titoli accavallati). La sosta a t è sulla scheda giusta.
- [P1 intera lezione] MIGLIORIA (da verificare) · Mappe del docente solo per l'argomento 2 (20:47) e come mappa finale (32:16, tre rami); nessuna mappa per gli argomenti 1, 3, 4 nel campione; coerente con «solo mappe del docente», da confermare.
DIFETTI BLOCCANTI: nessuno
VERIFICATO: durata video = pagina (2065,6 s); LUFS −16,1, nessuna pausa muta, nessuna scheda bianca, nessuna schermata ferma oltre 139 s (copertina con introduzione docente ~2 min 40 s, sotto i 3 minuti), nessun nome docente nel piè di pagina, nessuna scheda con fasce; soste Q1-Q4 su scheda QUIZ dell'argomento giusto, VF su «Verifica finale – La comunicazione»; nessuna risposta mostrata; copertina con titolo esatto, senza riquadro docente all'inizio, poi docente 4:3 con fascia gialla; max 3 card per slide, testo leggibile; approfondimento animato e pillola per tutti i 4 argomenti; glossario animato; 4 compiti; nessun numero di lezione.
NON VERIFICATO: parole tagliate, sincrono, timbro, voci Kore, nome docente detto, bordo giallo a tempo, jingle, costruzione ramo per ramo delle mappe, ripasso finale argomento per argomento (non campionato), sottotitoli.
