# Rapporto controllo vettoriale (controllore separato)
Metodo: esito.json + diff_*.png + montaggio originale/SVG/diff a vista + confronto testi (_testi.json, grep <text>) + test di taglio dei testi sul viewBox. Nessun file modificato, nessun render rifatto.

## BLOCCANTI
1. **gradi**: tabella spostata/deformata in verticale. Le righe SVG partono a y=30,4 (intestazione arancione) invece di y≈8–30; Unità 68,5–113,5 invece di 30–68; Davanti 113,5 invece di 68. Le righe sotto sono +22 px; **«Totale» (y299–313) e «Semicirconf.» (y322–336, con –2…+10) cadono fuori dal viewBox 305 e non si vedono**. Testi corretti, geometria sbagliata.
2. **antrop**: scritte troncate dal viewBox (corpo carattere troppo grande, x<0 o >660): «Una unità antropometrica» (x−46..148), «rappresenta la testa» (−2..148), «rappresentano la parte» ×2 (−23..148 a y406; 527..699 a y169), «superiore del corpo» (527..675). Titolo «Tavola antropometrica» sale a y−3. Servono corpo più piccolo (originale ≈14 px) o viewBox più largo.
3. **s17_5**: i due blocchi di testo («Per il davanti: / Garamond Premier / 3 unità per lo scollo / 4 unità per il petto / 3 unità per l’ascella» a x148 e «Per il dietro: / Per il dietro: / … le spalle / …» a x2196) stanno **fuori dal viewBox 660..2220**: quello a sinistra non si vede, quello a destra è tagliato. Testo identico all’originale (anomalie riprodotte). Allargare il viewBox a ≈148..2660. In più: **linea orizzontale in più** tra le due righe di numeri (y≈1238 svg, x≈700–2100, entrambe le figure): nell’originale non c’è. Il «10» è reso più piccolo (corpo ridotto) – minore.
4. **s26_4**: seconda riga delle didascalie tagliata in basso (testo y255–270, viewBox alto 265): «a giro corte.», «a raglan corte.», «(a chimono) lunga.» appaiono dimezzate. Font sans al posto del serif dell’originale (minore).

## MINORI / OK
| Componente | Esito | Note |
|---|---|---|
| prop_a | OK | testi identici (virgola decimale, come originale); righe orizzontali ±1 px orig. a x420–453,y384–434 e x4–92,y306–330; font etichette sans vs serif |
| prop_b | OK | testi identici; offset ~1 px su 2 righe |
| stat | OK | 130 testi identici; offset righe ≤1 px |
| calib | OK | testi identici (50,4 / +2,4 … +6,6, segni –); cornice sup. ±1 px (y6–11) |
| vest | OK | testi identici; bordi tabella ±1 px (y12–16, x6–7) |
| dirette | OK | testi identici; riga y88–92 spostata ~1 px (x145–313, 378–568); p99 o→m 170 dovuto a bordo sinistro x8–14 (~1 px), nessuna linea mancante vista |
| indir | OK | l’originale (AI-upscale) ha scritte deformate («semiciconferenza», «seno» illeggibile nelle righe 1,2,4): l’SVG riporta il testo corretto. Intestazione piatta invece di sfumata. Non ho verificato 1:1 i bordi (immagine 4,6×) oltre al diff a vista |
| vest34 | OK | testi identici (virgola); bordi ±1 px |
| vest2 | OK | **anomalia riprodotta**: decimali con punto (–0.1, –0.05, +0.05, +0.1) e «vestibilità/Unità» ok; intestazione arancione piatta vs sfumata |
| strips_s16 | OK (minore) | **anomalie riprodotte**: «1 2 3 4 5 6 7 8 9 9 10» e «1 3 4 5 6 7 8 9 10». Bassa % di coincidenza solo per spessore/sfumatura delle linee verticali (originale grigio morbido, SVG più scuro); contorni scollo/giro manica entro 2 px |
| s18_ex1 | OK (minore) | testi identici (0,05 ×20, +0,15°/+0,2°…, «Esempio 1: v.v. +1°»); giro manica centrale ~1,7 px orig. di scarto; leggeri offset verticali righe numeri/parentesi (≤2 px) |
| s18_ex2 | OK (minore) | **anomalia riprodotta**: 0,25 su 15 colonne e poi 6 7 8 9 10 senza 0,25; testi identici; offset ≤2 px nelle parentesi |
| body_front | OK (indicativo) | 6 pallini numerati ok; nastri punteggiati resi come fasce piene (tono); sagoma ~1–3 px sul lato destro (blu = bordo mancante) |
| body_back | OK (indicativo) | 8 numeri ok; linee punteggiate più scure dell’originale |
| s15_4 | OK | 3 scritte identiche; contorni a ~1 px |
| s22_3 / s22_4 | OK | tutte le aliquote identiche (0,2 0,35 0,15 / 1,0 1,75 0,75) e didascalie; «0,35» a sinistra tagliato come nell’originale; sottolineatura/trattino di qualche etichetta in basso a sinistra mancante (≤2 px, minore) |
| s25_4 | OK | nessuna scritta nell’originale; contorni e cuciture entro 1–2 px |
| s30_4 | OK | numeri 1–4 + «Esempi di colletti con revers.» identici; tratti entro soglia |

## Anomalie riprodotte (non difetti)
strips_s16 numerazione «9 9» e «1 3 4…»; s17_5 «Garamond Premier» e doppio «Per il dietro:» e numerazione 1 2 3 / 1…10; vest2 decimali col punto; s26_4 «Chimono»; antrop «Una unità…», «Cinque unità». s18_ex2 «0,25» mancante da colonna 16 in poi.

## NON verificato
- Misura numerica per componente oltre agli esito.json (nessun render rifatto); confronto a occhio su montaggi ridotti, non a 4× su tutta la figura per le illustrazioni grandi (strips, s17_5, s18).
- Illustrazioni a toni (body_*, antrop foto, kimono/drago): solo contorno a vista; il kimono è molto frastagliato nel diff (indicativo).
- Font: serif dell’originale vs sans dell’SVG non misurato.
- Ghosting/artefatti dell’originale in s17_5 (ultime 3 strisce a destra, «11 2 3» sbiadito): non riprodotti, si assume scelta voluta.
