"""Contenuti e rendering delle slide della lezione 8 (Storia dell'arte V · L'Espressionismo nordico)."""
import sys
sys.path.insert(0, '/tmp/w')
from lib import *
from PIL import Image

O = '/tmp/w/opere/'
TITOLO_LEZ = "L'Espressionismo nordico"
ARG = {1: "L'Impero tedesco e la metropoli moderna", 2: "Vienna, le Secessioni e la svolta espressionista",
       3: "I precursori: James Ensor ed Edvard Munch", 4: "Die Brücke e le opere di Ernst Ludwig Kirchner",
       5: "Der Blaue Reiter: Franz Marc, Vasilij Kandinskij e Paul Klee", 6: "L'Espressionismo austriaco: Oskar Kokoschka ed Egon Schiele"}
ARG_BREVE = {1: "L'Impero tedesco e la metropoli", 2: "Vienna e le Secessioni", 3: "Ensor e Munch", 4: "Die Brücke e Kirchner", 5: "Der Blaue Reiter", 6: "L'Espressionismo austriaco"}

def P(label, resto):  # card: etichetta in grassetto + testo
    return [(label + ':', True), (' ' + resto, False)]

TXT = {
 's2': dict(arg=1, titolo="L'Impero tedesco all'inizio del Novecento", cards=[
    P("Una potenza globale", "nei primi quindici anni del Novecento, l'Impero tedesco domina l'Europa centro-settentrionale dal punto di vista economico e culturale."),
    P("Crescita e industrializzazione", "grazie alle riforme di Bismarck attive fino al 1890, la produzione d'acciaio supera quella britannica e la popolazione tocca i 67 milioni di abitanti."),
    P("I centri dell'avanguardia", "Prussia, Baviera e Sassonia ospitano le città più grandi e intellettualmente attive, con Berlino come polo d'attrazione per filosofi, artisti e architetti.")],
    kw=["Impero tedesco", "Bismarck", "67 milioni", "Berlino"]),
 's3': dict(arg=1, titolo="Le contraddizioni della metropoli moderna", cards=[
    P("Nuovi spazi sociali", "la crescita industriale moltiplica i luoghi di aggregazione di massa come cinema, teatri, spazi espositivi e riviste editoriali."),
    P("Disagio e alienazione", "parallelamente alle energie positive, nel cuore dei grandi centri urbani esplodono conflitti sociali e profonde angosce individuali."),
    P("La voce dell'Espressionismo", "gli artisti innovatori, in particolare gli espressionisti, si fanno interpreti e specchio di queste tensioni della modernità.")],
    kw=["Spazi sociali", "Disagio", "Alienazione", "Espressionismo"]),
 's4': dict(arg=1, titolo="Psicologia dello spazio urbano ed agorafobia", cards=[
    P("Nuove esperienze fisiche", "i cittadini si trovano costretti alla vicinanza forzata nei tram o nelle vie affollate, subendo una drastica diminuzione dello spazio personale."),
    P("La percezione dell'incommensurabile", "il contrasto tra la folla e l'improvviso attraversamento di piazze e viali maestosi genera un senso di smarrimento e blocco fisico."),
    P("La fobia degli spazi aperti", "è in questo preciso contesto che si sviluppano patologie e nevrosi diffuse come l'agorafobia (la paura delle folle e degli spazi aperti).")],
    kw=["Vicinanza forzata", "Smarrimento", "Agorafobia"]),
 's5': dict(arg=1, titolo="Il pensiero di Freud e Georg Simmel", cards=[
    P("I disegni terapeutici di Freud", "a Vienna, Sigmund Freud affronta le fobie dei suoi pazienti disegnando piantine urbane per aiutarli a collegare le reazioni patologiche agli spazi fisici."),
    P("L'Esposizione di Dresda (1903)", "il sociologo Georg Simmel analizza pubblicamente le profonde conseguenze della vita metropolitana sulla mente umana."),
    P("L'individuo iperstimolato", "Simmel spiega che l'abitante della metropoli gestisce un numero esponenziale di relazioni superficiali senza reale conoscenza reciproca, scivolando nella solitudine.")],
    kw=["Freud", "Simmel", "Dresda 1903", "Iperstimolazione"]),
 's6': dict(arg=1, titolo="La nascita del design e il ruolo del progettista", cards=[
    P("I nuovi compiti della modernità", "architetti e ingegneri devono rispondere a esigenze inedite: piani urbanistici per città in espansione, nuove abitazioni e uffici."),
    P("Il dibattito sulla macchina", "nel settore delle arti e mestieri si apre una riflessione sul superamento del contrasto tradizionale tra produzione manuale e industriale."),
    P("Definizione di designer", "nasce una figura intellettuale dedicata esclusivamente alla progettazione di oggetti in serie, distinguendosi nettamente dall'artigiano esecutore.")],
    kw=["Design", "Macchina", "Designer"]),
 's7a': dict(arg=1, titolo="Il Deutscher Werkbund (1907)", cards=[
    P("La fondazione", "l'associazione nasce a Monaco nel 1907 per promuovere la nuova cultura del design attraverso una collaborazione strategica tra arte e industria."),
    P("Gli obiettivi", "unire le competenze di architetti, artisti e imprenditori per innalzare la qualità estetica, funzionale e la competitività globale dei prodotti tedeschi.")],
    kw=["Monaco 1907", "Arte e industria"]),
 's7b': dict(arg=1, titolo="Il Deutscher Werkbund: i fondatori", cards=[
    P("I padri fondatori", "l'iniziativa prende vita dal sodalizio tra l'imprenditore Karl Schmidt, il politico Friedrich Naumann e l'architetto Hermann Muthesius."),
    P("Il modello inglese", "Muthesius introduce le sue ricerche sull'architettura residenziale e sulle arti applicate inglesi, studiate per conto del governo prussiano a Londra.")],
    kw=["Karl Schmidt", "Naumann", "Muthesius"]),
 's8': dict(arg=2, titolo="Vienna e la Secessione", cards=[
    P("Il declino dell'Impero", "Vienna è una metropoli multiculturale di due milioni di abitanti, ma percorsa da un profondo senso di fine impero e crisi dei valori tradizionali."),
    P("La crisi dell'io", "intellettuali e artisti come Sigmund Freud, Gustav Klimt e Gustav Mahler aprono la strada alle tematiche espressioniste."),
    P("La svolta espressionista", "gruppi di artisti dissidenti si oppongono alle accademie ufficiali dando vita alle \"Secessioni\" a Monaco (1892), Vienna (1897) e Berlino (1898).")],
    kw=["Vienna", "Klimt", "Secessioni", "Monaco 1892", "Berlino 1898"]),
 's10': dict(arg=3, titolo="I precursori dell'Espressionismo: Ensor e Munch", cards=[
    P("James Ensor", "l'artista belga rappresenta l'angoscia della condizione umana attraverso visioni grottesche, l'uso di maschere e scheletri e una pittura sarcastica."),
    P("Edvard Munch", "segnato da lutti e vicende personali, esplora i temi della malattia, della follia e della morte tra Oslo, Parigi e Berlino."),
    P("Una pittura dell'anima", "Munch abbandona il naturalismo a favore di una profonda intensità soggettiva, caricando i colori di forti valenze simboliche e psicologiche.")],
    kw=["Ensor", "Munch", "Angoscia", "Pittura dell'anima"]),
 's13': dict(arg=4, titolo="I gruppi tedeschi: Die Brücke e Der Blaue Reiter", cards=[
    P("Die Brücke (Il Ponte)", "fondato a Dresda nel 1905 da studenti di architettura come Ernst Ludwig Kirchner; esprime disagio e ribellione attraverso forme spigolose e colori violenti."),
    P("Der Blaue Reiter (Il Cavaliere Azzurro)", "fondato a Monaco nel 1911 da Vasilij Kandinskij e Franz Marc; punta su una pittura lirica, spirituale e orientata verso l'astrazione."),
    P("Due anime diverse", "mentre il primo gruppo è dominato dall'angoscia metropolitana, il secondo ricerca una sintesi armonica e spirituale attraverso il colore.")],
    kw=["Die Brücke", "Dresda 1905", "Der Blaue Reiter", "Monaco 1911"]),
 's18': dict(arg=6, titolo="L'Espressionismo austriaco: Kokoschka e Schiele", cards=[
    P("La specificità austriaca", "a Vienna l'Espressionismo mantiene legami con la pittura simbolista e la Secessione, esprimendosi con una forte introspezione psicologica."),
    P("Oskar Kokoschka", "rappresenta la deformazione della realtà e le tensioni interiori attraverso una pittura tormentata e l'uso di colori pastosi e drammatici."),
    P("Egon Schiele", "esplora l'erotismo, il nudo e il tormento interiore attraverso un linguaggio lineare tagliente, corpi contorti e figure cariche di una tragica inquietudine.")],
    kw=["Introspezione", "Kokoschka", "Schiele"]),
}

