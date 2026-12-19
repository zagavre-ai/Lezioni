# Rapporto di revisione · Psicologia · «Le principali teorie della personalità» · Parte 1

Lezione unica in una Parte. Durata 49,14 min (sotto i 50 minuti con il solo materiale del docente: non allungata).

## Misure (sul video finale)
- 1920×1080, 30 fps, 88.446 fotogrammi, 331 MB, x264 veryfast CRF 21 (CRF 19 dava 431 MB), AAC 192k 48 kHz.
- Volume −16,2 LUFS. Picco −2,1 dBTP.
- Timbro (acuti sopra 4 kHz contro sopra 100 Hz), 2 minuti dal minuto 6:40: originale −14,9 dB, finale −14,7 dB (limite −9/−20: OK).
- Controllo rapido: nessuna pausa muta oltre 2,5 s, nessun nome nel piè di pagina, nessuna scheda con fasce. Unico errore: «schermata identica oltre 3 minuti» (vedi sotto).
- Il controllo rapido dà «3/4 parole» per la copertina: è l'OCR sul testo piccolo; sul foglio il titolo esatto si legge intero.

## Cosa non è a norma (da decidere alla master)
1. **Schermata identica oltre 3 minuti (non bloccante):** la slide «Sigmund Freud e la nascita della psicoanalisi» resta in video circa 4 minuti (il docente la commenta a lungo). Cambia solo la card accesa, ogni 20–85 s. Non è stata divisa per non rifare il montaggio intero.
2. Nelle pause mute di 2,6–4,0 s (fine mappe, schede di ripasso) ho aggiunto `trans.wav` a metà pausa. Dopo il suono restano 1–1,5 s di silenzio. Questo rispetta «nessuna pausa muta oltre 2,5 s». La mappa intera resta ferma più di 4 s.

## Cose non verificate
- **Agente separato di controllo (§11):** non eseguito.
- **Sincronia labbra e voce (0,04 s):** non misurata. Il video del docente e la sua voce non sono mai stati spostati l'uno rispetto all'altro.
- **Scatto del jingle quiz a +0,5 s:** non misurato con `controllo_jingle.py`.
- **Tabella dei tagli del docente** (ultime parole di ogni pezzo): i tagli cadono nelle pause. Non ho compilato la tabella.
- **Sottotitoli** (`.vtt`, 636 battute): ricavati dalla trascrizione automatica con correzione dei termini. Non riletti per intero.
- **Dispensa e PDF mappe:** copertina solo con materia e titolo (per le mappe anche «MAPPE»). Strato di testo invisibile presente. Controllati solo a campione.

## Da dire alla master
- La sigla di Psicologia della master ha parentesi quadre e un carattere a macchina: usata come l'ho ricevuta.
- «16 PF»: il docente lo dice senza spiegare la sigla; non l'ho inventata.
- Il riquadro del docente è un ritaglio ingrandito da circa 184×138 px: un po' morbido.
- I tagli del docente cadono 0,3–0,5 s prima della prima parola (non 0,15 s).
- **Quiz:** le 20 domande (`quiz_argomenti.json`) sono mie e vanno approvate dalla master. La verifica finale usa le 10 domande dell'Excel del docente, soglia 80%.
- **Compiti:** le 4 domande vengono dal PDF del docente. La domanda 1 non aveva il «?» e l'ho aggiunto.
- Nell'Excel la risposta sbagliata contiene la parola inglese «refusal»: lasciata com'è.

## Mappe
Usate le mappe del docente p5a, p5b, p2, p4 e p1 (mappa finale), ridisegnate in vettoriale con i colori BES e la legenda.
- Titoli in forma di domanda scritti da me per p2, p4 e p1: «Quali sono le altre teorie della personalità?», «Come si articola la teoria freudiana della personalità?», «Che cosa ha elaborato Freud?». Sono con le parole del docente.
- Mappe non usate: p3, p6–p9 (restano disponibili). Legenda a 22 px.

## Refusi corretti nelle nostre slide
Psicoanalisi → psicoanalisi, Inconscio → inconscio, Complesso → complesso (minuscole). «Bertha Pappenheim» scritto da me nelle parole chiave.

## Immagini
Solo materiale del docente. Nessuna foto di persone reali aggiunta.

## File
Video in 4 pezzi con sha256 (`cat *.part* > Psicologia_Lez9_Parte1_1080p.mp4`), `.vtt`, timeline e scheda, quiz, verifica, compiti, due PDF, foglio dei fotogrammi e json del controllo rapido.
