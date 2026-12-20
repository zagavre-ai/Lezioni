# -*- coding: utf-8 -*-
# Dispensa A4 (stesse pagine del video, testo invisibile) e PDF delle mappe.
import os, json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
import contenuto as C, gfx, montaggio as M
from montaggio import pag, PAGINE, assegna_pagine, PNG
assegna_pagine()
OUT = '/home/user/w/b/consegna'; os.makedirs(OUT, exist_ok=True)
def pagine():
    res = []   # (numero, html, testi)
    for key, n in sorted(PAGINE.items(), key=lambda kv: kv[1]):
        if key == 'cover':
            h = gfx.copertina(C.TITOLO, None, cam=False, pagina=n); t = ['SCIENZE UMANE', C.TITOLO]
        elif key == 'argomenti':
            h = gfx.argomenti_scheda(C.ARGOMENTI, n, None); t = ['Gli argomenti di oggi'] + ['%d · %s' % (i + 1, a) for i, a in enumerate(C.ARGOMENTI)]
        elif key[0] == 'slide':
            k = [kk for kk in C.SLIDES if any(s['id'] == key[1] for s in C.SLIDES[kk])][0]
            s = [s for s in C.SLIDES[k] if s['id'] == key[1]][0]; idx = s['pagine'][key[2]]
            label = s.get('etichetta') or '%02d · %s' % (k, C.ARG_BREVI[k - 1])
            h = gfx.slide(label, s['titolo'], [(s['carte'][i][0], s['carte'][i][1]) for i in idx], None, n, s['pk'], True)
            t = [label, s['titolo']] + ['%s %s' % (s['carte'][i][0], s['carte'][i][1]) for i in idx] + ['Parole chiave: ' + ', '.join(s['pk'])]
        elif key[0] == 'pillola':
            tit, righe = C.PILLOLE[key[1]]; h = gfx.pillola('RIPASSO', tit, righe, len(righe) - 1, n); t = [tit] + righe
        elif key[0] == 'glossario':
            vis = C.GLOSSARIO[key[1] * 5:(key[1] + 1) * 5]; h = gfx.glossario(vis, n); t = ['Glossario'] + ['%s · %s' % x for x in vis]
        elif key == 'ripasso':
            h = gfx.riepilogo('Che cosa abbiamo visto', C.RIEPILOGO, None, n); t = ['Ripasso finale'] + ['%s — %s' % x for x in C.RIEPILOGO]
        elif key == 'compiti':
            h = gfx.compiti(C.COMPITI, None, n); t = ['Compiti'] + C.COMPITI
        res.append((n, h, t))
    return res
def pdf(path, pg):
    c = canvas.Canvas(path, pagesize=landscape(A4)); W, H = landscape(A4)
    ih = W * 1080 / 1920
    for png, testi, titolo in pg:
        c.drawImage(ImageReader(png), 0, (H - ih) / 2, W, ih)
        to = c.beginText(20, H - 40); to.setTextRenderMode(3); to.setFont('Helvetica', 10)
        for t in testi:
            to.textLine(t.encode('latin-1', 'replace').decode('latin-1') if False else t)
        c.drawText(to); c.showPage()
    c.setTitle(titolo); c.save()
if __name__ == '__main__':
    jobs = []; pg = []
    for n, h, t in pagine():
        p = '%s/disp_%02d_%s.png' % (PNG, n, gfx.key(h)); jobs.append((h, p)); pg.append((p, t, n))
    print(gfx.render_all(jobs))
    pdf(OUT + '/Scienze_umane_Le_principali_sociologie_del_Novecento_dispensa_A4.pdf', [(p, t, 'Dispensa') for p, t, n in pg])
    # mappe
    jobs = []; mp = []
    hc = gfx.copertina(C.TITOLO, C.ARGOMENTI, cam=False, pagina=None, mappe=True); pc = '%s/mapcov_%s.png' % (PNG, gfx.key(hc)); jobs.append((hc, pc))
    mp.append((pc, ['MAPPE', 'SCIENZE UMANE', C.TITOLO], ''))
    for mk in (1, 2, 3, 4):
        m = C.MAPPE[mk]; h = gfx.mappa(m['domanda'], m['nodi'], m['archi'], len(m['ordine']), None); p = '%s/mapfin_%d_%s.png' % (PNG, mk, gfx.key(h)); jobs.append((h, p))
        mp.append((p, [m['domanda']] + [nd['t'] for nd in m['nodi'].values()], ''))
    print(gfx.render_all(jobs))
    pdf(OUT + '/Scienze_umane_Le_principali_sociologie_del_Novecento_MAPPE_A4.pdf', [(p, t, 'MAPPE') for p, t, x in mp])
    print('ok')
