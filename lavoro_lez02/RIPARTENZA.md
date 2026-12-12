# Ripartenza lez02 Chimica «Lana» (promemoria per la chat che riprende)
Stato 12/12 00:15: tutto montato con voci segnaposto. Mancano le 7 voci Kore nuove (INTRO1_R2, A2_ARRICCIATURA, A3_SCALDA, A5_AUTOACCENSIONE, A6_FIBRE_NOBILI, V_VERIFICA, COMPITI) e i 5 acquerelli (immagini.json), sul ramo voci-moda-chimica-III-IV-lez02.
Passi: copiare `lavoro_lez02` in una cartella di lavoro `lavoro/`, rimettere `pezzi/<N>.mp4` in `out/<N>/pezzo.mp4`; servono src.mp4/pulita.wav solo se si rifanno i pezzi del docente D*.
1. mettere le voci in `vox/<NOME>.wav` (INTRO1_R2, A2_ARRICCIATURA, …); acquerelli in `img_ai/<nome>.png`;
2. `python3 scene_all.py copertina approfondimenti verifica compiti` (rifà COP, A2, A3, A5, A6, VF, CO);
3. `python3 assembla.py && python3 finalizza.py Chimica_Lez2_Parte1_1080p.mp4`;
4. `controllo_rapido.py`, `vtt.py`, `dispensa.py` (dispensa e mappe), `rapporto.py`, scheda con `scheda_da_timeline.py`, consegna su `revisione-moda-chimica-III-IV-lez02`.
NON usare `git fetch origin` senza nome del ramo: scarica decine di GB di video degli altri rami.
