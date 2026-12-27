#!/usr/bin/env python3
# Genera i JSON delle 5 mappe di Cucina Lez 4 (parole della prof, refusi corretti) e i testi delle voci Kore.
import json, os
QUI = os.path.dirname(os.path.abspath(__file__))
VOCE_FIX = {"BBQ ribs": "BBQ cioè barbecue ribs"}   # sigla rispiegata a voce (sullo schermo resta come la scrive la prof)

def G(t, items, nc=False):
    r = [{"t": t, "l": -1}] + [{"t": i, "l": 0} for i in items]
    if nc: r[0]["nc"] = True
    return r

def voce_righe(righe):
    out = []; cur = None
    for r in righe:
        if r["l"] == -1: cur = [r["t"], []]; out.append(cur)
        elif r["l"] == 0: cur[1].append(VOCE_FIX.get(r["t"], r["t"]))
        else: out.append([None, [r["t"]]])
    s = []
    for t, it in out:
        if t is None: s.append(it[0].rstrip('.') + '.')
        else: s.append(f"{t}: " + ", ".join(it) + ".")
    return " ".join(s)

def box(id, col, titolo, righe=None, voce=None, **kw):
    b = {"id": id, "col": col, "titolo": titolo, "righe": righe or []}
    b.update(kw)
    if voce is None:
        voce = (titolo + "." if titolo else "") + (" " + voce_righe(righe) if righe else "")
    b["voce"] = voce.strip()
    return b

def finisci(nome, titolo_mappa, boxes, ordine, nome_voce, extra=None):
    ids = [b["id"] for b in boxes]
    assert sorted(ordine) == sorted(ids), (nome, set(ids) ^ set(ordine))
    for b in boxes: b["ordine"] = ordine.index(b["id"])
    d = {"titolo_mappa": titolo_mappa, "carattere": 34, "corpo_titolo": 40, "larg_titolo": 1100, "box": boxes}
    if extra: d.update(extra)
    # la domanda si legge insieme al primo riquadro
    primo = next(b for b in boxes if b["ordine"] == 0)
    primo["voce"] = "La domanda: " + titolo_mappa + " " + primo["voce"]
    testo = " ".join(b["voce"] for b in sorted(boxes, key=lambda b: b["ordine"]))
    d["voce_nome"] = nome_voce; d["voce_testo"] = testo
    json.dump(d, open(os.path.join(QUI, f"mappa_{nome}.json"), "w"), ensure_ascii=False, indent=1)
    return {"nome": nome_voce, "testo": testo}

voci = []

# ---------- MAPPA 1 · gastronomia europea ----------
HY = 182   # riga dei titoli dei rami
b = [
 box("c", "pesca", "Gastronomia europea", cx=860, y=84),
 box("h1", "paglierino", "Penisola iberica", cx=190, y=HY, padre="c"),
 box("d1", "menta", None, G("Spagna", ["Paella", "Tortilla", "Gazpacho", "Jamón ibérico", "Chorizo"]) + G("Portogallo", ["Bacalhau", "Caldo verde", "Francesinha"]) + G("Dolci", ["Churros", "Torta di Santiago", "Pastéis de Belém"]), cx_di="h1", sotto={"id": "h1", "gap": 24}, padre="h1"),
 box("h2", "paglierino", "Isole britanniche", cx=565, y=HY, padre="c"),
 box("d2", "menta", None, G("Piatti", ["Fish and chips", "Scotch egg", "Cottage pie", "Sunday roast"]) + G("Dolci", ["Crumble", "Christmas pudding", "Muffin", "Eton mess"]), cx_di="h2", sotto={"id": "h2", "gap": 24}, padre="h2"),
 box("h3", "paglierino", "Francia", cx=935, y=HY, padre="c"),
 box("d3", "menta", None, G("Ingredienti tipici", ["Burro", "Formaggi", "Carni", "Baguette"]) + G("Piatti", ["Quiche Lorraine", "Foie gras", "Bouillabaisse", "Coq au vin", "Bœuf bourguignon", "Ratatouille"]) + G("Pasticceria", ["Macaron", "Éclair", "Madeleines", "Millefoglie"]), cx_di="h3", sotto={"id": "h3", "gap": 24}, padre="h3"),
 box("h4", "paglierino", "Area mitteleuropea", cx=1300, y=HY, padre="c"),
 box("d4", "menta", None, G("Paesi", ["Germania", "Austria", "Slovenia", "Ungheria", "Repubblica Ceca", "Polonia"]) + G("Prodotti", ["Bretzel", "Pane di segale", "Crauti", "Patate", "Selvaggina"]) + G("Dolci", ["Sacher Torte", "Strudel", "Krapfen", "Stollen"]), cx_di="h4", sotto={"id": "h4", "gap": 24}, padre="h4"),
 box("h5", "paglierino", "Area nord europea", cx=1690, y=HY, padre="c"),
 box("d5", "menta", None, G("Prodotti", ["Salmone", "Aringhe", "Merluzzo", "Renna", "Alce"]) + G("Piatti e dolci", ["Smørrebrød", "Tentazione di Jansson", "Kanelbulle", "Lussekatter"]), cx_di="h5", sotto={"id": "h5", "gap": 24}, padre="h5"),
]
voci.append(finisci("1", "Quali sono le macroaree della gastronomia europea?", b,
    ["c", "h1", "d1", "h2", "d2", "h3", "d3", "h4", "d4", "h5", "d5"], "MAPPA_1_GASTRONOMIA_EUROPEA"))

