# -*- coding: utf-8 -*-
# File di consegna: quiz, verifica, compiti, scheda di pubblicazione, dispensa A4 e PDF delle mappe.
import os, sys, json, random, shutil, subprocess, re
sys.path.insert(0, '/home/user/w/b')
import contenuti as c, scene, slides
import openpyxl
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
CONS = '/home/user/w/cons'; os.makedirs(CONS, exist_ok=True)
XLSX = '/home/user/w/mat/l17/DOMANDE LEZIONE 17.xlsx'
def mescola(opts, seed):
    r = random.Random(seed); idx = list(range(len(opts))); r.shuffle(idx)
    return [opts[i] for i in idx], idx.index(0)
def quiz_json():
    Q = {}
    for i, qs in enumerate(c.QUIZ, 1):
        L = []
        for k, q in enumerate(qs, 1):
            o, ok = mescola(list(q[1:]), i * 100 + k)
            L.append(dict(n=k, testo=q[0], opzioni=o, corretta=ok))
        Q[f'Q{i}'] = dict(title=f"Quiz {i} · {c.ARG[i-1]['t']}", soglia=80, domande=L)
    json.dump(Q, open(f'{CONS}/quiz_argomenti.json', 'w'), ensure_ascii=False, indent=1); return Q
def verifica_json():
    ws = openpyxl.load_workbook(XLSX).active; L = []
    for k, r in enumerate(list(ws.iter_rows(values_only=True))[1:], 1):
        if not r[0]: continue
        o, ok = mescola([r[1], r[2], r[3], r[4]], 700 + k)
        L.append(dict(n=k, testo=str(r[0]).strip(), opzioni=[str(x).strip() for x in o], corretta=ok))
    V = dict(titolo='Verifica finale · ' + c.TITOLO, soglia=80, domande=L)
    json.dump(V, open(f'{CONS}/verifica_finale.json', 'w'), ensure_ascii=False, indent=1)
    shutil.copy(XLSX, f'{CONS}/verifica_finale.xlsx'); return V
def compiti_json():
    C = dict(titolo='Compiti · ' + c.TITOLO, esercizi=[dict(testo=t) for t in c.COMPITI])
    json.dump(C, open(f'{CONS}/compiti.json', 'w'), ensure_ascii=False, indent=1)
def scheda(tl, dur):
    st = {n: t for n, t, l in tl}; Q = json.load(open(f'{CONS}/quiz_argomenti.json'))
    arg = [dict(n=i, titolo=c.ARG[i-1]['t'], inizio_s=round(st[f'T{i}'], 3), quiz_s=round(st[f'Q{i}'], 3)) for i in range(1, 6)]
    S = dict(materia='Psicologia', titolo=c.TITOLO + ' · Parte 1', durata_s=round(dur, 2), argomenti=arg, quiz=Q, t_verifica=round(st['VER'], 3), t_compiti=round(st['CI'], 3))
    json.dump(S, open(f'{CONS}/scheda_pubblicazione_Parte1.json', 'w'), ensure_ascii=False, indent=1)
# ---------- PDF ----------
def testo_pagina(k):
    """testo (strato invisibile) di ogni pagina"""
    if k == 'cover': return [c.MATERIA + ' · VIDEOLEZIONE', c.TITOLO]
    if k in c.S: return [c.S[k]['title']] + [b + t for b, t in c.S[k]['cards']] + c.S[k]['kw']
    if k in scene.KIND_T: return [scene.KIND_T[k][0]] + scene.KIND_T[k][1]
    return [k]
def pagine_png(R, ordine, out_dir, solo_cover_titolo=False, extra=None):
    os.makedirs(out_dir, exist_ok=True); P = json.load(open('/home/user/w/b/pagine.json')); files = []
    for k in ordine:
        f = f'{out_dir}/{P[k]:02d}_{k}.png'
        if k == 'cover':
            htm = scene.cover_html(False).replace("<div class=abs style='left:80px;top:372px", "<div class=abs style='display:none;left:80px;top:372px"); R.load(htm, 'd'); R.shot(f, 0, 1.0)
        elif k in c.S:
            sl = c.S[k]; R.load(slides.teacher_html(sl, c.ARG[sl['a']]['lab'], sl['a'] + 1, P[k], box=False).replace("width:1306px;display:flex", "width:1760px;display:flex"), 'd'); R.shot(f, -1)
        elif k.startswith('AP'):
            kind, arg = [(kk, a) for a, L in c.APPROF.items() for (n, t, kk) in L if n == k][0]
            R.load(scene.approf_html(kind, arg, scene.TIT_APP[k], P[k])[0], 'd'); R.shot(f, 99, 1.0)
        elif k.startswith('S') and k[1:].isdigit():
            R.load(scene.schema_html(int(k[1:]) - 1, P[k]), 'd'); R.shot(f, 99, 1.0)
        elif k == 'GLOSS': R.load(scene.gloss_html(P[k]), 'd'); R.shot(f, 99, 1.0)
        elif k == 'MAPPA': R.load(scene.map_html(P[k]), 'd'); R.shot(f, 99, 1.0)
        elif k.startswith('COMP'): R.load(scene.compiti_html(int(k[-1]) - 1, P[k]), 'd'); R.shot(f, 99, 1.0)
        files.append((k, f))
    return files
def pdf(files, out, testi):
    W, H = landscape(A4); cv = canvas.Canvas(out, pagesize=(W, H)); cv.setTitle(c.TITOLO + ' · Psicologia'); cv.setAuthor('Centro Studi Telesio')
    for k, f in files:
        h = W * 1080 / 1920; cv.drawImage(f, 0, (H - h) / 2, W, h)
        t = cv.beginText(20, H - 20); t.setTextRenderMode(3); t.setFont('Helvetica', 8)
        for line in testi(k): t.textLine(line)
        cv.drawText(t); cv.showPage()
    cv.save()
