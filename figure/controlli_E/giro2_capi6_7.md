# Controllo 2 · capo6, capo6_dietro, capo7
Metodo: overlay 4x (confronta.py), crop 2,5–4x sui punti critici, profili di pixel su tacche e punte. 1 vb px ≈ 2,13 px a 4x (capo6), 2,18 (dietro), 1,96 (capo7). viewBox: tutte le figure dentro.

## capo6 (davanti) — NON PASSA
Corretti: gobba H1–C, tacca a staffa a sinistra (A-area), bordo destro; rette e curve ok entro ≤2 vb; nessuna linea mancante/in più.
Residui:
1. Tacca sul bordo sinistro della gamba, livello E (4x ≈ x225, y1273–1282; vb ≈ x105, y598–601): nell'originale è una tacca a U rientrante verso destra (≈10 px a 4x = ~4,7 vb larga, ~4 vb alta, lati sopra/sotto). Nell'SVG c'è solo un'interruzione della linea, senza i tre lati. Scarto ~5 vb.
2. Punta del «davanti fianco» (4x x2260, y≈1660): l'originale arriva a y1660, l'SVG a y1645 → SVG corta di ~15 px 4x ≈ 7 vb (al netto del blur ~4–5 vb). Sopra tolleranza (punta ancora troncata).
Tacche C, D, E (destra), tacche sui pezzi (fianco, bottoniera, controtasche): ok.

| Originale | SVG | ok |
|---|---|---|
| A1 B1 A F B H G H1 C I D E | idem | ok |
| Mappa di trasformazione | idem | ok |
| Sagoma del davanti | idem | ok |
| Pantalone 1e / davanti (2 righe) | idem | ok |
| Sagoma della cintura | idem | ok |
| Sagome delle bottoniere dx e sx | idem | ok |
| Sagoma del davanti fianco | idem | ok |
| Sagoma della controtasca | idem | ok |
| Sagoma della controtasca interna | idem | ok |
| DF ×4 (bottoniera, fianco, controtasca, interna), ruotati −90° | 4 DF ruotati −90° | ok |

## capo6_dietro — NON PASSA (marginale)
Corretti: 4 linee interne ora presenti (controtasca, controtasca interna, 2 tratti paramontura); filo del fianco ok; bordo sinistro attorno a H1 ok; «E1» «F1» due testi ok; «Pantalone 1e / dietro» dimensioni ok (misurate: bbox testo entro 1 px a 4x); DF ruotati e in posizione (incluso DF accanto ai cinturini); punta fianco dietro ok; contorni e curve entro ≤2 vb.
Residui:
1. Tacche della mappa (bordo F1–G a y≈312 4x/x≈296: l'originale ha un rigonfiamento a destra di ~5–7 px 4x, l'SVG è dritto; tacca sx a ≈(116,498) 4x: orig ~12 px, SVG ~3 px; tacca dx a ≈(466,498) 4x: orig ~6 px, SVG ~3 px). Profondità sottostimata di ~2,5–3 vb. Appena sopra tolleranza; il resto delle tacche (D, G, pezzi) coincide.

| Originale | SVG | ok |
|---|---|---|
| A1 B1 A F B E1 F1 E H1 H G I C L D | idem (E1, F1 separati) | ok |
| Mappa di trasformazione | idem | ok |
| Sagoma del dietro | idem | ok |
| Pantalone 1e / dietro | idem | ok |
| Sagome della paramontura interna (2 righe) | idem | ok |
| Sagoma dei cinturini | idem | ok |
| Sagoma della controtasca | idem | ok |
| Sagoma della controtasca interna | idem | ok |
| Sagoma del fianco dietro (2 righe) | idem | ok |
| DF ×7 ruotati −90° (2 paramontura, 1 cinturini, dietro, controtasca, interna, fianco) | 7 DF ruotati | ok |

## capo7 — PASSA
Punte delle due pince: SVG entro 2–3 px a 4x (≈1–1,5 vb) dall'originale. Tacche (8 sul fianco/inforcatura, 2 sul pezzo) coincidono (≤2 vb). Contorni, curve e linea DF ok. Nessuna linea mancante/in più.

| Originale | SVG | ok |
|---|---|---|
| Mappa di trasformazione / del davanti e dietro uniti | idem (2 righe) | ok |
| Sagoma del davanti / e del dietro | idem | ok |
| Sagoma della cintura (ruotata −90°) | idem | ok |
| Sagoma della cavigliera | idem | ok |
| Pantalone 1f | idem | ok |
| DF (ruotato −90°) | idem | ok |

Nota: il rilevatore automatico di bordi era troppo rumoroso (originale sfocato), valori da ispezione visiva e profili di pixel. Non verificato: colori di riempimento (l'originale del dietro ha pezzi azzurri, l'SVG grigio) — fuori criterio.
