# Controllo proporzioni immagini · 28/12 · Economia Lez. 6

Metodo: campionamento a 0,5 fotogrammi/s dei video consegnati (sha256 verificato dopo la ricomposizione dei pezzi), abbinamento di ogni acquerello originale (`scambio/<tag>/img/*.png` sul ramo voci, tutti 1376×768, L/A = 1,792) ai fotogrammi con feature SIFT e stima affine (RANSAC, almeno 15 inlier): il rapporto fra le scale orizzontale e verticale misura lo stiramento. Validato sul video di Economia 5, dove segnala correttamente la copertina stirata (scarto +65%). Tolleranza: 3%.

Video controllati: Parte1/2 v2

| Immagine | Parte (file) | L/A originale | L/A nel video | Scarto % | fotogrammi | t (s) | inlier max | Esito |
|---|---|---|---|---|---|---|---|---|
| IMG_COPERTINA | Economia_marketing_moda_Lez06_Parte1_1080p_v2 | 1,792 | 1.793 | +0.10 | 24 | 16–62 | 74 | OK |
| IMG_T01 | Economia_marketing_moda_Lez06_Parte1_1080p_v2 | 1,792 | 1.791 | -0.02 | 20 | 266–304 | 62 | OK |
| IMG_T01 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.791 | -0.06 | 8 | 22–36 | 62 | OK |
| IMG_T02 | Economia_marketing_moda_Lez06_Parte1_1080p_v2 | 1,792 | 1.787 | -0.24 | 20 | 606–644 | 95 | OK |
| IMG_T02 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.788 | -0.21 | 8 | 38–52 | 61 | OK |
| IMG_T03 | Economia_marketing_moda_Lez06_Parte1_1080p_v2 | 1,792 | 1.786 | -0.32 | 22 | 1258–1300 | 114 | OK |
| IMG_T03 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.784 | -0.40 | 7 | 54–66 | 35 | OK |
| IMG_T04 | Economia_marketing_moda_Lez06_Parte1_1080p_v2 | 1,792 | 1.788 | -0.21 | 20 | 1950–1988 | 78 | OK |
| IMG_T04 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.789 | -0.13 | 8 | 68–82 | 53 | OK |
| IMG_T05 | Economia_marketing_moda_Lez06_Parte1_1080p_v2 | 1,792 | 1.791 | -0.03 | 21 | 2346–2386 | 75 | OK |
| IMG_T05 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.785 | -0.39 | 7 | 84–96 | 72 | OK |
| IMG_T06 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.789 | -0.17 | 21 | 222–262 | 190 | OK |
| IMG_T07 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.790 | -0.11 | 23 | 670–714 | 164 | OK |
| IMG_T08 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.790 | -0.12 | 23 | 1152–1196 | 214 | OK |
| IMG_T09 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.789 | -0.15 | 21 | 1400–1440 | 250 | OK |
| IMG_T10 | Economia_marketing_moda_Lez06_Parte2_1080p_v2 | 1,792 | 1.790 | -0.12 | 19 | 1916–1952 | 144 | OK |

**Esito: 16 comparse di immagini controllate, 0 deformate (scarto > 3%). Video non toccato.**


Non verificato: la copertura è quella del campionamento a 0,5 fotogrammi/s (scene più brevi di 2 s non campionate); l'abbinamento è per contenuto, non guarda il taglio (contain/bordi) ma solo la proporzione; nessun controllo di nitidezza.
