#!/usr/bin/env python3
"""PDF delle mappe, A4 orizzontale, tutto vettoriale (testo vero, selezionabile). uso: pdf_mappe.py USCITA.pdf"""
import io, json, os, sys
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI); import render_mappa as rm
MAT = 'Tecnologie dei materiali e dei processi produttivi e organizzativi della moda'; TIT = 'Tessuti'
ARG = [a['titolo'] for a in json.load(open(QUI + '/../scheda_pubblicazione_Parte1.json'))['argomenti']]
H = 1358; PAG = f'@page{{size:297mm 210mm;margin:0}}'
righe = ''.join(f'<div class=bc style="top:{470 + i * 100}px"><b>{i + 1}</b> · {a}</div>' for i, a in enumerate(ARG))
COP = f'''<!doctype html><html lang=it><meta charset=utf-8><style>{rm.css()}{PAG}*{{box-sizing:border-box}}html,body{{margin:0;width:1920px;height:{H}px;overflow:hidden}}
body{{position:relative;-webkit-print-color-adjust:exact;color:#fff;font-family:Figtree;background:radial-gradient(circle at 50% 66%,#1C3A78 0,transparent 45%),radial-gradient(circle at 76% 20%,#12306A 0,transparent 50%),radial-gradient(circle at 27% 58%,#1A2F66 0,transparent 40%),#0B1530}}
.lab{{position:absolute;left:120px;right:120px;top:110px;font-weight:700;font-size:34px;letter-spacing:.18em;color:#FFE600}}.big{{position:absolute;left:120px;top:205px;font:800 130px/1.08 'Bricolage Grotesque'}}
.ch{{position:absolute;left:660px;top:238px;padding:14px 38px;border-radius:44px;background:#FFE600;color:#0B1530;font-weight:700;font-size:56px;letter-spacing:.06em}}
.bc{{position:absolute;left:160px;right:160px;padding:14px 34px;border-radius:18px;border:3px solid rgba(255,255,255,.35);background:rgba(255,255,255,.12);font-size:40px;line-height:1.35}}.bc b{{font-weight:700;color:#FFE600}}</style>
<div class=lab>{MAT.upper()}</div><div class=big>{TIT}</div><div class=ch>MAPPE</div>{righe}</html>'''
w = PdfWriter()
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': 1920, 'height': H})
    def pagina(html):
        t = os.path.abspath(sys.argv[1]) + '.tmp.html'; open(t, 'w').write(html); pg.goto('file://' + t); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        return t
    def stampa():
        r = PdfReader(io.BytesIO(pg.pdf(width='297mm', height='210mm', print_background=True, scale=1122.5 / 1920, margin=dict(top='0', bottom='0', left='0', right='0')))); assert len(r.pages) == 1, len(r.pages); w.add_page(r.pages[0])
    t = pagina(COP); stampa()
    for n in range(1, 6):
        s = json.load(open(f'{QUI}/mappa_{n}.json')); pagina(rm.pagina(s, [x['id'] for x in s['nodi']], [], s['fs'])); pg.wait_for_function('window.__ok===1')
        pg.evaluate('''([n,m,H])=>{const q=document.createElement('div');q.style.cssText='position:absolute;left:0;top:110px;width:1920px;height:1080px';[...document.body.children].forEach(c=>q.appendChild(c));document.body.appendChild(q);
          document.body.style.height=H+'px';document.documentElement.style.cssText='margin:0;height:'+H+'px;overflow:hidden';const st=document.createElement('style');st.textContent='@page{size:297mm 210mm;margin:0}body{-webkit-print-color-adjust:exact}';document.head.appendChild(st);
          const f=document.createElement('div');f.style.cssText='position:absolute;left:60px;bottom:36px;font:700 24px Figtree;color:#2060AF';f.textContent=m+' · Pagina '+n;document.body.appendChild(f)}''', [n + 1, MAT, H]); stampa()
    b.close(); os.remove(t)
w.add_metadata({'/Title': f'{TIT} · Mappe', '/Subject': MAT}); w.write(sys.argv[1]); print(len(w.pages), 'pagine', os.path.getsize(sys.argv[1]) // 1024, 'KB')
