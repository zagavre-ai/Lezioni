# -*- coding: utf-8 -*-
# Scene non-prof: copertina, argomenti, approfondimenti animati (diagrammi dal materiale del prof), glossario, compiti...
from PIL import Image, ImageDraw
import grafica as g
from grafica import W, H, BN, BLU, GIALLO, BIANCO, font, wrap, spaziato
import dati

def base_bianca(etichetta, titolo, pagina=None):
    im = Image.new('RGBA', (W, H), BIANCO + (255,)); d = ImageDraw.Draw(im)
    im.alpha_composite(g.logo('blu', 56), (80, 48))
    d.line((80, 124, 1840, 124), fill=(226, 231, 240), width=2)
    d.line((80, 981, 1840, 981), fill=(226, 231, 240), width=2)
    spaziato(d, (80, 1004), dati.MATERIA.upper(), font('figb', 24), BLU, 4)
    if pagina:
        t = f'Pagina {pagina}'; wt = g.larg_sp(d, t, font('figb', 24), 3); spaziato(d, (1840 - wt, 1004), t, font('figb', 24), BLU, 3)
    spaziato(d, (80, 148), etichetta.upper(), font('figb', 26), BLU, 4)
    y = 200
    if titolo:
        ft = font('bri', 66)
        for r in wrap(d, titolo, ft, 1700)[:2]: d.text((80, y), r, font=ft, fill=BN); y += 78
        d.rectangle((80, y + 4, 165, y + 10), fill=BLU)
    return im, d, y + 50

def copertina(cam, pagina=1):
    im = Image.new('RGBA', (W, H), BIANCO + (255,)); d = ImageDraw.Draw(im)
    im.alpha_composite(g.logo('blu', 56), (80, 48))
    d.line((80, 124, 1840, 124), fill=(226, 231, 240), width=2); d.line((80, 981, 1840, 981), fill=(226, 231, 240), width=2)
    spaziato(d, (80, 148), (dati.MATERIA + ' · videolezione').upper(), font('figb', 26), BLU, 4)
    ft = font('bri', 96); y = 230
    for r in wrap(d, dati.TITOLO, ft, 1250): d.text((80, y), r, font=ft, fill=BN); y += 108
    d.rectangle((80, y + 6, 190, y + 14), fill=BLU)
    # card argomenti
    y += 50; h = 70 + 62 * len(dati.ARGOMENTI)
    g.ombra(im, (80, y, 1100, y + h), 22, 18, (0, 8), 40); d = ImageDraw.Draw(im)
    d.rounded_rectangle((80, y, 1100, y + h), 22, fill=(248, 250, 254), outline=(222, 229, 242), width=2)
    spaziato(d, (112, y + 24), 'ARGOMENTI', font('figb', 24), BLU, 4)
    for i, a in enumerate(dati.ARGOMENTI):
        d.ellipse((116, y + 80 + 62 * i + 10, 132, y + 80 + 62 * i + 26), fill=BLU)
        d.text((152, y + 70 + 62 * i), a['titolo'], font=font('figm', 36), fill=BN)
    spaziato(d, (80, 1004), dati.MATERIA.upper(), font('figb', 24), BLU, 4)
    tp = 'Pagina 1'; spaziato(d, (1840 - g.larg_sp(d, tp, font('figb', 24), 3), 1004), tp, font('figb', 24), BLU, 3)
    if cam:
        g.ombra(im, (1428, 148, 1840, 457), 14, 20, (0, 12), 90); d = ImageDraw.Draw(im)
        d.rounded_rectangle((1428, 148, 1840, 457), 14, fill=(214, 221, 233)); g.fascia_nome(im, dati.DOCENTE, dati.FASCIA)
    return im.convert('RGB')

def argomenti_slide(att):
    im, d, y = base_bianca('Di cosa parliamo', 'Gli argomenti della lezione')
    for i, a in enumerate(dati.ARGOMENTI):
        on = (i == att); yy = y + 20 + i * 150
        g.ombra(im, (80, yy, 1840, yy + 120), 18, 14, (0, 6), 55 if on else 30); d = ImageDraw.Draw(im)
        d.rounded_rectangle((80, yy, 1840, yy + 120), 18, fill=BIANCO if on else g.CARD_OFF, outline=GIALLO if on else g.BORDO_OFF, width=6 if on else 2)
        d.ellipse((110, yy + 36, 158, yy + 84), fill=BLU if on else (160, 178, 208))
        d.text((134 - d.textlength(str(i + 1), font=font('figb', 30)) / 2, yy + 46), str(i + 1), font=font('figb', 30), fill=BIANCO)
        d.text((190, yy + 30), a_i(i)['titolo'], font=font('figb' if on else 'figm', 46), fill=BN if on else g.GRIGIO)
        if on: d.ellipse((1790, yy + 50, 1810, yy + 70), fill=GIALLO, outline=BN, width=2)
    return im.convert('RGB')
