# Controllo proporzioni immagini · 28/12 · Economia Lez. 8

Metodo: campionamento a 0,5 fotogrammi/s dei video consegnati (sha256 verificato dopo la ricomposizione dei pezzi), abbinamento di ogni acquerello originale (`scambio/<tag>/img/*.png` sul ramo voci, tutti 1376×768, L/A = 1,792) ai fotogrammi con feature SIFT e stima affine (RANSAC, almeno 15 inlier): il rapporto fra le scale orizzontale e verticale misura lo stiramento. Validato sul video di Economia 5, dove segnala correttamente la copertina stirata (scarto +65%). Tolleranza: 3%.

Video controllati: Parte1 v2

| Immagine | Parte (file) | L/A originale | L/A nel video | Scarto % | fotogrammi | t (s) | inlier max | Esito |
|---|---|---|---|---|---|---|---|---|
| IMG_L8_A1 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.792 | +0.00 | 23 | 224–268 | 338 | OK |
| IMG_L8_A2 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.791 | -0.03 | 23 | 556–600 | 380 | OK |
| IMG_L8_A3 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.790 | -0.10 | 25 | 986–1034 | 252 | OK |
| IMG_L8_A4 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.791 | -0.04 | 23 | 1418–1462 | 403 | OK |
| IMG_L8_A5 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.791 | -0.03 | 22 | 1874–1916 | 259 | OK |
| IMG_L8_A6 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.791 | -0.04 | 22 | 2392–2434 | 392 | OK |
| IMG_L8_A7 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.790 | -0.07 | 18 | 3184–3218 | 263 | OK |
| IMG_L8_B6 | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.786 | -0.29 | 15 | 2538–2566 | 126 | OK |
| IMG_L8_COP | Economia_Lez8_Parte1_1080p_v2 | 1,792 | 1.795 | +0.21 | 10 | 16–34 | 336 | OK |

**Esito: 9 comparse di immagini controllate, 0 deformate (scarto > 3%). Video non toccato.**


Non verificato: la copertura è quella del campionamento a 0,5 fotogrammi/s (scene più brevi di 2 s non campionate); l'abbinamento è per contenuto, non guarda il taglio (contain/bordi) ma solo la proporzione; nessun controllo di nitidezza.
