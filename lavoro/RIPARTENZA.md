# Ripartenza moda-ideazione-III-IV-lez07 (dopo l'arrivo delle voci Kore)

Stato al 23/12 sera: tutto pronto con segnaposto. Una sola Parte (la lezione dura circa 60 minuti: Parte 1 = 51,5 min + 6° argomento e chiusura, verificato con l'assemblaggio di prova).

1. Leggere `scambio/<tag>/DALLA_MASTER.txt` sul ramo `voci-<tag>`; copiare i wav in `lavoro/vox/<NOME>.wav` e gli acquerelli in `lavoro/img/IMG_<NOME>.png`.
2. `python3 dopo_voci.py` (trascrive e confronta ogni voce, scrive `vox/<NOME>.sent.json`, `voci_controllo.md`).
3. Rifare le schede: cancellare `W/sc/*.png|seg_*.mkv|sc_*.json`, poi `python3 monta_scene.py` (e `python3 monta_scene.py CMP` se serve).
4. `python3 assembla.py 1 Parte1.mp4` (circa 35 min). Poi `misure.py`, `vtt.py`, `dispensa.py`.
5. `controllo_rapido.py`, agente separato (§11), rapporto, ramo `revisione-<tag>`, stato REVISIONATA.
Per rigenerare i pezzi della prof: `python3 prof.py N` (N=0..9), dati in `dati/` (copiarli in W); i file dell'avvio vanno riscaricati dalla release `moda-ideazione-III-IV-materiale`.