def a_i(i): return dati.ARGOMENTI[i]

# ----------------------------------------------------------------- approfondimenti (scene dal materiale del prof)
S = {}
S['A1'] = [("Il pensiero", 'big', ["L'attività cognitiva di livello più elevato"], None),
 ("Un motore sempre acceso", 'flow', ["Anche nell'ozio mentale", "le connessioni cerebrali restano attive", "come un motore acceso al minimo"], None),
 ("I concetti", 'tags', ["cane", "albero"], "rappresentazioni mentali riferite a una classe di oggetti"),
 ("Estensione e intensione", 'compare', [("Estensione", "quanti elementi rientrano nel concetto"), ("Intensione", "quanto è preciso: le caratteristiche specifiche dei suoi elementi")], None),
 ("Dai concetti ai ragionamenti", 'flow', ["Concetti", "passaggi logici", "Ragionamenti"], None),
 ("Ragionamento induttivo", 'flow', ["Pozzanghere e cielo nuvoloso", "dal particolare al generale", "Ha piovuto"], None),
 ("Ragionamento deduttivo", 'flow', ["Premesse vere", "passaggi logici corretti", "Conclusione necessariamente vera"], None)]
S['A2'] = [("Il problem solving", 'big', ["Trovare la strada corretta per superare un ostacolo"], None),
 ("Non solo tentativi ed errori", 'flow', ["Tentativi ed errori", "non è l'unica via", "Ristrutturazione del campo percettivo"], "la dimostrazione degli psicologi della Gestalt"),
 ("Insight", 'big', ["Intuizione improvvisa"], None),
 ("Produttivo e riproduttivo", 'compare', [("Pensiero produttivo", "una soluzione nuova e creativa"), ("Pensiero riproduttivo", "schemi già appresi: un bicchiere e un foglio per liberare l'insetto")], None),
 ("Pensiero divergente", 'tags', ["fluidità", "flessibilità", "originalità"], "di idee: va oltre le soluzioni tradizionali"),
 ("Pensiero convergente", 'tags', ["logico", "lineare", "rigido"], "cerca l'unica risposta corretta"),
 ("Pensiero critico", 'tags', ["analisi riflessiva e oggettiva", "verifica delle fonti", "empatia e rispetto"], None)]
S['A3'] = [("Alfred Binet", 'flow', ["Francia, 1904", "i primi test di intelligenza", "individuare gli alunni con ritardo mentale e aiutarli"], None),
 ("Due età a confronto", 'compare', [("Età cronologica", "l'età anagrafica"), ("Età mentale", "il livello di abilità realmente dimostrate")], None),
 ("Il quoziente intellettivo (Q.I.)", 'big', ["Q.I. = (età mentale ÷ età cronologica) × 100"], "Lewis Terman adatta i test agli adulti"),
 ("Il valore medio", 'big', ["100"], "le due età coincidono: è il riferimento medio"),
 ("La scala Wechsler, 1939", 'tags', ["comprensione verbale", "ragionamento visuo-percettivo", "memoria di lavoro", "velocità di elaborazione"], "quattro abilità distinte"),
 ("Oggi, in Italia", 'flow', ["Critica: uso discriminatorio", "Diagnosi dei DSA (disturbi specifici dell'apprendimento)", "Piani educativi personalizzati"], None)]
S['A4'] = [("Thurstone", 'big', ["7 abilità mentali primarie e indipendenti"], "teoria multifattoriale"),
 ("Gardner: le intelligenze multiple", 'tags', ["linguistica", "logico-matematica", "spaziale", "corporeo-cinestetica", "musicale", "interpersonale", "intrapersonale", "naturalistica", "spirituale"], None),
 ("Sternberg", 'tags', ["critico-analitica", "creativo-sintetica", "pratico-contestuale"], "tre forme di intelligenza"),
 ("Goleman", 'compare', [("Intelligenza emotiva", "monitorare, comprendere e gestire le proprie emozioni"), ("Intelligenza sociale", "empatia e abilità nelle relazioni")], None),
 ("Le life skills (OMS, 1992)", 'tags', ["10 competenze", "area emotiva", "area relazionale", "area cognitiva"], "OMS: Organizzazione Mondiale della Sanità"),
 ("Come si coltivano", 'tags', ["didattica attiva", "lavori di gruppo", "giochi di ruolo"], None)]

def _freccia(d, x0, y, x1):
    d.line((x0, y, x1 - 4, y), fill=BN, width=6); d.polygon([(x1, y), (x1 - 22, y - 14), (x1 - 22, y + 14)], fill=BN)

