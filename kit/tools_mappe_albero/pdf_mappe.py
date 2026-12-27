#!/usr/bin/env python3
"""PDF delle mappe (A4 orizzontale): copertina = prima pagina della dispensa con in piu' la scritta MAPPE, poi una mappa per pagina
(testo vero, vettoriale), piede 'materia · Pagina N'.
uso: pdf_mappe.py dispensa.pdf "piede" out.pdf mappa1.json mappa2.json ..."""
import sys, os, subprocess, tempfile, json
from pypdf import PdfReader, PdfWriter
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI); import albero
def main():
    disp, piede, out = sys.argv[1:4]; maps = sys.argv[4:]
    wd = tempfile.mkdtemp(prefix='pdfm_'); env = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip(), FOOT=piede, PAGE0='2')
    htmls = []
    for i, m in enumerate(maps):
        M = json.load(open(m)); h = os.path.join(wd, 'm%d.html' % i); open(h, 'w').write(albero.build(M, albero.layout(M))); htmls.append(h)
    r = subprocess.run(['node', os.path.join(QUI, 'pdf_pagine.js'), os.path.join(wd, 'mappe')] + htmls, capture_output=True, text=True, env=env, check=True)
    pagine = r.stdout.split()
    # sovrapposizione MAPPE sulla copertina
    ov = os.path.join(wd, 'ov.html')
    open(ov, 'w').write("""<!doctype html><html><head><meta charset=utf-8><style>@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}@page{size:841.89pt 595.28pt;margin:0}
html,body{margin:0;width:1122.52px;height:793.7px;background:transparent}.m{position:absolute;right:56px;top:46px;font:800 64px Bri;color:#0B1530;background:#FFE600;padding:6px 26px 10px;border-radius:12px;letter-spacing:.06em}</style></head><body><div class=m>MAPPE</div></body></html>""")
    js = os.path.join(wd, 'ov.js'); open(js, 'w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://%s');await p.waitForTimeout(300);await p.pdf({path:'%s',width:'1122.52px',height:'793.7px',printBackground:true,pageRanges:'1'});await b.close()})()" % (ov, os.path.join(wd, 'ov.pdf')))
    subprocess.run(['node', js], check=True, env=env)
    cov = PdfReader(disp).pages[0]; over = PdfReader(os.path.join(wd, 'ov.pdf')).pages[0]
    over.scale_to(float(cov.mediabox.width), float(cov.mediabox.height)); cov.merge_page(over)
    w = PdfWriter(); w.add_page(cov)
    for p in pagine:
        pg = PdfReader(p).pages[0]; pg.scale_to(float(cov.mediabox.width), float(cov.mediabox.height)); w.add_page(pg)
    w.add_metadata({'/Title': 'Mappe'}); w.write(out); print(out, len(pagine) + 1, 'pagine')
main()