# immagini: chiave -> (file, titolo slide, didascalia [(riga bold?, testo)], parole chiave)
IMG = {
 'manifesto': ('manifesto_kg.jpg', "Ernst Ludwig Kirchner", "Manifesto per una mostra della Brücke", "xilografia · Krefeld (Germania), Kunstmuseen"),
 'almanacco': ('almanacco.jpg', "Franz Marc e Vasilij Kandinskij", "Illustrazione per l'Almanacco del Cavaliere Azzurro, 1912", "Boston (Massachusetts), Museum of Fine Arts"),
 'bambina': ('bambina_malata.jpg', "Edvard Munch", "La bambina malata, 1885-86", "olio su tela, 120 x 118,5 cm · Oslo, Nasjonalmuseet"),
 'urlo': ('urlo.jpg', "Edvard Munch", "L'urlo, 1893", "icona dell'angoscia contemporanea"),
 'pubertà': ('pubertà.jpg', "Edvard Munch", "Pubertà, 1894-95", "olio su tela, 151 x 110 cm · Oslo, Nasjonalmuseet"),
 'potsdamer': ('potsdamer.jpg', "Ernst Ludwig Kirchner", "Potsdamer Platz, 1914", "olio su tela, 200 x 150 cm · Berlino, Neue Nationalgalerie"),
 'strada': ('strada_berlino.jpg', "Ernst Ludwig Kirchner", "Strada a Berlino, 1913", "olio su tela, 120 x 91 cm · New York, Neue Galerie"),
 'cinque': ('cinque_donne.jpg', "Ernst Ludwig Kirchner", "Cinque donne per la strada, 1913", "olio su tela, 120 x 90 cm · Colonia (Germania), Museum Ludwig"),
 'grandi': ('grandi_cavalli.jpg', "Franz Marc", "Grandi cavalli azzurri, 1911", "olio su tela, 105,5 x 181 cm · Minneapolis (Minnesota), Walker Art Center"),
 'piccoli': ('piccoli_cavalli.jpg', "Franz Marc", "Piccoli cavalli gialli, 1912", "olio su tela, 66 x 104,5 cm · Stoccarda (Germania), Staatsgalerie"),
 'imp3': ('impressione3.jpg', "Vasilij Kandinskij", "Impressione III. Concerto, 1911", "olio su tela, 77,5 x 100 cm · Monaco di Baviera, Städtische Galerie im Lenbachhaus"),
 'improv': ('improvvisazione28_c.jpg', "Vasilij Kandinskij", "Improvvisazione 28, 1912", "olio su tela, 111 x 162 cm · New York, Solomon R. Guggenheim Museum"),
 'studio2': ('studio_comp2.jpg', "Vasilij Kandinskij", "Studio per Composizione II, 1910", "olio su tela, 97,5 x 130,5 cm · New York, Solomon R. Guggenheim Museum"),
 'comp7': ('composizione7.jpg', "Vasilij Kandinskij", "Composizione VII, 1913", "capolavoro dell'astrattismo"),
 'senecio': ('senecio.jpg', "Paul Klee", "Senecio, 1922", "olio su tela, 40 x 38 cm · Basilea (Svizzera), Kunstmuseum"),
 'macchina': ('macchina.jpg', "Paul Klee", "Macchina per cinguettare, 1922", "acquerello · New York, Museum of Modern Art"),
 'sposa': ('sposa_vento.jpg', "Oskar Kokoschka", "La sposa del vento, 1913", "olio su tela, 180,5 x 220 cm · Basilea (Svizzera), Kunstmuseum"),
 'schiele': ('schiele.jpg', "Egon Schiele", "Autoritratto nudo, smorfie, 1910", "il corpo deformato e il volto in una smorfia"),
 'abbraccio': ('abbraccio.jpg', "Egon Schiele", "L'abbraccio, 1917", "gli amanti"),
}
# argomento di ogni immagine (per kicker e titolo)
IMGARG = {'manifesto': 2, 'almanacco': 2, 'bambina': 3, 'urlo': 3, 'pubertà': 3, 'potsdamer': 4, 'strada': 4, 'cinque': 4, 'grandi': 5, 'piccoli': 5,
          'imp3': 5, 'improv': 5, 'studio2': 5, 'comp7': 5, 'senecio': 5, 'macchina': 5, 'sposa': 6, 'schiele': 6, 'abbraccio': 6}
