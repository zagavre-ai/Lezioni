# Controllo N=1 — gonna base a tubo (pp. 6-12), figure: T1_dietro, T1_davanti, T1_sagoma_dietro, T1_sagoma_davanti, T1_cintura, T1_mappa_vv2, T1_sagoma_vv2, T1_strisce

## Metodo e limiti (valgono per tutte le figure di questo file)
- Misure: importato gonnageo.py/gonnafasi.py e ricalcolate le distanze dalle coordinate (cm). Confronto con pdf.txt pp. 6-21.
- Forma: ho sovrapposto il contorno calcolato (campionato come lo disegna figlib) all'originale della prof capovolto e ingrandito 3-4x (PIL, calibrazione sui punti noti dell'originale). Le originali sono piccole (364-577 px): 1 px originale = circa 0,12 cm = circa 1,5 px nella nostra scala, quindi la tolleranza «rette 1,5 px / curve 2 px» NON e' certificabile in modo rigoroso; dove la differenza supera 1 px originale lo scrivo.
- Il disegno della prof e' spesso diverso dal suo stesso testo (vedi «valori dedotti / anomalie»): il testo e' stato seguito, la differenza riportata.
- NON verificato: le voci non sono state ascoltate (solo letto il testo); i colori delle lettere (nella prof alcune grigie, altre azzurre: da noi tutte BLU per brief); il rendering finale nella scena (solo preview.py).
- Correzioni fatte nei moduli di aiuto (usati solo da fig_t1..fig_t4): gonnageo.py (vita retta + profilo del fianco), gonnafasi.py (vita raccordata fase 3 grande svasatura). Anteprime rifatte una alla volta.

## Misure verificate dal codice (dopo le correzioni)
Dietro (A a destra): B=A+18 (UA-3) ok; C=58 ok; BD=23 (23,5-0,5) ok; F1 a 19,5 da A ok (3,5 da F); A1=1,5 sotto A ok; G=punto medio di A1-F1=(13,25;0,75) ok; H=(11,5;18)=punto medio di BD ok; |G1G|=|G2G|=1,5000 (misura lungo la vita, 0,0000 di scarto); |G1G2|=3,000; |GI|=12,000 con I su GH (prodotto vettoriale 0); E1=1 da E ok.
Davanti (A a sinistra): BD=24 ok; F1=19,5 ok; A1=1 ok; G=(9,75;0,5) punto medio ok; |G1G|=|G2G|=1,0000; |GI|=10,000 su GH; E1=1 da E ok.
Cintura: altezza 6 cm ok; lunghezza non ha un numero nel PDF (solo proporzioni).
v.v. -2: rientro 0,5 cm al centro e 0,5 al fianco (come p.10); ripresa invariata.
Strisce: 10 strisce uguali per pezzo (BD/10), numerate 1-10 dal centro al fianco, riga bacino a 18.

