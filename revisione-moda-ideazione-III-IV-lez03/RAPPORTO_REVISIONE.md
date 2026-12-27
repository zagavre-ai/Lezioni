# Rapporto di revisione · Il costume semitico (Ideazione, progettazione e industrializzazione dei prodotti di moda, III-IV)

Tag `moda-ideazione-III-IV-lez03`. Una sola Parte: `Moda_Lez3_Parte1_1080p.mp4`, 48,5 min, 1920×1080, 30 fps, 87298 fotogrammi (= durata × 30), 262 MB, in 3 pezzi da 90 MB con sha256.

## Misure
- Controllo rapido: **ESITO OK** (json e foglio dei fotogrammi allegati). Pause mute oltre 2,5 s: nessuna. Nome docente nel piè di pagina: nessuno. Schede con fasce: nessuna. Schermate ferme oltre 3 min: nessuna.
- Volume −15,9 LUFS, picco vero −1,5 dBTP (limitatore con sovracampionamento: l'originale della prof aveva picchi veri a +3 dBTP).
- Scatto del jingle dei quiz (`controllo_jingle.py`): Q1–Q5 scarto da +0,001 a +0,007 s, tutti OK (`jingle.txt`).
- Timbro (acuti >4 kHz meno volume >100 Hz): originale −6,2 e −9,2 dB; finale −7,5 e −10,2 dB. Nel primo punto il finale è sopra −9 perché lo era già l'originale (registrazione brillante). Scarto dall'originale circa −1 dB. Misurato su due soli tratti da 120 s.
- Controllo separato (agente che non ha montato): letto foglio, json, quiz, verifica, compiti, vtt. Difetti segnalati e **non corretti** (vedi sotto).

## Tagli del docente (pause accorciate solo 2: 117,65–118,30 s e 1119,49–1120,12 s dell'originale)
Nessun taglio proposto a Sara: nessuna parte tagliata. La tabella dà la fine di ogni pezzo (tempi dell'originale; minuto nel video finale).

| Pezzo | Originale (s) | Fine nel video | Ultime parole | Frase finita |
|---|---|---|---|---|
| P0 | 2.26–10.24 | 0:34.3 | …le caratteristiche di abbigliamento. dedito al popolo semitico. | sì (punto finale nella trascrizione; non ascoltato) |
| T1 | 10.99–439.39 | 8:06.1 | …ai popolani. Erano più scuri e più spenti. | sì (punto finale nella trascrizione; non ascoltato) |
| T2a | 439.46–622.03 | 13:41.6 | …l'usanza di rimanere scalzo all'interno della loro abitazione. | sì (punto finale nella trascrizione; non ascoltato) |
| T2b | 622.99–806.86 | 17:34.8 | …questo vestiario molto ricco e anche molto elegante. | sì (punto finale nella trascrizione; non ascoltato) |
| T2c | 807.79–974.62 | 21:50.1 | …il bistro per gli occhi e altri cosmetici. | sì (punto finale nella trascrizione; non ascoltato) |
| T3 | 975.86–1276.9 | 29:20.8 | …il metallo La terra cotta è anche l'avorio. | sì (punto finale nella trascrizione; non ascoltato) |
| T4 | 1278.32–1684.9 | 37:54.7 | …è la caratteristica effettiva. della del popolo finicio. | sì (punto finale nella trascrizione; non ascoltato) |
| T5 | 1685.16–1842.37 | 43:31.0 | …linee utilizzate ancora oggi nel fashion design contemporaneo. | sì (punto finale nella trascrizione; non ascoltato) |

Verificato sulla trascrizione automatica, non ascoltato. In T4 la prof si ripete («della del popolo finicio»): parole non toccate.

## Sincronismo e fermi immagine
Il tondo è ritagliato dallo stesso video dell'audio, con gli stessi tempi: **scarto labiale non misurato**. Nessun fermo immagine di 1 s o più (solo i 0,6 s di coda/attacco del tondo, sotto 1 s).

## Anomalie nel materiale della prof (riportate come le dice lei)
- Il PDF dice «1020 a.C.» per il regno d'Israele; l'audio sembra dire «120 a.C.». Nelle slide c'è la cifra del PDF.
- Insediamento in Palestina «1650 a.C.» dopo l'esodo del 1300 a.C.: data che non torna.
- «Giuda»/«Giudea»: il PDF scrive Giuda, a voce sembra «Giudea». «Fenici/Finici» a voce.
- Il test Excel ha **solo 4 domande**, ognuna con 1 giusta e 5 sbagliate: con soglia 80% servono 4 su 4.
- Le 4 mappe della prof non hanno la domanda come titolo: le ho scritte io con le sue parole (§6): «Come si vestivano gli ebrei e quali regole seguivano?», «Com'era vestito il sommo sacerdote ebraico?», «Com'era l'abbigliamento ebraico?», «Com'era il costume fenicio?». Parole delle mappe identiche alle sue, ridisegnate in vettoriale. **Manca la mappa finale della lezione**: la prof non l'ha fatta, non l'ho inventata.
- Immagine «rilievo» del pptx non usata (la prof non ne parla). Le altre immagini del pptx sono piccole (≤370 px): ingrandite con Lanczos ×3 e nitidezza.

## Refusi corretti nelle nostre slide (da ricontrollare)
«città- stato»→«città-stato»; «fenice erano»→«fenicie erano»; «a.C..»→«a.C.»; «croce ansetta»→«croce ansata». «Scipio» lasciato come nel PDF (non sicuro che sia refuso). Le card dell'argomento 5 vengono dalla voce della prof (il PDF non ha testo per la conclusione).

## Sottotitoli
Fatti sul video finale, solo voce della prof (trascrizione automatica); correzioni a mano su kuttonet, Lebbadé, kalathos, sarmat, Elche, fenici, Fenicia. **Non riletti tutti**: possibili errori su altri termini stranieri.

## Voci Kore
Tutte le 23 voci della master usate. Il confronto automatico ha dato somiglianza bassa su MAP2 (0,82), MAP4, GLOSS, PIL2, PIL4: differenze quasi tutte di scrittura dei termini stranieri, ma in MAP2 mancherebbe «efod per i sacerdoti» e in RIPASSO «stato» sembra «statua». **Non ascoltate da me**: la master controlli.

## Quiz e testi (da approvare dalla master)
`quiz_argomenti.json`: 5 domande per argomento, scritte da me dal materiale della prof. Il controllo separato nota che in alcune domande la risposta giusta è la più lunga (Q1/3, Q2/1-2-4, Q3/2, Q4/2, Q5/2-4-5): da bilanciare se la master vuole. `verifica_sbarramento.json` dal test Excel (4 domande). `compiti.json`: 5 compiti, parole esatte della prof, letti dalla voce COMPITI.

## Difetti noti, non corretti
- Sigla finale: è quella del kit (5 s); l'avviso dei diritti è nel suo riquadro blu, non bianco 24 px in basso come da §3: non ho modificato l'asset. Sul foglio il fotogramma 47:29 cade nella dissolvenza tra sigla e intro «Compiti».
- A 1:00 la slide ha per qualche secondo la colonna delle card vuota (inizio pezzo).
- Dispensa: 64 pagine, immagini identiche al video con testo invisibile; **non rivista pagina per pagina**.
- Piè di pagina delle schede animate: solo materia e «Pagina N».
- Non verificati: scritte mappe ≥34 px e card a 40 px (misure non fatte, solo a vista), `controllo_finale.py` (severo) non lanciato: vale il controllo rapido (§11); nome e pronuncia dei termini stranieri nelle voci; lettura a orecchio di tutto il video.

## Fonti immagini
Tutti gli acquerelli dalla master (`immagini.json`); immagini del docente dal suo pptx. Nessuna da Wikimedia Commons (rifiutata dal proxy).