# particolari (ritagli relativi x0,y0,x1,y1) per le immagini ferme a lungo
DET = {
 'bambina': {'d1': (0.12, 0.18, 0.78, 0.62)},
 'urlo': {'d1': (0.12, 0.45, 0.72, 0.88), 'd2': (0.0, 0.0, 1.0, 0.4)},
 'pubertà': {'d1': (0.55, 0.05, 1.0, 0.55), 'd2': (0.25, 0.05, 0.75, 0.5)},
 'potsdamer': {'d1': (0.15, 0.45, 0.85, 0.95)},
 'grandi': {'d1': (0.05, 0.1, 0.65, 0.95)},
 'imp3': {'d1': (0.25, 0.0, 0.8, 0.55)},
 'manifesto': {'d1': (0.05, 0.0, 1.0, 0.25)},
 'abbraccio': {'d1': (0.35, 0.0, 1.0, 0.7)},
}

_imgcache = {}
def carica(chiave, det=None):
    f = IMG[chiave][0]
    k = (f, det)
    if k not in _imgcache:
        im = Image.open(O + f).convert('RGB')
        if det:
            x0, y0, x1, y1 = DET[chiave][det]
            im = im.crop((int(im.width * x0), int(im.height * y0), int(im.width * x1), int(im.height * y1)))
        _imgcache[k] = im
    return _imgcache[k]

