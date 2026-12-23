# -*- coding: utf-8 -*-
# Dispensa A4 orizzontale = pagine identiche al video (stesse schermate, stesso ordine), con strato di testo invisibile
import json,os,re,sys,glob,html
sys.path.insert(0,'/work/build')
from contenuti import *
import scene
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
from playwright.sync_api import sync_playwright
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Regular.ttf'))
O='/work/out'; D=O+'/dispensa'; os.makedirs(D,exist_ok=True)
CFG={}
_f=scene.fai
def cap(nome,cfg,total,audio=(),**k):
    CFG[nome]=(cfg,total); return _f(nome,cfg,total,audio,**k)
import lezione
lezione.fai=cap
P=lezione.pezzi(); json.dump(P,open(O+'/pezzi.json','w'),indent=1)
meta=json.load(open(O+'/meta_prof.json'))
def testo(h): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',h))).strip()
def testo_cfg(c):
    t=[]
    for k in ('titolo','sub','argomento'):
        if c.get(k): t.append(c[k])
    t+= [testo(x) for x in c.get('linee',[]) if isinstance(x,str)] if c.get('tipo')!='mappa' else []
    t+= [testo(x) for x in c.get('frasi',[])]+[testo(x) for x in c.get('voci',[]) if isinstance(x,str)]
    t+= [testo(' '.join(v)) for v in c.get('voci',[]) if isinstance(v,(list,tuple))]
    t+= [testo(n['html']) for n in c.get('nodi',[])]+[testo(x) for x in c.get('argomenti',[])]
    if c.get('fin'): t.append(c['fin'])
    return ' · '.join(x for x in t if x)
pagine=[]   # (png, testo)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
    def shot(nome,t):
        cfg,total=CFG[nome]; pg.goto('file://'+f'{scene.O}/{nome}.html'); pg.wait_for_timeout(250); pg.evaluate(f'setCfg({json.dumps(cfg)})'); pg.wait_for_timeout(200)
        pg.evaluate(f'render({t})'); f=f'{D}/{nome}.png'; pg.screenshot(path=f); return f,testo_cfg(cfg)
    for pz in P:
        t=pz['tipo']
        if t in ('cover','titolo','approf','mappa','pillola','quiz','glossario','ripasso','verifica','compiti_intro','compiti'):
            if pz['nome'] in CFG:
                cfg,total=CFG[pz['nome']]
                tt=total-1.0 if t in ('mappa','approf','pillola','glossario','ripasso','compiti') else min(3.0,total-0.3)
                if t=='cover': tt=total-0.8
                pagine.append(shot(pz['nome'],tt))
        elif t=='prof':
            n=pz['n']; st=meta[str(n)]['stati']; sl={}
            for i,(tt,si,k) in enumerate(st): sl[si]=i   # ultimo stato di ogni slide
            # tondo: fotogramma dal pezzo
            for si,i in sorted(sl.items()):
                f=f'{O}/st/s{n}_{i:02d}.png'; im=Image.open(f).convert('RGB')
                tr=st[i][0]; src=f'{D}/r{n}_{si}.png'
                os.system(f'ffmpeg -v error -y -ss {tr+1.0:.2f} -i {O}/pz/prof{n}.mp4 -frames:v 1 {src}')
                fr=Image.open(src).convert('RGB').crop((1500,104,1840,444)); im.paste(fr,(1500,104)); out=f'{D}/p{n}_{si}.png'; im.save(out)
                cards=re.findall(r'<div class="card[^"]*"[^>]*>(.*?)</div>',open(f'{O}/_s.html').read()) if False else []
                pagine.append((out,f'{ARG[n-1]["titolo"]} · {PROF} · {MATERIA}'))
    br.close()
json.dump([(a,b) for a,b in pagine],open(D+'/pagine.json','w'),ensure_ascii=False)
print(len(pagine),'pagine')
