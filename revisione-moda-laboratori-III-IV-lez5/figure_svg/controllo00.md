# controllo fig00 (tabella codici) — sessione di controllo separata
Metodo: render SVG a 4× vs originale a 4×; distanza euclidea tra i bordi (soglia luminanza 150) in px dell'originale.
Difetti trovati: (1) font dei codici e dei significati sans (Figtree) mentre l'originale è serif a lastra, forme dei glifi diverse; (2) nessun difetto di griglia/righe/intestazione.
Corretti: codici (grassetto) e significati ora in serif (DejaVu Serif, con textLength per larghezza identica a quella dell'originale), corpo 36.
Residui: contorni dei glifi fino a ~2–3 px (p98 3,25 px, p90 2,06) perché il font non è lo stesso dell'originale; filtro sfumato intestazione approssimato. Righe, bordi tabella, separatori: entro 1,5 px (nessun punto rosso fuori soglia sulle linee).
Scritte: tutte presenti e identiche (28 righe + «Codice»/«Significato»; «(-----)» come nell'originale), nessun refuso.
Esito: rette 1,5 px = SÌ; curve 2 px = n.a. (nessuna curva); scritte tutte identiche = SÌ (contenuto), NO come forma dei glifi (font diverso, residuo irriducibile).
