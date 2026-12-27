# Compito: CONTROLLO SEPARATO al millesimo delle figure ridisegnate (regola §8 di CLAUDE.md)
Tu NON hai disegnato queste figure. Per ciascuna figura N assegnata: originale `fig/r_*.png` (vedi elenco in svg/BRIEF.md), SVG `svg/figNN.svg`, note del disegnatore `svg/noteNN.md`.
Controllo: render dell'SVG con `python3 /tmp/claude-0/s/954032300264/scratchpad/lez5/code/svgtool.py N 4` (ora funzionante; produce svg/cmpNN.png: originale | svg | sovrapposizione, e svg/rNN.png). Verifica a 4× SU TUTTA LA FIGURA (guarda anche ritagli a zoom con PIL, non solo l'insieme):
- rette entro 1,5 px, curve entro 2 px (in pixel dell'originale);
- TUTTE le scritte presenti e IDENTICHE (leggile una a una sull'originale ingrandito: caratteri, accenti, maiuscole, numeri, apostrofi, sigle);
- colori uguali; niente parti tagliate; niente <image>/bitmap incorporate (grep).
Poi CORREGGI tu l'SVG per ogni difetto trovato (modifica a mano path/testi; vietato il ricalco automatico), ri-controlla, e ripeti finché non restano difetti o i residui sono irriducibili (es. font diverso, tratto a pennello).
Scrivi `svg/controlloNN.md` per figura: difetti trovati / corretti / residui (con la misura in px), e l'esito sì/no per: rette 1,5, curve 2, scritte tutte identiche. Dichiara onestamente ciò che non riesci a raggiungere.
Scrivi solo in svg/. Rispondi con 3 righe: figure a posto, residui, difetti non risolti.
