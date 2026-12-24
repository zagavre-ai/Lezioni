# -*- coding: utf-8 -*-
import json,re,os
from playwright.sync_api import sync_playwright
from tempi import units_t
from PIL import Image
MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
ARG=[('INTRO','Il ’600 europeo',0,1),('A1','Il costume spagnolo',2,25),('A2','Il costume olandese',26,43),('A3','Il costume inglese',44,69),('A4','Il costume francese',70,106),('A5','La reinterpretazione contemporanea',107,113)]
IMG={6:['s06_1'],7:['s07_1'],9:['s09_1'],10:['s10_1'],12:['s12_1','s12_2'],13:['s13_1'],14:['s14_1','s14_2'],15:['s15_1','s15_2','s15_3'],17:['s17_1','s17_2'],19:['s19_1'],20:['s20_1','s20_2','s20_3','s20_4'],21:['s21_1'],22:['s22_1']}
EXTRA={6:['s04_2'],7:['s04_2'],11:['s03_1','s04_1'],12:['s03_1','s04_1'],13:['s03_1','s04_1']}   # unità -> immagini aggiunte (dai file della prof, solo dove la prof parla di quel capo)
DIR='/work/build/img_up/'
def fix(runs):
    full=''.join(r[0] for r in runs)
    rep=[("dotati di tacco","dotate di tacco"),("protetti nel fango","protette nel fango"),("padri pellegrini","Padri Pellegrini"),("trent'anni","Trent'anni")]
    new=full
    for a,b in rep: new=new.replace(a,b)
    if new.rstrip().endswith(','): new=new.rstrip()[:-1]+'.'
    if len(new)!=len(full): new=new  # nessuna sostituzione cambia la lunghezza, tranne eventuale spazio finale
    out=[];pos=0
    for t,bd in runs:
        seg=new[pos:pos+len(t)]; pos+=len(t); out.append([seg,bd])
    s=''.join(x[0] for x in out)
    return out
def html_card(runs,lista):
    runs=fix(runs); runs=[[re.sub(r'\s+',' ',t),b] for t,b in runs]
    s=''.join(t for t,b in runs).strip()
    if lista:
        runs[0][0]=runs[0][0].lstrip(); runs[0][0]=runs[0][0][:1].upper()+runs[0][0][1:]
        if runs[-1][0].rstrip().endswith(';'): runs[-1][0]=runs[-1][0].rstrip()[:-1]+'.'
    h=''.join(('<b>%s</b>'%t if b else t) for t,b in runs).strip()
    return h
def kws(us):
    seen=[];
    for u in us:
        for t,b in u['runs']:
            t=re.sub(r'[;.,:]+$','',t.strip())
            if b and 3<len(t)<=34 and t.lower() not in [s.lower() for s in seen]: seen.append(t)
    return seen[:5]
def immagini(sl,uidx):
    L=list(IMG.get(sl,[]))
    for k in EXTRA.get(uidx,[]):
        if k not in L: L.append(k)
    return L
def wide_ok(L):
    if len(L)!=1: return False
    w,h=Image.open(DIR+L[0]+'.jpg').size; return w/h>=1.9
def main():
    U=units_t()
    for i,u in enumerate(U): u['i']=i
    out={}
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file:///work/build/html/slide.html')
        for key,title,a,b in ARG:
            us=U[a:b+1]
            if key=='INTRO':
                tx="La lezione esamina la storia e l'evoluzione della moda europea del Seicento per reinterpretarla in chiave moderna attraverso illustrazioni e progetti di fashion design contemporaneo."
                us=[dict(runs=[[tx,False]],text=tx,t0=1.8,slide=1,i=-1)]+us
            # misura le altezze
            def H(units_):
                spec=dict(label='',title='',materia=MAT,pagina=0,tondo=True,cards=[dict(html=html_card(u['runs'],u['text'][:1].islower()),t=0) for u in units_],imgs=[],kw=[],wide=False)
                pg.evaluate('p=>setPage(p)',spec); return pg.evaluate('measure()')
            hs=H(us)
            for u,h in zip(us,hs): u['h']=h
            # pagine: per slide
            pages=[];cur=None
            for u in us:
                imgs=immagini(u['slide'],u['i'])
                w=wide_ok(imgs); budget=430 if w else 810
                if cur and cur['slide']==u['slide'] and len(cur['us'])<3 and cur['hsum']+u['h']<=cur['budget'] and cur['imgs']==imgs:
                    cur['us'].append(u);cur['hsum']+=u['h']
                else:
                    cur=dict(slide=u['slide'],us=[u],hsum=u['h'],imgs=imgs,wide=w,budget=budget);pages.append(cur)
            res=[]
            for pgd in pages:
                res.append(dict(slide=pgd['slide'],imgs=[DIR+k+'.jpg' for k in pgd['imgs']],wide=pgd['wide'],kw=kws(pgd['us']),
                  cards=[dict(html=html_card(u['runs'],u['text'][:1].islower()),t0=u['t0'],i=u['i']) for u in pgd['us']]))
            out[key]=dict(title=title,pages=res)
            print(key,len(res),'pagine; card',len(us),'; max h',max(u['h'] for u in us))
        br.close()
    json.dump(out,open('/work/build/pagine.json','w'),ensure_ascii=False,indent=1)
if __name__=="__main__": main()
