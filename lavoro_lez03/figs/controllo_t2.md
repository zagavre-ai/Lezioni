# Controllo N=2 — gonna fantasia, piccola svasatura (pp. 13-15), figure: T2_fase1, T2_fase2, T2_fase3

## Metodo e limiti (valgono per tutte le figure di questo file)
- Misure: importato gonnageo.py/gonnafasi.py e ricalcolate le distanze dalle coordinate (cm). Confronto con pdf.txt pp. 6-21.
- Forma: ho sovrapposto il contorno calcolato (campionato come lo disegna figlib) all'originale della prof capovolto e ingrandito 3-4x (PIL, calibrazione sui punti noti dell'originale). Le originali sono piccole (364-577 px): 1 px originale = circa 0,12 cm = circa 1,5 px nella nostra scala, quindi la tolleranza «rette 1,5 px / curve 2 px» NON e' certificabile in modo rigoroso; dove la differenza supera 1 px originale lo scrivo.
- Il disegno della prof e' spesso diverso dal suo stesso testo (vedi «valori dedotti / anomalie»): il testo e' stato seguito, la differenza riportata.
- NON verificato: le voci non sono state ascoltate (solo letto il testo); i colori delle lettere (nella prof alcune grigie, altre azzurre: da noi tutte BLU per brief); il rendering finale nella scena (solo preview.py).
- Correzioni fatte nei moduli di aiuto (usati solo da fig_t1..fig_t4): gonnageo.py (vita retta + profilo del fianco), gonnafasi.py (vita raccordata fase 3 grande svasatura). Anteprime rifatte una alla volta.

## Misure verificate
Base = dietro di N=1 con ripresa 2,5: |G1G|=|G2G|=1,25 (come N=1: vita retta, G medio di A1-F1); I a 12 da G su GH. Fondo allargato: fianco dritto D->E (E=(0;58), 23 cm di bacino), vecchia linea D->E1 tratteggiata rossa. Linea parallela al centro: verticale da I a R=(x_I;58) ok.
Rotazione parte 2 attorno a I: angolo di chiusura totale = 11,89° (dalle due gambe della ripresa), metà = 5,945° (T2). Distanza G1'-G2 dopo la mezza chiusura = 1,2528 cm (1,25 teorici): scarto 0,003 cm dovuto al fatto che le gambe |IG1|=12,035 e |IG2|=12,095 non sono uguali (I sta su GH, non sulla perpendicolare alla vita). E' una conseguenza della costruzione della prof, non un errore; lo segnalo perche' supera 0,001.
## Difetti trovati / corretti / residui
- Eredita le correzioni di gonnageo.py (G medio, fianco).
- Sovrapposizione fase 2 con l'originale (3x): parte 1 combacia sul centro e sul bordo superiore; la parte 2 ruotata e' circa 1,0 cm piu' a sinistra in fondo del disegno della prof (~1,3° di rotazione in piu'): l'angolo qui e' calcolato (non dato dal PDF) -> VALORE DEDOTTO, la prof l'ha disegnato a mano. Nel disegno della prof anche la ripresa e' di circa 0,9 cm piu' verso il fianco e la linea parallela al centro e' inclinata come il suo centro (~0,6 cm su 58): residui del disegno, non corretti.
- Fase 1: nel disegno della prof la vita e' quasi piana (F1 solo ~0,45 cm sopra A1); qui come in N=1 (1,5 cm dal testo). Anomalia disegno/testo.
- Fase 3: contorno e fondo raccordato coincidono con la prof entro circa 1 px originale in alto/centro, fondo a sinistra circa 1 cm piu' basso/sinistra (stessa causa dell'angolo). Dicitura «Gonna 1a», «Dietro DT», «centro dietro DF»: identiche; in fase 1 e 2 «2», «1», «centro dietro DF» identiche, nessuna scritta in piu' o in meno.
- Aggiunte didattiche (non nella prof): fantasma tratteggiato della posizione iniziale e perno rosso. Dichiarate.
- Voce: nessuna cifra, nessun nome; frasi coerenti con i chip. Anomalia: il PDF scrive «centro dietro DT», il disegno «centro dietro DF» (riportato come disegnato, Dietro DT + centro dietro DF).
- Non disegnato (come dichiarato): davanti (il PDF cita «centro davanti» senza figura).
