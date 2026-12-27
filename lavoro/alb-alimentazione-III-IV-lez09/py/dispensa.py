# -*- coding: utf-8 -*-
import sys,os,json,re,io
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
from dark import bg
import plan as P, quizdata as QD, kore as Kr
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
OUT=f'{LAV}/out'; D=f'{LAV}/dispensa'; os.makedirs(D,exist_ok=True)
FONT=None
for c in ['/root/.fonts/Figtree-Regular.ttf']+__import__('glob').glob('/usr/share/fonts/**/Figtree*Regular*.ttf',recursive=True)+__import__('glob').glob('/usr/share/fonts/**/DejaVuSans.ttf',recursive=True):
    if os.path.exists(c): FONT=c;break
pdfmetrics.registerFont(TTFont('TXT',FONT))
def circle():
    f=f'{D}/circle.png'
    if not os.path.exists(f):
        sh(['ffmpeg','-y','-v','error','-ss','300','-i',f'{LAV}/../mat/video.mp4','-frames:v','1','-vf','crop=58:58:781:408,scale=122:122:flags=lanczos,hqdn3d=2:2:3:3,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.05:saturation=1.06',f'{D}/c0.png'])
        im=Image.open(f'{D}/c0.png').convert('RGBA'); m=Image.open(f'{OUT}/mask.png').convert('L'); im.putalpha(m); im.save(f)
    return Image.open(f)
def flat(path,prof=False):
    im=Image.open(path).convert('RGBA')
    if 'dark' in path or im.getpixel((5,5))[3]<255:
        b=Image.fromarray(bg(0)).convert('RGBA'); b.alpha_composite(im); im=b
    if prof:
        c=circle(); im.alpha_composite(c,(1569,144))
    return im.convert('RGB')
def prof_pages():
    plan,_=P.assign(); res={}
    for p in plan:
        if p['kind']!='PROF' or p['name']=='D0': continue
        arg=next(a for a in P.ARGS if a['id']==p['arg']); G=P.group(p['units']) if p['units'] else []
        res[p['name']]=[' '.join([arg['label'],arg['titolo']]+[P.expand(i,P.U[i]['t']) for i in g]+P.kw(g[0])) for g in G]
    return res
def texts_for(name,k,png,pt):
    t=png[:-4]+'.txt'
    if os.path.exists(t): return open(t).read()
    if name in pt and k<len(pt[name]): return pt[name][k]
    if re.match(r'^T\d$',name): return P.ARGS[int(name[1])-1]['titolo']
    if re.match(r'^Q\d$',name):
        ttl,items=QD.QUIZ[name]; it=items[k]; return ttl+' '+it['p']+' '+' '.join([it['a']]+it['w'])
    if name=='V':
        it=QD.verifica()[k]; return 'Verifica finale '+it['p']+' '+' '.join([it['a']]+it['w'])
    if name=='CI': return 'Compiti'
    return ''
def pdf(pages,out,w=1600):
    A=landscape(A4); c=canvas.Canvas(out,pagesize=A); W_,H_=A
    for im,txt in pages:
        h=W_*9/16; y=(H_-h)/2
        b=io.BytesIO(); im.resize((w,int(w*9/16)),Image.LANCZOS).save(b,'JPEG',quality=86); b.seek(0)
        from reportlab.lib.utils import ImageReader
        c.drawImage(ImageReader(b),0,y,W_,h)
        if txt:
            t=c.beginText(20,H_-30); t.setTextRenderMode(3); t.setFont('TXT',8)
            for ln in re.sub(r'\s+',' ',txt).strip().split('. '): t.textLine(ln)
            c.drawText(t)
        c.showPage()
    c.save()
def cover(sh,extra=None):
    body=(f'<div class="k">DISPENSA</div>'+(f'<div style="position:absolute;left:90px;top:80px;font:800 56px Bri;color:#FFE600">{extra}</div>' if False else '')+
          f'<div style="position:absolute;left:90px;top:330px;width:1700px;font:800 140px/1.0 Bri;color:#fff">{esc(Kr.TITOLO_LEZ)}</div><div style="position:absolute;left:90px;top:560px;font:600 52px FigS;color:#C9D6F2">{esc(MATERIA)}</div>')
    if extra: body+=f'<div style="position:absolute;left:90px;top:660px;font:800 90px Bri;color:#FFE600;letter-spacing:.1em">{extra}</div>'
    f=f'{D}/cover{extra or ""}.png'; sh.png(body.replace('DISPENSA','VIDEOLEZIONE'),f,css=Kr.CSSD,transparent=True); return f
def main():
    sh=Shot(); pt=prof_pages(); PL=json.load(open(f'{OUT}/plan_pagine.json')); tab=json.load(open(f'{OUT}/tab_pagine.json'))
    names=[p['name'] for p in PL if p['name'] not in ('COV','D0')]
    names+=['G0','Z1','MF','V','CI','K0']
    pages=[(flat(cover(sh)),f'{MATERIA} {Kr.TITOLO_LEZ}')]; mp=[]
    S2=json.load(open(f'{OUT}/S2.json'))
    order=names[:names.index('T4')]+['S2']+names[names.index('T4'):]
    for n in order:
        if n=='MF': continue
        J=json.load(open(f'{OUT}/{n}.json')); pg=J.get('pages',[])
        for k,png in enumerate(pg):
            isprof=bool(re.match(r'^A\d[a-g]$',n))
            pages.append((flat(png,prof=isprof),texts_for(n,k,png,pt)))
    pdf(pages,f'{D}/Dispensa.pdf')
    # mappe
    mc=cover(sh,'MAPPE'); mp=[(flat(mc),f'MAPPE {MATERIA} {Kr.TITOLO_LEZ}')]
    for k in ['M1','M2','M4','M3','M5']:
        png=f'{OUT}/png/{k}_final.png'; t=open(png[:-4]+'.txt').read() if os.path.exists(png[:-4]+'.txt') else ''
        mp.append((flat(png),t))
    pdf(mp,f'{D}/Mappe.pdf'); sh.close()
    print('pagine dispensa',len(pages))
if __name__=='__main__': main()