# ---------- MAPPA 2 · area slava e mediterranea ----------
b = [
 box("c", "pesca", "Area slava e mediterranea", cx=860, y=92),
 box("h1", "paglierino", "Cucina russa e slava", cx=480, y=200, padre="c"),
 box("d1", "menta", None, G("Ingredienti", ["Panna acida", "Cavolo", "Patate", "Rafano", "Storione"]) + G("Piatti", ["Blinis", "Pirojki", "Borscht", "Pierogi", "Kulibiac", "Ćevapčići"]) + G("Influenza aristocratica", ["Cucina francese", "Caviale", "Filetto alla Stroganoff"], nc=True) + G("Dolci", ["Halva", "Pashka", "Sharlotka"]), colonne=2, w=930, cx_di="h1", sotto={"id": "h1", "gap": 24}, padre="h1"),
 box("h2", "paglierino", "Cucina mediterranea", cx=1420, y=200, padre="c"),
 box("d2", "menta", None, G("Aree", ["Europa mediterranea", "Medio Oriente", "Nord Africa"]) + G("Prodotti simbolo", ["Olio extravergine", "Olive", "Legumi", "Cereali", "Pane pita", "Datteri", "Pistacchi"]) + G("Piatti", ["Tzatziki", "Moussaka", "Dolmades", "Souvlaki", "Gyros", "Kebab", "Falafel", "Hummus", "Couscous", "Tajine"], nc=True) + G("Dolci", ["Baklava", "Kataifi", "Halva", "Makroud"]), colonne=2, cx_di="h2", sotto={"id": "h2", "gap": 24}, padre="h2"),
]
voci.append(finisci("2", "Quali sono le cucine dell'area slava e mediterranea?", b, ["c", "h1", "d1", "h2", "d2"], "MAPPA_2_AREA_SLAVA_E_MEDITERRANEA"))

# ---------- MAPPA 3 · gastronomia asiatica ----------
b = [
 box("c", "pesca", "Gastronomia asiatica", cx=860, y=84),
 box("h1", "paglierino", "Cucina cinese", cx=219, y=182, padre="c"),
 box("d1", "menta", None, G("Filosofia", ["Yin e Yang"]) + G("Ingredienti", ["Riso", "Tofu", "Salsa di soia", "Zenzero", "Funghi shiitake"]) + G("Piatti", ["Involtini primavera", "Wonton", "Riso alla cantonese", "Jiaozi", "Anatra alla pechinese"]), cx_di="h1", sotto={"id": "h1", "gap": 24}, padre="h1"),
 box("h2", "paglierino", "Cucina giapponese", cx=846, y=182, padre="c"),
 box("d2", "menta", None, G("Caratteristiche", ["Estetica", "Naturalezza", "Minima manipolazione"]) + G("Tipologie", ["Washoku", "Kaiseki", "Shojin"]) + G("Piatti", ["Sushi", "Sashimi", "Tempura", "Ramen", "Zuppa di miso", "Yakitori"], nc=True) + G("Dolci", ["Mochi", "Kasutera", "Kompeito"]), colonne=2, cx_di="h2", sotto={"id": "h2", "gap": 24}, padre="h2"),
 box("h3", "paglierino", "Cucina indiana", cx=1575, y=182, padre="c"),
 box("d3", "menta", None, G("Nord", ["Più carne", "Meno speziata"]) + G("Sud", ["Più vegetariana", "Molto speziata"]) + G("Ingredienti", ["Riso indica", "Legumi", "Naan", "Chapati"]) + G("Spezie", ["Curry", "Garam masala", "Curcuma", "Cardamomo"], nc=True) + G("Piatti", ["Samosa", "Pakora", "Pollo tandoori", "Tikka masala", "Dahl"]), colonne=2, cx_di="h3", sotto={"id": "h3", "gap": 24}, padre="h3"),
]
voci.append(finisci("3", "Quali sono le cucine della gastronomia asiatica?", b, ["c", "h1", "d1", "h2", "d2", "h3", "d3"], "MAPPA_3_GASTRONOMIA_ASIATICA"))

