# Verifica capo5.svg (controllo separato, pagina 21 a 4x)

Esito: OK con difetti minori (nessuno bloccante).

Misure (rese cairosvg 2880x1620 vs hi-21.png, distanza di contorno tra maschere):
- Sagome azzurre: scarto massimo 2,9 px, p99 ≤ 1 px. Entro 2 px sul 99,9% dei punti. OK.
- Contorni grigi delle mappe e dei pezzi: p99 1–3,7 px. Il massimo 5–8 px cade sui testi e sulle punte dei lati, dove l'originale e sfocato. Rette entro 1,5 px, curve entro 2 px nella maggior parte dei punti.
- Colori e spessori: inchiostro grigio e azzurro uguali (darkness totale 531 vs 519 e 414 vs 401). OK.
- Scritte: 59 testi nel SVG. Elenco originale = SVG, nessuna mancante e nessuna in piu: 2 "Mappa di trasformazione", "Sagoma del davanti", "Sagoma delle bottoniere", "Sagoma della paramontura della tasca", "Sagoma della controtasca", "Sagoma del sacco tasca piccolo/grande", "Sagoma dei passanti", "Sagoma del taschino" (x2), "Sagoma del dietro", "Seconda trasformazione della baschina (in due pezzi)", "Sagoma della baschina (intera)", "Pantalone 1d davanti/dietro", 11 "DF", lettere davanti B H I E E1 G D D1 N A F C C1 (13), lettere dietro A B C C1 E F D D1 (8). Identiche lettera per lettera.
- Struttura: nessun <image>, viewBox 0 0 2880 1620 giusto, XML valido (xmllint), figura non tagliata. Esclusa la prosa del PDF (non e parte della figura).

Difetti:
1. (bassa) Lettere dei punti sulla mappa del davanti (zona x 1920-2150, y 40-240) e del dietro: corpo 22 px, circa 30% piu grandi dell'originale (area ciano 1663 vs 1282 px). Posizioni corrette.
2. (bassa) Didascalie in Figtree sans, l'originale e serif a lastra grigio chiaro. Larghezza simile (es. "Mappa di trasformazione" davanti x 1925-2299 vs 1932-2297); font diverso per scelta del kit.
3. (bassa) Baschina in due pezzi (x 1600-1900, y 1100-1330): contorno fino a 10,8 px dall'originale solo sul testo; il disegno e entro 2,7 px p99.

Non verificato: confronto a mano punto per punto di ogni curva (solo maschere e ritagli ingranditi di mappa davanti e baschina); mappa del dietro e colonna destra guardate solo sulle misure, non a ritaglio.
