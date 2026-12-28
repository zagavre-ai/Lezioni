# STATO · Supporto D · capi 1–5 (27/12/2026)

Tutti i cinque capi sono disegnati in SVG vettoriale (nessun `<image>`, scritte `<text>` in Figtree) e **controllati da un agente separato**. Dettagli in `capoN_controllo.md` (disegnatore) e `capoN_verifica.md` (controllore).

| Capo | File | Pagine | Esito del controllo separato |
|---|---|---|---|
| 1 Base | capo1.svg (p7 a y=0, p8 a y=1620) | 7–8 | Ricontrollo «quasi OK»; 3 ritocchi finali (punta pince dietro, filo dietro, tacca) fatti e guardati **solo a vista**, senza nuovo controllo separato |
| 2 Pinces | capo2.svg | 11 | OK con residui bassi |
| 3 Zampa | capo3.svg | 14 | OK, difetti minori |
| 4 Palazzo | capo4.svg (p17 a y=0, p18 a y=1620) | 17–18 | OK con residui minori |
| 5 Jeans | capo5.svg | 21 | OK con difetti minori |

## Cosa è stato ridisegnato e cosa no
- Solo figure di cartamodello. Figurino, «Plat» e «Rappresentazione dei volumi» no (illustrazioni): da confermare con la master.
- La cintura non ha una figura propria nei capi 2, 3, 5 (c'è solo testo): niente da disegnare. Nel capo 1 è disegnata.

## Limiti dichiarati (valgono per tutti)
- Le figure originali sono raster sfocati: il rispetto stretto di 1,5 px (rette) e 2 px (curve) **non è dimostrabile**. Scarti misurati: p95 circa 1 px; massimi locali 2–4,5 px, quasi sempre vicino a sigle, incroci o estremi.
- **Scritte:** testo identico lettera per lettera; carattere Figtree al posto del serif dell'originale; corpi vicini all'originale, quindi in alcune figure sotto i 22 px del brief (sigle 11–17 px nell'originale). Nessun OCR (tesseract assente): letture a vista.
- Tratteggi rossi: fasi sfalsate fino a circa 3–5 px in alcuni punti (capi 2 e 4).
- Residui noti: capo 1 zona G/G3 e tratto verticale da G4 non ricostruito; capo 2 tick grigio a (1198,782); capo 3 punta pince dietro 2 px; capo 4 forbici e angolo D arrotondati; capo 5 due puntini sulla linea G, lettere dei punti ~30% più grandi.
- Non verificato in browser: resa controllata con cairosvg.

## Anomalie per la master
- Capo 3 (zampa): il testo della prof nelle sagome dice «Pantalone 1b». Riportato identico, non corretto.
