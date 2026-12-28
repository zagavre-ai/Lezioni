# Controllo proporzioni immagini · 28/12 · Economia Lez. 7

Metodo: campionamento a 0,5 fotogrammi/s dei video consegnati (sha256 verificato dopo la ricomposizione dei pezzi), abbinamento di ogni acquerello originale (`scambio/<tag>/img/*.png` sul ramo voci, tutti 1376×768, L/A = 1,792) ai fotogrammi con feature SIFT e stima affine (RANSAC, almeno 15 inlier): il rapporto fra le scale orizzontale e verticale misura lo stiramento. Validato sul video di Economia 5, dove segnala correttamente la copertina stirata (scarto +65%). Tolleranza: 3%.

Video controllati: Parte1 v2

| Immagine | Parte (file) | L/A originale | L/A nel video | Scarto % | fotogrammi | t (s) | inlier max | Esito |
|---|---|---|---|---|---|---|---|---|
| IMG_A1_vetrina | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.789 | -0.15 | 25 | 322–370 | 235 | OK |
| IMG_A2_mezzi | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.789 | -0.14 | 26 | 794–844 | 217 | OK |
| IMG_A2_restauro | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.789 | -0.16 | 22 | 1252–1294 | 334 | OK |
| IMG_A3_team | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.789 | -0.12 | 23 | 1668–1712 | 303 | OK |
| IMG_A4_sfilata | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.790 | -0.11 | 25 | 2022–2070 | 348 | OK |
| IMG_A5_digitale | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.786 | -0.34 | 22 | 2542–2584 | 95 | OK |
| IMG_A6_personalizza | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.789 | -0.15 | 24 | 3056–3102 | 183 | OK |
| IMG_COPERTINA | Economia_e_marketing_moda_Lez07_Parte1_1080p_v2 | 1,792 | 1.794 | +0.15 | 29 | 16–72 | 163 | OK |

**Esito: 8 comparse di immagini controllate, 0 deformate (scarto > 3%). Video non toccato.**


Non verificato: la copertura è quella del campionamento a 0,5 fotogrammi/s (scene più brevi di 2 s non campionate); l'abbinamento è per contenuto, non guarda il taglio (contain/bordi) ma solo la proporzione; nessun controllo di nitidezza.
