# -*- coding: utf-8 -*-
import json, sys, os
import bordi
VIDEO='Chimica_Lez2_Parte1_1080p.mp4'
tl=json.load(open('out/timeline_raw.json')); ctrl=json.load(open(f'out/ctrl/controllo_rapido_{VIDEO[:-4]}.json'))
tb=json.load(open('out/timbro.json')); ma=json.load(open('out/misure_audio.json'))
voci_ok=os.path.exists('out/VOCI_VERE')
R=f"""# RAPPORTO DI REVISIONE · Chimica applicata e nobilitazione dei materiali per i prodotti della moda · «Lana» · Parte 1 (unica)

Prof.ssa Caputi · Tecnico Sistema Moda III-IV · modello «Gonna» con la grafica del giorno · montaggio di 11/12 (ripreso da zero: sui rami non c'era nulla del 22/11).

## 1. Esito
- **Controllo rapido (`controllo_rapido.py`): ESITO {ctrl['ESITO']}.** Durata {ctrl['durata_min']} min (una sola Parte, sotto i 65), {ctrl['formato']}, {ctrl['peso_MB']} MB, {ctrl['LUFS']} LUFS, picco {ctrl['picco_dBTP']} dBTP, pause mute oltre 2,5 s: {len(ctrl['pause_mute'])}. Errori: {ctrl['ERRORI'] or 'nessuno'}.
- Voci Kore: {'tutte le 7 voci nuove inserite' if voci_ok else '**7 voci nuove NON ancora arrivate: copertina, approfondimenti, verifica e compiti sono muti (segnaposto)**'}.

## 2. Docente: pezzi e tagli (tabella dei bordi)
Tagli solo nelle pause, sull'energia del segnale (energia massima ai punti di taglio ≤ 0,023); tolti i riempitivi («Um», «Uh»); pause oltre 1,2 s portate a circa 0,6 s tra due frasi, oltre 2,5 s a circa 1 s. Minuto = minuto nel video finale. Tabella ricavata dalla trascrizione automatica per segmenti: il segmento di confine tra due pezzi può comparire in entrambi.

{bordi.tabella(tl)}

## 3. Audio
- Catena: filtro dei bassi 80 Hz, riduzione leggera del rumore, −16 LUFS, picco ≤ −1 dBTP. Volume finale {ma['LUFS']:.1f} LUFS (come lo misura `controllo_rapido`).
- Timbro (acuti sopra 4 kHz / banda 100 Hz–4 kHz, 60 s per pezzo, originale → finale): {', '.join(f"{k}: {a} → {b} dB" for k,(a,b) in tb.items())}. Il rapporto cambia al massimo di {max(abs(b-a) for a,b in tb.values()):.1f} dB (la riduzione del rumore toglie un po' di fruscio acuto). **Nota: con questa definizione l'originale stesso sta tra −4 e −10 dB, quindi non è confrontabile con la finestra −9…−20 del CLAUDE.md; ho confrontato finale e originale.** Una misura a spettro medio di tutta la traccia, fatta prima, aveva dato −17,1 (originale) e −17,5 dB (finale).
- Sincronia labbra/voce: sorgente video e audio tagliati con gli stessi istanti (a passo di fotogramma). La catena di pulizia ritarda l'audio di 0,028 s (misurato per correlazione di inviluppo in 4 punti, sempre uguale): **dentro il limite di 0,04 s**, non compensato.

## 4. Refusi corretti (solo nelle nostre card, parole chiave e mappe)
polipeppetidica → polipeptidica · ottenute → ottenuta · autaccensione → autoaccensione · «α- amminoacidi» → «α-amminoacidi» · sulfonati → solfonati · sgrassaggio → sgrassatura · «80/50/40 C» → «°C» · Na2CO3 → Na₂CO₃. La master li ricontrolla.

## 5. Anomalie nel materiale della prof (lasciate come le dice lei; da portare a Sara)
- A circa 40:25 dice «analisi quantitativa» ma parla della qualitativa.
- Dice pH «4,85» mentre il PDF scrive «4,8-5».
- Nel PDF restano «triterpenidi», «suinthin», «genucchi» (non corretti: non sono certo; da verificare).
- Frasi del PDF che la prof non dice (non diventano card): ci sono anche acido nitrico/cloridrico, soda Solvay, ammoniaca, cloro/ipoclorito.
- Il titolo della sua mappa 1 e delle altre è un'affermazione, non una domanda: le domande-titolo sono scritte da noi con le sue parole («Qual è la struttura e la composizione della lana?», ecc.).
- Mappa 1: «Proteine non solforate» come sul suo disegno (da verificare); «S-S» spiegato in nota («ponte a disolfuro»).
- Le vecchie voci Kore M2, S2, RF1, GL1 dicono «pH» senza spiegarlo: a schermo l'ho spiegato (pH = misura dell'acidità).

## 5 bis. Scelte fedeli alla prof
Quiz e verifica dal materiale della prof (approvati dalla master); compiti con le sue parole esatte; dove il PDF e la voce della prof non coincidono ho tenuto le parole del PDF nelle card solo se dette da lei, altrimenti la card non c'è; numeri come li dice lei, senza calcoli.

## 6. Proposte di taglio (NON applicate: decide Sara)
Non ne ho: il materiale è di 44 minuti e il video finale dura {ctrl['durata_min']} min con le aggiunte, quindi si resta in una sola Parte.

## 7. Immagini e fonti
- Figure dalla dispensa della prof: elica α e foglietto β, estratte dal suo PDF, ingrandite 2× (Lanczos + nitidezza) e raddrizzate (erano capovolte nel PDF). Sono piccole: **immagine di bassa risoluzione**, da migliorare.
- Acquerelli (5) richiesti alla master in `immagini.json`: {'inseriti' if os.path.exists('img_ai') else 'non ancora arrivati: negli approfondimenti il testo occupa tutta la larghezza'}.
- Nessuna immagine presa dal web.
- Il tondo della prof viene dal video originale (852×480, tondo di circa 62 px): ingrandito 4,5× e ripulito; resta morbido.

## 8. Struttura
Sigla 15 s · copertina con benvenuto (voce Kore) · introduzione della prof sopra la copertina ({tl[2][2]:.0f} s) · 4 argomenti (titolo con jingle, prof con card, approfondimento animato, mappa del docente ramo per ramo con la sua voce e 4 s di mappa intera, pillola con jingle, quiz da 5 domande) · glossario · ripasso finale · mappa finale · verifica di sbarramento (9 domande, soglia 80%) · sigla finale con avviso dei diritti · «Compiti» (intro 3,5 s + voce Kore con i compiti uno alla volta).
Transizioni: `trans.wav` a ogni cambio di pezzo, dissolvenze di 0,3 s.
Pagine: 76 (dispensa A4 orizzontale, stessa grafica delle slide, strato di testo invisibile) + PDF delle mappe (copertina «MAPPE», 4 mappe + mappa finale).

## 9. NON verificato / limiti
- Il controllo dell'agente separato è fatto sul foglio dei fotogrammi e sul json, non ho riguardato il video. Sul foglio: in alcune slide (es. 11:03) la voce «Parole chiave» compare senza voci sotto (da migliorare).
- Le pause mute sono state portate sotto 2,5 s accorciando le schede titolo (4 s) e quiz (5 s) e anticipando `trans.wav` sulle mappe.
- Voci nuove (INTRO1_R2, A2, A3, A5, A6, V_VERIFICA, COMPITI): trascritte e confrontate col testo parola per parola; le uniche differenze sono numeri scritti in cifre dalla trascrizione e grafie di Mohair/Cashmere/Kashmir (la trascrizione automatica le rende «moer», «cashmir»): **la pronuncia dei nomi stranieri non l'ho riascoltata, la master deve controllarla**. Ampiezza nei bordi 0,000. Quiz: primo suono dello scatto a +0,502 s dall'inizio della scheda (scarto 0,002 s, un fotogramma è 0,033 s).
- Le voci Kore vecchie (INTRO1, S1–S4, M1–M4, MF, GL1, RF1) sono quelle della master del 22/11: bordi misurati (alcune sopra 0,03 prima della dissolvenza, ora con dissolvenza di 20/40 ms); non le ho riascoltate una a una.
- Card: scritte di 40 px sulle slide della prof; pillole e glossario a 34–36 px; mappe a 34 px.
- Nelle slide della prof alcune «Parole chiave» con sigle (es. «pH 7 - 8») non hanno la spiegazione scritta accanto: da migliorare.
- Il glossario e il ripasso hanno più schermate per pagina di dispensa (3 righe ciascuna): la dispensa riporta una pagina per gruppo.
- Le pagine degli approfondimenti nella dispensa mostrano l'ultima schermata (tutte le righe).
- Misura del tempo: lavoro iniziato alle 21:52; consegna oltre le 2 ore e mezza per l'attesa delle voci.
"""
open('out/RAPPORTO_REVISIONE.md','w').write(R); print(len(R))