ORDINE = ['s2','s3','s5','s6','s7a','s7b','s4','s8','img_s9','s10','img_bambina','img_urlo','img_pubertà','s13','img_potsdamer','img_strada','img_cinque',
          'img_grandi','img_piccoli','img_imp3','img_improv','img_studio2','img_comp7','img_senecio','img_macchina','s18','img_sposa','img_schiele','img_abbraccio']
def pagina(k):
    k = {'img_manifesto': 'img_s9', 'img_almanacco': 'img_s9'}.get(k, k)
    return ORDINE.index(k) + 2

def kicker(arg): return f"{arg:02d} · {ARG_BREVE[arg]}"

def slide_card(k, act=None, zoom=None):
    s = TXT[k]; arg = s['arg']
    if zoom is not None:
        im, yc = base_slide(kicker(arg), s['titolo'], pagina(k))
        d = ImageDraw.Draw(im)
        # card attiva ingrandita (54 px) con le altre ridotte a etichette
        h = card(im, 80, max(yc, 300) + 10, 1290, s['cards'][zoom], 54, attiva=True)
        y = max(yc, 300) + 10 + h + 36
        for i, c in enumerate(s['cards']):
            if i == zoom: continue
            lab = c[0][0].rstrip(':')
            d.rounded_rectangle((80, y, 80 + 1290, y + 70), 16, fill=(244, 246, 250), outline=GRIGIO, width=2)
            d.text((110, y + 14), lab, font=font('figb', 34), fill=GRIGIO_T); y += 86
        docente_box(im, s['kw'])
        return im
    return slide_testo(kicker(arg), s['titolo'], [c for c in s['cards']], act, pagina(k), s['kw'], 40)

