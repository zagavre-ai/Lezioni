import json, subprocess, os, sys
from playwright.sync_api import sync_playwright
B='/tmp/claude-0/s/025261202947/scratchpad/lez05/build'
MAT="Tecnologie dei materiali e dei processi produttivi e organizzativi della moda"
def browser(p): return p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('&lt;br&gt;','<br>')
def slide_html(label, title, cards, kw, page, k, tondo=True):
    """k = numero di card accese (1..n); la k-esima è la card in corso."""
    h=f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="file://{B}/common.css"><body>'
    h+=f'<div class=k>{esc(label)}</div><div class=rule></div><div class=tt>{esc(title)}</div>'
    # card: impilate dall'alto con altezza = testo; la posizione si calcola in JS
    h+='<div id=stack style="position:absolute;left:0;top:0">'
    for i,c in enumerate(cards):
        if i<k: h+=f'<div class="card{" on" if i==k-1 else ""}">{esc(c)}</div>'
    h+='</div>'
    if tondo:
        h+='<div class=ring></div>'
    h+=f'<div class=band><div class=n>Prof.ssa Piera Caputi</div><div class=m>{MAT}</div></div>'
    if kw:
        h+='<div class=pc><h4>PAROLE CHIAVE</h4>'+''.join(f'<span>{esc(x)}</span>' for x in kw[:5])+'</div>'
    h+=f'<div class=foot><div>{MAT}</div><div>Pagina {page}</div></div>'
    h+='''<script>
let y=0; const tt=document.querySelector('.tt'); y=Math.max(250, tt.offsetTop+tt.offsetHeight+34);
document.querySelectorAll('.card').forEach(c=>{c.style.top=y+'px'; y+=c.offsetHeight+28;});
</script>'''
    return h

from contenuti import *
IMGDIR='/tmp/claude-0/s/025261202947/scratchpad/wt_voci/scambio/moda-tecnologie-III-lez05/img'
def imgpath(n):
    p=f'{IMGDIR}/{n}.png'
    if os.path.exists(p): return p
    q=f'{B}/tmpimg/{n}.png'
    if not os.path.exists(q):
        from PIL import Image, ImageDraw
        im=Image.new('RGB',(900,1200),(250,244,235)); d=ImageDraw.Draw(im); d.rectangle((40,40,860,1160),outline=(200,190,170),width=6)
        d.text((80,80),'SEGNAPOSTO '+n,fill=(120,110,100)); im.save(q)
    return q
TOPICS=[a['brev'] for a in ARG]
def lista_arg(hi=-1,cls=''):
    h='<div class="lst %s" style="position:absolute;left:60px;top:%dpx">'%(cls,520)
    for i,t in enumerate(TOPICS):
        h+=f'<div class="li{" hi" if i==hi else ""}"><i>{i+1}</i><span>{esc(t)}</span></div>'
    return h+'</div>'
LISTCSS='''<style>
.li{display:flex;align-items:center;gap:20px;font:600 40px/1 FigS;margin:0 0 14px;padding:6px 18px 6px 6px;border-radius:40px;width:max-content;opacity:.7}
.li i{display:inline-flex;width:56px;height:56px;border:3px solid #0B1530;border-radius:50%;align-items:center;justify-content:center;font:600 32px FigS;font-style:normal}
.li.hi{background:#FFE600;opacity:1;box-shadow:0 4px 12px rgba(80,90,110,.3)}
.big{position:absolute;left:60px;top:150px;font:800 190px/1 Bri;color:#0B1530}
.sub{position:absolute;left:66px;font:700 34px FigB;color:#2060AF}
.fig{position:absolute;object-fit:contain}
</style>'''
def copertina_html(tondo, img=True, hi=-1, page=None):
    h=f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="file://{B}/common.css">{LISTCSS}<body>'
    h+=f'<div class=k>{esc(MATERIA.upper())}</div><div class=rule></div>'
    h+='<div class=big>Tessitura</div><div class=sub style="top:350px;font-size:54px;font-family:Bri;font-weight:800">Parte II</div>'
    h+='<div class=sub style="top:430px">Tecnico Sistema Moda · III anno</div>'
    h+=lista_arg(hi)
    if tondo:
        h+='<div class=ring></div>'
        h+=f'<div class=band><div class=n>Prof.ssa Piera Caputi</div><div class=m>{MAT}</div></div>'
        h+=f'<div class=fig style="left:1500px;top:440px;width:340px;height:520px;background:url(file://{imgpath("IMG_copertina")}) 52% center/auto 100% no-repeat"></div>'
    else:
        h+=f'<div class=fig style="left:1180px;top:110px;width:680px;height:880px;background:url(file://{imgpath("IMG_copertina")}) 52% center/auto 100% no-repeat"></div>'
    h+=f'<div class=foot><div>{MAT}</div><div>{"Pagina "+str(page) if page else ""}</div></div>'
    return h
def argomenti_html(hi, page):
    h=f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="file://{B}/common.css">{LISTCSS}<body>'
    h+=f'<div class=k>TESSITURA · PARTE II</div><div class=rule></div><div class=tt>Gli argomenti della lezione</div>'
    h+=lista_arg(hi).replace('top:520px','top:250px').replace('class="lst','class="lst L')
    h+='<div class=ring></div>'
    h+=f'<div class=band><div class=n>Prof.ssa Piera Caputi</div><div class=m>{MAT}</div></div>'
    h+=f'<div class=foot><div>{MAT}</div><div>Pagina {page}</div></div>'
    return h