# ---------- MAPPA 4 · gastronomia delle Americhe ----------
b = [
 box("c", "pesca", "Gastronomia delle Americhe", cx=800, y=92),
 box("h1", "paglierino", "Nord America", cx=480, y=200, padre="c"),
 box("d1", "menta", None, G("Origine", ["Incontro tra culture native, europee e migranti"]) + G("Prodotti", ["Mais", "Patata", "Zucca", "Cranberry", "Aragosta del Maine"]) + G("Piatti", ["Hamburger", "Hot dog", "BBQ ribs", "Buffalo wings", "Turkey del Ringraziamento", "Pizza deep dish"], nc=True) + G("Dolci", ["Cheesecake", "Apple pie", "Brownies", "Pancake", "Donuts", "Cookies"]), colonne=2, w=930, cx_di="h1", sotto={"id": "h1", "gap": 24}, padre="h1"),
 box("h2", "paglierino", "America Latina", cx=1440, y=200, padre="c"),
 box("d2", "menta", None, G("Origine", ["Civiltà Inca e Azteca", "Influenza spagnola e portoghese"]) + G("Prodotti", ["Fagioli", "Manioca", "Patata dolce", "Peperoncini"]) + G("Carni", ["Picanha", "Churrasco", "Asado", "Chimichurri"]) + G("Piatti", ["Empanadas", "Nachos", "Enchiladas", "Fajitas", "Tacos", "Ceviche", "Feijoada"], nc=True) + G("Dolci", ["Dulce de leche", "Flan", "Churros", "Arroz doce"]), colonne=2, w=930, cx_di="h2", sotto={"id": "h2", "gap": 24}, padre="h2"),
]
voci.append(finisci("4", "Come si presenta la gastronomia delle Americhe?", b, ["c", "h1", "d1", "h2", "d2"], "MAPPA_4_GASTRONOMIA_DELLE_AMERICHE"))

# ---------- MAPPA 5 · globalizzazione e cultura alimentare ----------
b = [
 box("c", "pesca", "Globalizzazione e cultura alimentare", x=100, y=146, w=480),
 box("h0", "lilla", "Globalizzazione gastronomica", x=700, y=166, padre="c", da="dx", a="sx"),
 box("d0", "lilla", None, [{"t": "Incontro tra culture differenti", "l": 0}, {"t": "Scambio di ingredienti e tecniche", "l": 0}, {"t": "Diffusione mondiale dei piatti tradizionali", "l": 0}], voce="Incontro tra culture differenti. Scambio di ingredienti e tecniche. Diffusione mondiale dei piatti tradizionali.", cx_di="h0", sotto={"id": "h0", "gap": 28}, padre="h0"),
 box("h1", "paglierino", "Cibo e religione", cx=290, y=490, padre="c", ym=445),
 box("d1", "paglierino", None, [{"t": "Il cibo è considerato un dono con valore simbolico e culturale.", "l": -2}], voce="Il cibo è considerato un dono con valore simbolico e culturale.", cx_di="h1", sotto={"id": "h1", "gap": 24}, w=520, padre="h1"),
 box("h2", "paglierino", "Interculturalità", cx=900, y=490, padre="c", ym=445),
 box("d2", "menta", None, [{"t": "Conoscere:", "l": -1}, {"t": "tradizioni alimentari", "l": 0}, {"t": "regole religiose", "l": 0}, {"t": "divieti alimentari", "l": 0}, {"t": "per accogliere correttamente gli ospiti.", "l": -2}], voce="Conoscere: tradizioni alimentari, regole religiose, divieti alimentari, per accogliere correttamente gli ospiti.", cx_di="h2", sotto={"id": "h2", "gap": 24}, padre="h2"),
 box("h3", "paglierino", "Comunità presenti in Italia", cx=1500, y=490, padre="c", ym=445),
 box("d3", "menta", None, [{"t": t, "l": 0} for t in ["Cristiane", "Musulmane", "Ebraiche", "Induiste", "Buddhiste"]], voce="Cristiane, musulmane, ebraiche, induiste, buddhiste.", cx_di="h3", sotto={"id": "h3", "gap": 24}, padre="h3"),
]
voci.append(finisci("5", "Che rapporto c'è tra globalizzazione e cultura alimentare?", b, ["c", "h0", "d0", "h1", "d1", "h2", "d2", "h3", "d3"], "MAPPA_5_GLOBALIZZAZIONE_E_CULTURA_ALIMENTARE"))

json.dump(voci, open(os.path.join(QUI, "testi_voci_mappe.json"), "w"), ensure_ascii=False, indent=1)
for v in voci: print(v["nome"], len(v["testo"].split()), "parole")
