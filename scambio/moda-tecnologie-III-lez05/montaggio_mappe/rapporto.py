#!/usr/bin/env python3
"""Aggiorna RAPPORTO_REVISIONE.md con la sezione «Mappe inserite 27/12». Uso: rapporto.py REV_DIR LAV   (dopo inserisci.py con le voci vere)"""
import json, sys
rev, lav = sys.argv[1:3]; c = f'{lav}/consegna'; S = json.load(open(f'{lav}/scene.json')); T = {n: (t, l) for n, t, l in json.load(open(f'{c}/timeline_Parte1.json'))}
j = json.load(open(f'{c}/controllo_rapido_Tecnologie_Lez5_Parte1_1080p.json')); mm = lambda t: f'{int(t // 60)}:{int(t % 60):02d}'
assert j['ESITO'] == 'OK', j['ERRORI']
righe = [('1', 'MAP3', 'Quali sono le tecnologie di produzione alternative?', 'copre gli argomenti 1, 2 e 3: sta dopo il 3'), ('2', 'MAP4', 'Come si effettua il controllo qualità dei tessuti?', 'argomento 4'),
         ('3', 'MAP5', 'Come si garantisce la sicurezza nei reparti di tessitura?', 'argomento 5'), ('4', 'MAP6', "Quali sono le strutture tessili e come si fa l'analisi tecnica?", 'argomento 6'), ('FIN', 'MF', 'Le mappe della lezione (mappa finale)', 'dopo il ripasso finale, prima della verifica')]
tab = '\n'.join(f"| {k} | {t} | {d} | {mm(T[p][0])} | {S[k]['durata_s']:.1f} s | {S[k]['voce']['somiglianza']} | {S[k]['voce']['agganci']} | {S[k]['voce']['ultimi_50ms']} |" for k, p, t, d in righe)
sez = f"""## Mappe inserite 27/12
Le 4 mappe della docente ritrovate da Sara sono nel video, ridisegnate in vettoriale con le sue parole. Il montaggio non è stato rifatto: il video consegnato è copiato senza ricodifica, tagliato sui fotogrammi chiave tra due pezzi; sono state codificate solo le scene nuove. L'audio è ricodificato una volta (AAC 192k).

| Mappa | Titolo | Posizione | Minuto | Durata | Somiglianza voce/testo | Riquadri agganciati alle pause | Ultimi 50 ms |
|---|---|---|---|---|---|---|---|
{tab}

- Video: {j['durata_min']} min, {j['peso_MB']} MB, {j['LUFS']} LUFS, picco {j['picco_dBTP']} dBTP, controllo rapido **ESITO {j['ESITO']}**, nessuna pausa muta oltre 2,5 s. Fotogrammi = durata × 30.
- Ogni riquadro compare con la sua freccia e resta giallo mentre la voce lo legge; nei riquadri lunghi il giallo segue il gruppo letto. Mappa intera ferma 4 s. Testo minimo 34 px (la legenda è a 26 px).
- **Titoli scritti da noi:** nessuna mappa aveva una domanda. Le 4 domande usano le parole del riquadro centrale della docente.
- **Parole:** nessun refuso di ortografia trovato. Le maiuscole dei titoli sono diventate maiuscolo e minuscolo. «Impatto industriale Tolleranze principali:» era su una riga sola: ora sono due righe.
- **Struttura:** stessi riquadri e stessi collegamenti. Le linee hanno la punta di freccia. Nei rami in alto il titolo è vicino al centro e il contenuto sopra; il riquadro del LART è a sinistra del suo titolo invece che a destra (lì c'è la legenda).
- **Aggiunta nostra (regola delle sigle):** una riga in basso spiega TNT, dB(A), D.Lgs. e LART. «vs» resta sullo schermo; la voce dice «navetta e maglia».
- **Mappa finale:** la docente non ne ha fatta una per tutta la lezione. Non è stata inventata: la scena MF ripropone le sue 4 mappe intere, una dopo l'altra, con la loro domanda letta dalla voce.
- **PDF:** `Tecnologie_Lez5_Mappe.pdf`, A4 orizzontale, vettoriale, testo selezionabile, copertina delle slide con «MAPPE».
- **Da far vedere alla docente:** nella mappa 1 «Tipologie» (doubleface, imbottiti, laminati, scoppiati) parte dal centro, ma sono tipologie dei tessuti accoppiati: lasciato come nell'originale. Nella mappa 3 le soglie del rumore non riportano i valori di picco e i lux vanno da 100 a 4000 senza il valore 400 che c'è nella lezione: la mappa è più breve, non in contrasto.
- **Compiti:** controllati = master. Titolo e 5 testi di `compiti.json` coincidono con `mappe/compiti_cucina_tecnologie.json`; la voce COMPITI già montata resta.
- **Dispensa:** non cambiata; le mappe stanno nel PDF a parte (regola §9).
- **Voci:** trascritte e confrontate, numeri giusti (81/2008, 65%, 20 °C, 100 e 4000 lux, 80/85/87 dB(A), −4% / +6%). Ogni riquadro si accende sulla pausa giusta. Voci delle mappe a −16,5 LUFS.
- **Sincronia:** l'audio del video consegnato, dopo ogni inserimento, ha scarto 0,0 ms rispetto alla v3 (5 punti misurati).
- **NON verificato:** l'ascolto a orecchio delle voci, in particolare Raschel, bobinet, malines, tulle, doubleface, pilling, Martindale, LART.

"""
p = f'{rev}/RAPPORTO_REVISIONE.md'; t = open(p).read()
if '## Mappe inserite 27/12' in t: a = t.index('## Mappe inserite 27/12'); t = t[:a] + t[t.index('## Misure sul video finale'):]
t = t.replace('## Misure sul video finale', sez + '## Misure sul video finale', 1) if '(versione v3' in t else t.replace('## Misure sul video finale\n', sez + '## Misure sul video finale\n(versione v3 del 16/12, prima delle mappe; i minuti sotto non contano le scene aggiunte)\n', 1)
t = t.replace('- **Niente mappe** (il PDF del docente non ne ha): ogni argomento chiude con la pillola di ripasso; nessun PDF delle mappe.', '- Mappe: inserite il 27/12 (vedi sopra). Gli argomenti 1 e 2 chiudono con la pillola: la loro mappa è unica con il 3.')
t = t.replace('**Riconsegna v3 (16/12): voci RIP5, QUIZ_INTRO e COMPITI montate, compiti in coda. Stato: REVISIONATA.**', '**Riconsegna v4 (mappe della docente inserite). Stato: REVISIONATA.**')
t = t.replace('una sola Parte (52 min)', 'una sola Parte'); open(p, 'w').write(t); print('rapporto aggiornato')
