# Verifica capo3.svg (pagina 14) — controllore separato

Esito: **OK** (nessun difetto bloccante; 4 minori).

Misure (resa SVG 2880 px vs hi-14.png, distanza dei contorni, soglia grigio/blu e rosso):
- Contorni delle 6 figure: p99 della distanza 1,4–3,1 px (le code oltre 2,5 px sono solo vicino alle lettere). Rette entro 1,5 px, curve entro 2 px: OK.
- Lato destro alto della mappa del dietro (x≈1996–2008, y 780–1110): coincide pixel per pixel (±1 px).
- Tratteggi rossi: stesso numero di trattini (29/29, 116/118, 32/32, 115/118), scarto max 1–1,4 px (p95). Colore SVG un poco più saturo (#ec878e).
- Riempimento sagome identico (242,197,91 BGR). Spessori: contorno 1,6, rosso 1,8, linee interne 1,0–1,1: visivamente uguali.
- Sagome: contorni coincidenti (scarto ≤1,4 px p99).
- Nessun `<image>`, viewBox 2880x1620, XML valido (xmllint), nessuna figura tagliata (inchiostro x 564–2316, y 737–1551).

Scritte (tutte presenti, nessuna mancante né in più):
- Davanti e dietro, prima fase: A B C D E F; mappa: A A1 B C C1 D1 D E F F1; sagome: «Pantalone 1b davanti/dietro», «DF» (verticale), didascalie identiche all'originale lettera per lettera.
- D, F, DF del dietro: presenti e al posto giusto.

Difetti:
1. (minore) Punta della pince, mappa del dietro, ≈(1925, 822): 2 px più alta dell'originale. Al limite dei 2 px.
2. (minore) Corpi delle scritte raddoppiati rispetto all'originale (lettere ≈11 px → 22 px, didascalie ≈15 → 22). Le «Pantalone 1b» (22 px) NON sovrastano le linee: restano ≥50 px dal contorno; solo la linea centrale grigia sottile (1,1) passa dietro il testo, come nell'originale. Accettabile.
3. (minore) Etichette grandi toccano le linee: «C1» davanti (≈1042,1180) sfiora il contorno; «B» dietro prima fase (≈1608,1143) sfiora il tratteggio; «A1»/«C1» dietro vicino al contorno. Nessuna copre una linea.
4. (minore) Font Figtree al posto del carattere serif sfocato dell'originale; colori rosso leggermente più saturi.

Non verificato: confronto lettera per lettera fatto a vista sui ritagli (nessun OCR); posizione di ogni etichetta misurata solo a vista (scarto ≲3 px); pince del davanti controllata solo via distanza contorni, non con ritaglio a parte.
