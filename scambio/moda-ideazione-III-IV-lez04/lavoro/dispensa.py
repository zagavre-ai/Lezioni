import sys,os,json
sys.path.insert(0,'/tmp/lez/work')
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image
from playwright.sync_api import sync_playwright
W='/tmp/lez/work'
import glob
ff=glob.glob('/root/.fonts/Figtree*Regular*.ttf')+glob.glob('/root/.fonts/*Figtree*.ttf')
pdfmetrics.registerFont(TTFont('F',ff[0]))
def seq():
    L=['cover','T1']+[f'D1_{i}' for i in range(6)]+['A1','M1','R1','Q1','T2']+[f'D2a_{i}' for i in range(15)]+['A2a']+[f'D2b_{i}' for i in range(9)]+['A2b']+[f'D2c_{i}' for i in range(5)]+['M2','R2','Q2','T3']+[f'D3_{i}' for i in range(7)]+['A3','M3','R3','Q3','T4']+[f'D4a_{i}' for i in range(6)]+['A4','D4b_0','M4','R4','Q4','GL','RF1','RF2','RF3','RF4','VER','CI','COMPITI']
    return L
def png(n):
    if '_' in n and n[0]=='D':
        a,b=n.split('_'); return f'{W}/out/disp/{a}_s{b}.png'
    return f'{W}/out/{n}.png'
def htm(n): return f'{W}/scenes/{n}.html'
def build(out,names,cover_extra=None,pages=None):
    pw=sync_playwright().start(); br=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
    PW,PH=landscape(A4); h=PW*1080/1920; y0=(PH-h)/2
    c=canvas.Canvas(out,pagesize=(PW,PH)); c.setTitle('Il costume egeo'); c.setAuthor('')
    for n in names:
        p=png(n)
        if n=='cover' and cover_extra: p=cover_extra
        c.drawImage(ImageReader(p),0,y0,PW,h)
        try:
            pg.goto('file://'+htm(n)); pg.wait_for_timeout(150); pg.evaluate('render(-1)')
            t=pg.evaluate('document.body.innerText')
        except Exception as e: t=''
        t=' '.join(t.split())
        if n=='cover' and cover_extra: t='MAPPE '+t
        to=c.beginText(20,PH-30); to.setTextRenderMode(3); to.setFont('F',8)
        words=t.split(); line=''
        for w in words:
            if len(line)+len(w)>150: to.textLine(line); line=w
            else: line=(line+' '+w).strip()
        to.textLine(line); c.drawText(to); c.showPage()
    c.save(); br.close(); pw.stop()
if __name__=='__main__':
    which=sys.argv[1]
    if which=='dispensa': build(f'{W}/deliver/Dispensa_Il_costume_egeo.pdf',seq())
    else:
        # copertina con MAPPE
        pw=sync_playwright().start(); br=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+htm('cover')); pg.wait_for_timeout(300); pg.evaluate('render(-1)')
        pg.evaluate("""const d=document.createElement('div');d.textContent='MAPPE';d.style.cssText='position:absolute;left:100px;top:850px;font:800 90px Bri;color:#2060AF;letter-spacing:.06em';document.body.appendChild(d)""")
        pg.screenshot(path=f'{W}/out/cover_mappe.png'); br.close(); pw.stop()
        build(f'{W}/deliver/Mappe_Il_costume_egeo.pdf',['cover','M1','M2','M3','M4'],cover_extra=f'{W}/out/cover_mappe.png')