## Difetti trovati / corretti / residui, per figura
**T1_dietro, T1_davanti, T1_sagoma_dietro, T1_sagoma_davanti, T1_mappa_vv2, T1_sagoma_vv2, T1_strisce (geometria comune)**
- TROVATO+CORRETTO: G non era il punto medio di A1-F1 (stava 0,2 cm piu' in alto: «bulge» 0,2 inventato); di conseguenza G1/G2 non erano a 1,5 (1,4996/1,5004) e I partiva da un G sbagliato. Ora bulge=0: G e' esattamente il medio, G1/G2 a 1,5000/1,0000, GI 12/10.
- TROVATO+CORRETTO: profilo del fianco F1->D con esponente 1,5 (scarto fino a 0,25 cm = 3 px sul dietro). Rifatto sulla misura del disegno della prof (13 punti misurati a 3x): u^2(1-0,2u)/0,8 dietro, u^2,15(1-0,4u)/0,6 davanti; scarto max 0,05 cm dietro e 0,1 cm davanti dal disegno. E' un VALORE DEDOTTO (nel testo non c'e').
- TROVATO+CORRETTO (voce): nei testi letti comparivano «A1», «F1», «E1» con cifre e sigle attaccate («AF», «BD», «CE», «GH»): ora «A uno», «F uno», «E uno», «A F», «B D», «C E», «G H». Nessuna cifra residua nei say di N=1..4, nessun nome della docente.
- Sovrapposizione con l'originale (dietro/davanti/sagome): dietro entro circa 1 px originale ovunque, tranne le differenze del disegno della prof elencate sotto; sagoma dietro coincide.
- RESIDUO (disegno della prof diverso dal testo, il testo e' stato seguito): A1 nel disegno e' a circa 1,04 cm da A (testo 1,5); F1 dietro disegnato a circa 19,26 (testo 19,5); F1 davanti disegnato a circa 20,1 e RIPRESA DAVANTI disegnata larga circa 3 cm nella sagoma di p.8 (testo 2 cm; nel disegno T4 di p.21 e' 1,8): domanda per la prof; I disegnata a circa 10,9-11,1 cm da G in entrambi (testo 12 e 10); H dietro disegnato a 11,85 (medio = 11,5); il lato A1-C del dietro e' inclinato (~0,6 cm su 58) nel disegno, qui verticale.
- RESIDUO (da decidere): chip e voce riportano risultati calcolati che nel PDF non ci sono (18, 23, 24, 19,5, 12, 10 cm; il PDF dice solo UA-3, 1/2 semicirconferenza -0,5, UA-9...). La regola §8 dice «senza calcoli aggiunti»: la master decide se tenerli. Il 58 e il 53 sono nel PDF.
- RESIDUO: nella voce «il fianco e' curvo da F1 a D, poi dritto» e' una descrizione del disegno, non del PDF (il PDF dice solo «collegandolo poi al fianco nel punto D»).
- RESIDUO: lettere dei punti tutte BLU (nella prof F, G, A, H grigie; le altre azzurre).
**T1_cintura**
- TROVATO+CORRETTO: «6 cm» si sovrapponeva alla scritta lunga «2 x semicirconferenza vita...» (illeggibile). Ora «6 cm» e' dentro il rettangolo, la scritta lunga sotto al rettangolo azzurro.
- TROVATO+CORRETTO: proporzioni: misurate sull'originale rettangolo 475x40 px (11,875:1), distanza al rettangolo azzurro 77 px; prima 68 cm (11,33:1) e distanza 4 cm. Ora lunghezza disegnata 71,25 per altezza 6 e distanza 11,55-5,55. La lunghezza resta SOLO proporzione (nel PDF non c'e' un numero).
- RESIDUO: «6 cm» e la scritta lunga sono aggiunte didattiche (nella prof non ci sono scritte tranne C, A, D, B); le lettere C A D B sono identiche e ben posizionate.
**T1_mappa_vv2**
- TROVATO+CORRETTO: mancava la linea del fondo D1-C1 (nella prof c'e'). Aggiunta in grigio nel passo 4.
- RESIDUO: nel disegno della prof lo scarto sembra circa 1 cm per lato; il testo (p.10) dice 0,5+0,5: seguito il testo. Non e' detto dal PDF se la ripresa si sposta: lasciata ferma. Il «-2» non e' nel testo (solo l'esempio +2 a p.10).
- Lettere: A, B, C, D (grigie) e A1, B1, C1, D1 (blu) tutte presenti, nessuna in piu'.
**T1_sagoma_vv2**: nessun difetto trovato; testi «Gonna 1», «v.v. -2°», «Dietro», «centro dietro DF» identici; contorno grigio esterno come nella prof. Non sovrapposta a 4x (confronto solo visivo).
**T1_strisce**
- TROVATO+CORRETTO: era disegnato un «picco» della ripresa chiusa (linee G1-picco-G2) che nella prof non c'e': la prof ha la ripresa aperta a V. Tolto.
- RESIDUO (domanda): nella prof i due pezzi sono IDENTICI e speculari (stessa ripresa, stessa larghezza); qui sono davanti (24 cm, ripresa 2) e dietro (23 cm, ripresa 3). Non e' dato dal PDF (p.11 senza testo). Decide la master/prof.
- RESIDUO: le cifre 1-10 a 30 px entrano a malapena nelle strisce (strisce larghe circa 29 px, «10» largo circa 34 px): lettura ok ma stretta («9 10 | 10 9» a 3 px). Non si puo' ingrandire senza deformare la scala; scritto qui perche' «>=30 px dove possibile».
- RESIDUO: colori dei numeri (nella prof sfumati tra marrone/grigio/blu) tutti grigi; piccolo riquadro tra i due pezzi a livello bacino non riprodotto.
- Fodera (p.12): nel PDF c'e' solo testo (A1, C1, E2, E3, F2...), nessuna figura: non disegnata (come dichiarato dal disegnatore). Se serve la figura va chiesto: i valori ci sono (3 cm, 0,5 cm).
