import sys, os, json, pickle, shutil, subprocess, re
sys.path.insert(0,'/home/user/w/code')
from lesson import *
from dispensa import *
from finalize import load_ctx
DEL=f'{W}/consegna';os.makedirs(DEL,exist_ok=True)
def cover(rend):
    it=[dict(id='k',html='<div class=k2>Storia III</div>',x=160,y=300,t_in=0),
        dict(id='t',html='<div class=big style="width:1600px;font-size:96px">Il Seicento, un secolo<br>di crisi e trasformazioni</div>',x=160,y=360,t_in=0),
        dict(id='b',html='<div style="width:260px;height:10px;background:#FFE600;border-radius:5px"></div>',x=160,y=640,t_in=0)]
    still(rend,dark_page(it),5.0,f'{SL}/cover_dispensa.png')
def senza_prof(png):
    """pagina per la dispensa: senza riquadro e fascia del docente; le parole chiave salgono"""
    from PIL import Image, ImageDraw
    out=png[:-4]+'_D.png'
    im=Image.open(png).convert('RGB');kw=im.crop((1400,625,1870,900))
    ImageDraw.Draw(im).rectangle((1380,135,1880,960),fill='white')
    im.paste(kw,(1400,150));im.save(out)
    if os.path.exists(png+'.txt'): open(out+'.txt','w').write(open(png+'.txt').read().replace('Giorgio Mazzotti','').replace('PROF. DI STORIA',''))
    return out
def build_pdfs(rend):
    cover(rend)
    c=load_ctx(1)
    pages=[(f'{SL}/cover_dispensa.png','Storia III. Il Seicento, un secolo di crisi e trasformazioni.',None)]
    for png,testo,num in c.dispensa:
        b=os.path.basename(png)
        if re.match(r'(a\d_win_|intro)',b): png=senza_prof(png)
        pages.append((png,read_txt(png) or testo,num))
    out=f'{DEL}/Storia_Lez18_Parte1_dispensa.pdf'
    pdf(pages,out,'Storia III · Il Seicento, un secolo di crisi e trasformazioni',materia='STORIA III')
    print('dispensa',out,len(pages))
def json_files():
    Q={f'Q{n}':dict(title=f"Quiz {n} · {ARG[n-1]['tit']}",items=QZ[n]) for n in range(1,6)}
    json.dump(Q,open(f'{DEL}/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
    shutil.copy(f'{W}/verifica.json',f'{DEL}/verifica_sbarramento.json') if os.path.exists(f'{W}/verifica.json') else None
    comp=dict(titolo='Compiti · Il Seicento',esercizi=[dict(testo=t) for t in json.load(open(f'{W}/compiti_prof.json'))])
    json.dump(comp,open(f'{DEL}/compiti.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    r=R();build_pdfs(r);json_files();r.close()
