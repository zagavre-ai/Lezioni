# Dispensa A4 orizzontale (identica al video, con testo invisibile) e PDF delle mappe
import json,os,sys,subprocess,glob
from lezione import *
from grafica import *
from prof import slide_html,carica
from scene import *
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Fig','/root/.fonts/Figtree-Regular.ttf'))
DP=f'{W}/disp'; os.makedirs(DP,exist_ok=True)
S_=json.load(open(f'{W}/struttura.json')); P=S_['PAG']
piano=json.load(open(f'{W}/piano_prof.json'))
def su_blu(png):
    fn=f'{DP}/blu_{hname(png)}.png'
    if not os.path.exists(fn):
        bg=subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',bg_blu(),'-frames:v','1',f'{DP}/_bg.png']); 
        B=Image.open(f'{DP}/_bg.png').convert('RGBA'); T=Image.open(png).convert('RGBA'); B.alpha_composite(T); B.convert('RGB').save(fn)
    return fn
def ultimo(nome):
    sc=json.load(open(f'{SC}/sc_{nome}.json')); return sc['stati'][-1][1],sc['bg']
def pagine_dispensa():
    r=R(); pg=r.pg; out={}
    for i,pp in enumerate(piano):
        arg=[a for a in ARG if a['n']==pp['arg']][0]
        for si,s in enumerate(pp['slides']):
            n=P[f'D{i}_{si}']; fn=f'{DP}/p{n:03d}.png'
            if not os.path.exists(fn):
                html=slide_html(arg,s['cards'],-1,n,s['imgs']).replace('</head>','<style>.card{color:#0B1530!important}</style></head>')
                carica(pg,html); pg.screenshot(path=fn)
            out[n]=(fn,[arg['titolo']]+s['cards']+['Parole chiave']+arg['kw'])
    for k in P:
        if k.startswith('D'): continue
        n=P[k]
        if k.startswith('SP'):
            a=int(k[2:]); rk=f'R{a}'; righe=VJ[rk][1:]; cards,idx=merge_cards(righe,3)
            png=stati_cards_sp(r,rk,ARG[a-1]['titolo'],cards,n,rk if img_url(rk) else None)[-1]; out[n]=(png,['Ripasso',ARG[a-1]['titolo']]+cards)
        elif k=='MF':
            ims=[]
            for m in ['M1','M2','M3','M4','M5']:
                ims.append(Image.open(r.shot(mappa_html(m,1+2*len(mappa_struttura(m)[2]),None,n),f'{SC}/MFm_{hname(m,VJ[m],n)}.png')).resize((640,360),Image.LANCZOS))
            G=Image.new('RGB',(1920,1080),'white')
            for j,im in enumerate(ims): G.paste(im,(40+(j%3)*620+ (0),150+(j//3)*400))
            fn=f'{DP}/p{n:03d}.png'; G.save(fn); out[n]=(fn,['Le mappe della lezione']+[mappa_struttura(m)[0] for m in ['M1','M2','M3','M4','M5']])
        else:
            png,bg=ultimo(k); png=su_blu(png) if bg else png
            if k.startswith('A'): testo=VJ[k]
            elif k.startswith('M'): testo=VJ[k]
            else: testo=VJ.get({'RF1':'RF1','GL1':'GL1','CMP':'CMP'}.get(k,k),[k])
            out[n]=(png,testo)
    r.chiudi(); return out
def aggiungi(c,png,testo,H=None):
    w,h=landscape(A4); iw=w; ih=w*1080/1920; y=(h-ih)/2
    c.drawImage(png,0,y,iw,ih)
    t=c.beginText(20,h-30); t.setTextRenderMode(3); t.setFont('Fig',8)
    for line in [schermo(x) for x in testo]:
        for ch in [line[i:i+140] for i in range(0,len(line),140)]: t.textLine(ch)
    c.drawText(t); c.showPage()
def build():
    r=R(); cov=scheda_cover(r,P,solo=True)['stati'][0][1]; covm=scheda_cover(r,P,mappe=True)['stati'][0][1]; r.chiudi()
    pp=pagine_dispensa()
    c=canvas.Canvas(f'{W}/Dispensa.pdf',pagesize=landscape(A4)); c.setTitle(f'{TITOLO}'); c.setAuthor('')
    aggiungi(c,cov,[MATERIA,TITOLO])
    for n in sorted(pp): aggiungi(c,pp[n][0],pp[n][1])
    c.save(); print('dispensa pagine',len(pp)+1)
    # mappe
    r=R(); c=canvas.Canvas(f'{W}/Mappe.pdf',pagesize=landscape(A4)); c.setTitle(f'{TITOLO} · Mappe')
    aggiungi(c,covm,['MAPPE',MATERIA,TITOLO])
    for j,m in enumerate(['M1','M2','M3','M4','M5']):
        png=r.shot(mappa_html(m,1+2*len(mappa_struttura(m)[2]),None,j+1),f'{DP}/mp_{m}_{hname(VJ[m])}.png')
        aggiungi(c,png,VJ[m])
    c.save(); r.chiudi(); print('mappe 6 pagine')
if __name__=='__main__': build()
