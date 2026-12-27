# Controllo N=3 — gonna fantasia, grande svasatura (pp. 16-18), figure: T3_fase1, T3_fase2, T3_fase3

## Metodo e limiti (valgono per tutte le figure di questo file)
- Misure: importato gonnageo.py/gonnafasi.py e ricalcolate le distanze dalle coordinate (cm). Confronto con pdf.txt pp. 6-21.
- Forma: ho sovrapposto il contorno calcolato (campionato come lo disegna figlib) all'originale della prof capovolto e ingrandito 3-4x (PIL, calibrazione sui punti noti dell'originale). Le originali sono piccole (364-577 px): 1 px originale = circa 0,12 cm = circa 1,5 px nella nostra scala, quindi la tolleranza «rette 1,5 px / curve 2 px» NON e' certificabile in modo rigoroso; dove la differenza supera 1 px originale lo scrivo.
- Il disegno della prof e' spesso diverso dal suo stesso testo (vedi «valori dedotti / anomalie»): il testo e' stato seguito, la differenza riportata.
- NON verificato: le voci non sono state ascoltate (solo letto il testo); i colori delle lettere (nella prof alcune grigie, altre azzurre: da noi tutte BLU per brief); il rendering finale nella scena (solo preview.py).
- Correzioni fatte nei moduli di aiuto (usati solo da fig_t1..fig_t4): gonnageo.py (vita retta + profilo del fianco), gonnafasi.py (vita raccordata fase 3 grande svasatura). Anteprime rifatte una alla volta.

## Misure verificate
Stessa base di N=2 (riprese 2,5). Chiusura totale: rotazione 11,89° attorno a I; dopo la rotazione G1' e G2 distano 0,060 cm (gambe di ripresa diseguali per 0,06 cm, come in N=2): trascurabile ma non nulla, il punto e' stato assorbito nella vita raccordata.
## Difetti trovati / corretti / residui
- TROVATO+CORRETTO (T3_fase3): la vita aveva uno spigolo visibile di circa 12° dove si incontrano le due parti (il disegnatore l'aveva segnalato come «non lisciato»); la prof disegna la vita come linea armonica unica (ho misurato il suo bordo superiore: arco lieve, circa 0,5 cm di incavo rispetto alla corda A1-F1'). Ora la vita e' una curva A1 -> punto medio spostato di 0,5 cm -> F1'. 0,5 cm = VALORE DEDOTTO dal disegno.
- Fase 2: la prof non disegna la posizione di partenza: fantasma tratteggiato e perno rosso sono aggiunte didattiche (dichiarate). Parti combacianti sulla gamba di ripresa come nel disegno.
- Fase 1 uguale a N=2: stesse differenze di disegno (vita quasi piana nella prof).
- Fase 3: «Gonna 1b», «Dietro DT», «centro dietro DF» identiche alla prof; fondo raccordato con curva da 3 punti (forma stimata).
- Cintura (p.18): solo testo nel PDF, nessuna figura: non disegnata. L'altezza della cintura finita e' 3 cm / rettangolo 6 cm (testo), lunghezza = doppio della semicirconferenza vita: l'unica figura della cintura e' in N=1 (T1_cintura).
- Voce: nessuna cifra/nome; coerente con i chip.