def box_immagine(im, img, x, y, w, h):
    """incolla img (contain) nel rettangolo, con ombra; ritorna (x0,y0,x1,y1) effettivo"""
    r = min(w / img.width, h / img.height)
    nw, nh = int(img.width * r), int(img.height * r)
    xx = x + (w - nw) // 2; yy = y + (h - nh) // 2
    shadow(im, (xx, yy, xx + nw, yy + nh), r=8, blur=14, off=(0, 8), alpha=70)
    im.alpha_composite(img.resize((nw, nh), Image.LANCZOS).convert('RGBA'), (xx, yy))
    return xx, yy, xx + nw, yy + nh

def didascalia(im, x, y, w, autore, titolo, dett, size=34):
    d = ImageDraw.Draw(im)
    parti = [(autore, True), ('\n', False)]
    # card con tre livelli
    fa, ft, fd = font('figb', size), font('brico', size + 6), font('fig', size - 4)
    lt = wrap(d, titolo, ft, w - 70); ld = wrap(d, dett, fd, w - 70)
    la = wrap(d, autore.upper(), font('figb', size - 10), w - 70)
    h = 28 + 26 * len(la) + int((size + 6) * 1.2) * len(lt) + int((size - 4) * 1.35) * len(ld) + 28
    shadow(im, (x, y, x + w, y + h), r=20, blur=16, off=(0, 8), alpha=50)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x, y, x + w, y + h), 20, fill=BIANCO, outline=GRIGIO, width=2)
    yy = y + 24
    for l in la: text_sp(d, (x + 30, yy), l, font('figb', size - 10), BLU, sp=2); yy += 28
    yy += 6
    for l in lt: d.text((x + 30, yy), l, font=ft, fill=NOTTE); yy += int((size + 6) * 1.2)
    yy += 6
    for l in ld: d.text((x + 30, yy), l, font=fd, fill=GRIGIO_T); yy += int((size - 4) * 1.35)
    return h

def slide_img(chiave, det=None, stato=None):
    f, aut, tit, dett = IMG[chiave]
    arg = IMGARG[chiave]
    im, yc = base_slide(kicker(arg), aut + ' · ' + tit.split(',')[0] if len(aut + tit) < 48 else tit.split(',')[0], pagina('img_' + chiave))
    y0 = max(yc, 290) + 4; area_h = 960 - y0
    img = carica(chiave, det)
    asp = img.width / img.height
    if asp >= 1.25:
        w = 1290; h = min(area_h - 150, int(w / asp))
        x0, yy0, x1, yy1 = box_immagine(im, img, 80, y0, w, h)
        didascalia(im, 80, yy1 + 24, 1290, aut, tit, dett, 32)
    else:
        h = area_h - 6; w = int(h * asp)
        w = min(w, 760)
        x0, yy0, x1, yy1 = box_immagine(im, img, 80, y0, w + 0, h)
        cx = x1 + 36
        didascalia(im, cx, yy0, 1385 - cx, aut, tit, dett, 36)
    if det:
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((x0 + 14, yy0 + 14, x0 + 14 + 250, yy0 + 14 + 48), 24, fill=GIALLO)
        text_sp(d, (x0 + 34, yy0 + 26), 'PARTICOLARE', font('figb', 22), NOTTE, sp=2.4)
    docente_box(im, kw_img(chiave))
    return im

