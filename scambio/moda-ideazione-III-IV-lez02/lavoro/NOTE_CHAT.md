# Note di lavoro · moda-ideazione-III-IV-lez02 (23/12, chat di produzione)
- Materia esatta (dal PDF): «Ideazione, progettazione e industrializzazione dei prodotti di moda». Titolo: «Il costume egiziano».
- Video prof 852x480, 56 min; PDF 27 pagine; xlsx 10 domande (verifica); 5 mappe PNG; compiti: 5 domande.
- Tondino: centro (810, 437,5), diametro 62 px nel video 852x480; ritaglio 58 px, ingrandito a 124 px (2x), anello giallo.
- Trascrizione Parakeet in trasc.json; allineamento frasi PDF -> tempi in align.json (Viterbi su radici di parole).
- Pezzi della prof (tagli nelle pause): 0 intro 1,2-166 s | 1 -> 845 | 2 -> 1174,6 | 3 -> 1398,4 | 4 -> 2150,4 | 5 -> 2503,5 | 6 -> 2793 | 7 -> fine.
- 7 argomenti, 5 mappe (argomenti 1-5), 7 pillole, 35 domande di quiz, 7 approfondimenti. Due Parti: Parte 1 = intro + argomenti 1-4; Parte 2 = spiegone + argomenti 5-7 + fine.
- Voci Kore e acquerelli richiesti alla master (testi_voci.json, immagini.json). Appena arrivano: copiare in scambio/<tag>/vox e img, poi `python3 b/assemble.py 1` e `... 2` (scene Kore in cache: cancellare W/s/*.mp4 delle scene con voce per rifarle).
- Strumenti: b/lib.py (resa a fotogrammi), build_prof.py (slide della prof), compose.py (tondo + audio), kore.py/scenes.py/scenes2.py (schede), assemble.py (sequenza e timeline).
