# Controllo N=4 — gonna a portafoglio (pp. 19-21), figure: T4_mappa, T4_sagoma

## Metodo e limiti (valgono per tutte le figure di questo file)
- Misure: importato gonnageo.py/gonnafasi.py e ricalcolate le distanze dalle coordinate (cm). Confronto con pdf.txt pp. 6-21.
- Forma: ho sovrapposto il contorno calcolato (campionato come lo disegna figlib) all'originale della prof capovolto e ingrandito 3-4x (PIL, calibrazione sui punti noti dell'originale). Le originali sono piccole (364-577 px): 1 px originale = circa 0,12 cm = circa 1,5 px nella nostra scala, quindi la tolleranza «rette 1,5 px / curve 2 px» NON e' certificabile in modo rigoroso; dove la differenza supera 1 px originale lo scrivo.
- Il disegno della prof e' spesso diverso dal suo stesso testo (vedi «valori dedotti / anomalie»): il testo e' stato seguito, la differenza riportata.
- NON verificato: le voci non sono state ascoltate (solo letto il testo); i colori delle lettere (nella prof alcune grigie, altre azzurre: da noi tutte BLU per brief); il rendering finale nella scena (solo preview.py).
- Correzioni fatte nei moduli di aiuto (usati solo da fig_t1..fig_t4): gonnageo.py (vita retta + profilo del fianco), gonnafasi.py (vita raccordata fase 3 grande svasatura). Anteprime rifatte una alla volta.

## Misure verificate
Lunghezza finita 53 (58-5): fondo a y=53, rettangolo rosso a 58, cioe' 5 cm sotto ok (nel disegno della prof il rettangolo e' a circa 5,1 cm: il disegnatore aveva scritto «~4 cm», in realta' coincide col testo). Fianco dritto D(24;18)->(24;53). D1 = D sollevato di 0,5 = (−AC;52,5) ok.
AC: nel PDF e' la distanza da A al centro della ripresa (G). Prima era la sola differenza di ascissa (9,75); ora e' la lunghezza del segmento A1-G = 9,7628 cm (misurata lungo la vita). C e D usano questa misura; la vita rimodellata a specchio parte da A1 e sale verso sinistra con la stessa pendenza di A1-F1 (specchio della retta), arrivando a C' = (−9,7628; 0,4993). Valori costruiti dalla formula.
## Difetti trovati / corretti / residui
- TROVATO+CORRETTO: AC valeva 9,75 (differenza di ascisse) invece della lunghezza del segmento A1-G (9,7628): scarto 0,013 cm > 0,001.
- TROVATO+CORRETTO: la linea della vita «rimodellata a specchio» era orizzontale e nera da C ad A (nella prof e' piena, grigia, sale a sinistra come lo specchio della vita; il tratteggio rosso C-A orizzontale resta). Ora e' lo specchio vero e il bordo sinistro sale fino al nuovo angolo C' (nel disegno della prof l'angolo sta circa 0,55 cm sopra il punto C: coincide).
- TROVATO+CORRETTO: mancava il lato tratteggiato rosso D-E (24; 18->58) del rettangolo (nella prof ci sono due tratteggi verticali a destra: vecchio fianco D-E1 e lato D-E). Aggiunto, disegnato sotto al tratto pieno.
- TROVATO+CORRETTO (voce): «segmento AC» -> «segmento A C».
- Fianco davanti: dopo la correzione del profilo (gonnageo) la curva F1->D e' entro circa 1 px originale dal disegno della prof; la ripresa e' 2 cm, come nel disegno di p.21 (1,8) e nel testo.
- Lettere: C, A, B, D, D1 identiche; «centro davanti» (mappa) e «Gonna 1c», «sormonto del portafoglio DF» (sagoma) identiche. Nessuna scritta in piu'.
- RESIDUO (anomalia materiale): il testo dice «due riprese davanti» (p.19), la figura ne mostra una; B/A/C/D hanno significato diverso da N=1 (riportati come nel disegno).
- RESIDUO: nella voce di passo 2 «la lunghezza finita e' cinquantatré centimetri»: e' nel PDF; «5 cm di accorciamento» pure. Cintura (p.21): solo testo, nessuna figura, non disegnata.
- Nota: il rapporto_t4.md del disegnatore dice «AC = 9,75 cm»: ora 9,7628 (non l'ho modificato).