def kw_img(chiave):
    f, aut, tit, dett = IMG[chiave]
    kw = [aut.split(' e ')[0] if ' e ' in aut and chiave == 'almanacco' else aut]
    nome = tit.split(',')[0]
    kw.append(nome)
    anno = [t.strip() for t in tit.split(',')[1:]]
    if anno: kw.append(anno[0])
    if ' · ' in dett: kw.append(dett.split(' · ')[-1].split(',')[0])
    return kw[:5]

def slide_img2(act):
    """pagina del manifesto e dell'almanacco: act in 'both' | 'poster' | 'alm' | 'det' """
    im, yc = base_slide(kicker(2), "L'Espressionismo in due immagini", pagina('img_s9'))
    y0 = max(yc, 290) + 4
    d = ImageDraw.Draw(im)
    if act in ('both', 'det'):
        pimg = carica('manifesto', 'd1' if act == 'det' else None)
        aimg = carica('almanacco')
        hp = 560
        x0, a0, x1, a1 = box_immagine(im, pimg, 80, y0, 440 if act == 'both' else 700, hp)
        bx0, b0, bx1, b1 = box_immagine(im, aimg, x1 + 40, y0, 1385 - x1 - 40, 380)
        didascalia(im, 80, a1 + 20, 630, 'Ernst Ludwig Kirchner', 'Manifesto per una mostra della Brücke', 'xilografia · Krefeld, Kunstmuseen', 28) if False else None
        # didascalie sintetiche
        f = font('figs', 28)
        for (xx, yy, w_, t1, t2) in [(80, a1 + 18, 440, 'Ernst Ludwig Kirchner', 'Manifesto per una mostra della Brücke'),
                                      (bx0, b1 + 18, 1385 - bx0, 'Franz Marc e Vasilij Kandinskij', "Illustrazione per l'Almanacco del Cavaliere Azzurro, 1912")]:
            d.text((xx, yy), t1, font=font('figb', 28), fill=BLU)
            for i, l in enumerate(wrap(d, t2, f, w_)[:2]): d.text((xx, yy + 34 + 32 * i), l, font=f, fill=NOTTE)
        if act == 'det':
            d.rounded_rectangle((x0 + 14, a0 + 14, x0 + 14 + 250, a0 + 14 + 48), 24, fill=GIALLO)
            text_sp(d, (x0 + 34, a0 + 26), 'PARTICOLARE', font('figb', 22), NOTTE, sp=2.4)
    elif act == 'poster':
        slide = slide_img('manifesto'); return slide
    elif act == 'alm':
        return slide_img('almanacco')
    docente_box(im, ["Kirchner", "Brücke", "Marc e Kandinskij", "Cavaliere Azzurro"])
    return im

def slide_img_k(k, det=None):
    return slide_img(k, det)

# cover (per D0) con riquadro docente
def cover_fg(con_docente=True):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    im.alpha_composite(logo(True, 220), (90, 56))
    text_sp(d, (110, 190), MATERIA, font('figb', 30), GIALLO, sp=5)
    f = font('brico', 104)
    y = 250
    for r in wrap(d, TITOLO_LEZ, f, 1240):
        d.text((110, y), r, font=f, fill=BIANCO); y += 118
    d.rounded_rectangle((110, y + 10, 250, y + 18), 4, fill=GIALLO)
    y += 60
    f2 = font('fig', 38); fb = font('figb', 38)
    for n in range(1, 7):
        d.ellipse((112, y + 6, 112 + 44, y + 6 + 44), fill=GIALLO)
        d.text((134 - d.textlength(str(n), font=font('figb', 28)) / 2, y + 11), str(n), font=font('figb', 28), fill=NOTTE)
        d.text((178, y + 2), ARG[n], font=f2, fill=BIANCO); y += 66
    if con_docente: docente_box(im)
    return im