def scena(tipo, titolo, items, cap, nvis, num, tot_etichetta, pagina=None):
    im, d, y0 = base_bianca(tot_etichetta, titolo)
    fi = font('figb', 46); ft = font('figm', 40)
    if tipo == 'big':
        txt = items[0]; fb = font('bri', 88 if len(txt) < 30 else 66)
        rr = wrap(d, txt, fb, 1500); h = len(rr) * 110 + 80; yy = 400
        g.ombra(im, (160, yy, 1760, yy + h), 26, 18, (0, 10), 60); d = ImageDraw.Draw(im)
        d.rounded_rectangle((160, yy, 1760, yy + h), 26, fill=(255, 245, 196) if nvis else g.CARD_OFF, outline=(200, 160, 20), width=5)
        for k, r in enumerate(rr): d.text((960 - d.textlength(r, font=fb) / 2, yy + 40 + 110 * k), r, font=fb, fill=BN)
        yb = yy + h + 40
    elif tipo == 'flow':
        n = len(items); bw = (1680 - 90 * (n - 1)) // n; yy = 400; hh = 0
        for i, t in enumerate(items):
            if i >= nvis: break
            x = 120 + i * (bw + 90); rr = wrap(d, t, fi, bw - 50); h = len(rr) * 62 + 56; hh = max(hh, h)
            col = [(255, 223, 204), (255, 245, 196), (212, 242, 224)][min(i, 2)]; bor = [(232, 120, 64), (200, 160, 20), (40, 160, 100)][min(i, 2)]
            g.ombra(im, (x, yy, x + bw, yy + h), 20, 14, (0, 8), 50); d = ImageDraw.Draw(im)
            d.rounded_rectangle((x, yy, x + bw, yy + h), 20, fill=col, outline=bor, width=5)
            for k, r in enumerate(rr): d.text((x + bw / 2 - d.textlength(r, font=fi) / 2, yy + 28 + 62 * k), r, font=fi, fill=BN)
            if i > 0: _freccia(d, x - 84, yy + h // 2, x - 8)
        yb = yy + max(hh, 200) + 50
    elif tipo == 'tags':
        n = len(items); x = 120; y = 400; mw = 1680
        for i, t in enumerate(items):
            if i >= nvis: break
            tw = d.textlength(t, font=fi) + 70
            if x + tw > 120 + mw: x = 120; y += 120
            d.rounded_rectangle((x, y, x + tw, y + 90), 45, fill=(212, 242, 224), outline=(40, 160, 100), width=5)
            d.text((x + 35, y + 17), t, font=fi, fill=BN); x += tw + 28
        yb = y + 150
    elif tipo == 'compare':
        for i, (a, b) in enumerate(items):
            if i >= nvis: break
            x = 120 + i * 880; w = 800; rr = wrap(d, b, ft, w - 70); h = 130 + len(rr) * 58
            col = (255, 223, 204) if i == 0 else (214, 236, 252); bor = (232, 120, 64) if i == 0 else (45, 140, 214)
            g.ombra(im, (x, 400, x + w, 400 + h), 22, 16, (0, 8), 50); d = ImageDraw.Draw(im)
            d.rounded_rectangle((x, 400, x + w, 400 + h), 22, fill=col, outline=bor, width=5)
            d.text((x + 35, 425), a, font=font('bri', 52), fill=BN)
            for k, r in enumerate(rr): d.text((x + 35, 505 + 58 * k), r, font=ft, fill=BN)
        yb = 400 + 400
    if cap and nvis:
        fc = font('figm', 40); rr = wrap(d, cap, fc, 1600); yb = min(yb, 840)
        for k, r in enumerate(rr): d.text((960 - d.textlength(r, font=fc) / 2, yb + 58 * k), r, font=fc, fill=g.GRIGIO)
    return im.convert('RGB')

def nitems(tipo, items): return 1 if tipo == 'big' else len(items)

# ----------------------------------------------------------------- glossario / compiti / verifica / quiz
def glossario(att, nvis=12):
    T = dati.GLOSSARIO
    righe = [t for t, _ in T]
    return None

def card_compito(k, testo, fase=0):
    im = g.sfondo(fase); d = ImageDraw.Draw(im); im.alpha_composite(g.logo('bianco', 56), (80, 48))
    spaziato(d, (120, 190), 'COMPITI', font('figb', 28), GIALLO, 6)
    d.text((120, 236), f'Compito {k}', font=font('bri', 84), fill=BIANCO)
    f = font('fig', 42); rr = wrap(d, testo, f, 1560); h = len(rr) * 64 + 60
    d.rounded_rectangle((110, 380, 1810, 380 + h), 20, fill=(250, 252, 255), outline=GIALLO, width=7)
    d.ellipse((136, 408, 158, 430), fill=GIALLO, outline=BN, width=2)
    for i, r in enumerate(rr): d.text((180, 405 + 64 * i), r, font=f, fill=BN)
    return im.convert('RGB')
