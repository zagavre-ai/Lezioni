## Correzioni 28/12 (immagini) · verifica delle immagini segnalate come deformate

**Esito: nessuna immagine è deformata. Video `_vN` non toccato, nessuna ricodifica, nessuna voce nuova.** Il controllo B2 (bbox del contenuto non bianco) e il mio controllo precedente (SIFT, scarti −0,4…+0,3 %) davano risultati opposti; ho ripetuto la misura con tre metodi indipendenti e con confronto visivo.

### Perché il B2 segnala −8…−58 %
Gli acquerelli originali (1376×768, margine bianco) contengono macchie pallide isolate lontane dal soggetto (puntini, schizzi di pioggia, aloni di colore sopra la soglia 240–250). Il bbox del «non bianco» dell'originale risulta quindi molto più grande del soggetto vero, mentre nel video, ridimensionato e ricompresso, quelle macchie scompaiono: il rapporto L/A del bbox cambia anche senza alcuno stiramento. Prova: sulla stessa coppia originale/fotogramma, lo scarto di L/A del bbox è −14,4 % con soglia 250, −14,6 % con 240 e **+0,4 %** con soglia 225 (lez02 A1); −8,8 % / −8,3 % / **−0,3 %** (lez02 A2).

### Metodo e misure
1. Fotogrammi esatti estratti dai video consegnati (lez02 P1 v1, sha256 65af047d…, P2 v2; lez06 P1/P2 `_v2`, sha256 43ee4a6f… per P1); riquadro ritagliato e messo accanto all'originale ridimensionato in proporzione (pannelli in `prove_immagini_28-12/`, guardati uno per uno: stesso soggetto, stesse proporzioni, nessun ritaglio, immagine intera con margine bianco = contain).
2. Template matching (NCC) tra l'originale (parte centrale) e il fotogramma, con ricerca di scala x e y indipendenti (passo 1 %): la scala x e la scala y migliori coincidono.
3. bbox con soglia 225 (senza le macchie) e SIFT del controllo precedente: concordano.

| Immagine | scena (t) | scala x | scala y | NCC | scarto L/A | deformata |
|---|---|---|---|---|---|---|
| IMG_COPERTINA | P1 0:25 / 0:45 (frame 25 s) | 0,305 | 0,305 | 0,996 | 0,0 % | no (riquadro ~196×209 = solo il soggetto; l'immagine intera è ~422×236) |
| IMG_T01 | P1 4:40 (280 s) | 0,441 | 0,441 | 0,980 | 0,0 % | no (pannello verticale 600×740: immagine contain, soggetto 205×325 con proporzioni originali) |
| IMG_T03 | P1 21:10 (1270 s) | 0,438 | 0,443 | 0,930 | −1,0 % (passo griglia) | no |

Ho misurato con lo stesso NCC anche un fotogramma per ogni immagine di tutte le Parti di queste lezioni (lez02 P1: copertina, A1–A5; lez02 P2: A1–A7; lez06 P1: copertina, T01–T05; lez06 P2: T01–T08): scarto massimo ±2 % (precisione della griglia 1 %), NCC 0,92–0,998. Le misure basse (NCC 0,42–0,55: lez02 P1 A2 a 1180 s, lez02 P2 A1/A3/A5 all'inizio scena, lez06 P1 «T07»/«T08») erano fotogrammi in dissolvenza o falsi abbinamenti SIFT (8 inlier): rimisurate su un fotogramma a regime (A2 0,965; P2 A1 0,977, A3 0,922, A5 0,983).

### Non verificato
Un fotogramma per immagine (più i campioni SIFT a 0,5 fps del controllo precedente), non ogni fotogramma. Immagini piccole (non bloccante, non toccato): la copertina occupa ~422×236 px (soggetto ~200 px) e negli approfondimenti con pannello verticale l'immagine è larga come il pannello (≈600 px) ma bassa; il ridimensionamento in proporzione è corretto, solo piccolo. Dispensa e PDF mappe non toccati.
