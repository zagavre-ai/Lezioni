import json,os,re,subprocess,html as H
from PIL import Image,ImageFilter
import lesson_data as L, plan
from engine import *
W='/work'
os.makedirs(f'{W}/prof',exist_ok=True); os.makedirs(f'{W}/imgs',exist_ok=True)
CARD_W_FULL=1340; CARD_W_IMG=800
def mapper(keeps):
    cum=[];c=0
    for a,b in keeps: cum.append((a,b,c)); c+=b-a
    def f(t):
        for a,b,c0 in cum:
            if a<=t<=b: return c0+t-a
            if t<a: return c0  # dentro una pausa tolta
        return c
    return f,c
def prep_img(name):
    out=f'{W}/imgs/{name}.png'
    if os.path.exists(out): return out
    im=Image.open(f'{W}/pptx/ppt/media/{name}').convert('RGB')
    w,h=im.size; s=max(1,min(4,900/h))
    if s>1:
        im=im.resize((int(w*s),int(h*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=110,threshold=2))
    im.save(out); return out
def est_lines(text,width_chars): 
    return max(1,-(-len(text)//width_chars))
def card_html(g,kws):
    def bold(s):
        s=H.escape(s)
        for k in kws:
            s=re.sub('(?i)(?<![\\w>])('+re.escape(H.escape(k))+')',r'<b>\1</b>',s,count=1)
        return s
    intro=bold(L.fix(g['intro']))
    if g['items']:
        return intro+'<ul>'+''.join('<li>'+bold(L.fix(x))+'</li>' for x in g['items'])+'</ul>'
    return intro
def card_h(g,img):
    cpl=34 if img else 58
    lines=est_lines(g['intro'],cpl)+sum(est_lines('• '+x,cpl-2) for x in g['items'])
    return lines*54+46
def piece_slides(pid,arg,kws,tmap,t_lo,t_hi):
    """gruppi con tempo dentro [t_lo,t_hi] -> slide"""
    gs=[(i,g) for i,g in enumerate(L.GROUPS) if L.GT[i] is not None and t_lo<=L.GT[i]<t_hi]
    def img_of(i):
        r=[n for n,(a,b,_) in L.IMG.items() if a<=i<=b]
        return r
    slides=[];cur=None
    for i,g in gs:
        imgs=img_of(i); has=bool(imgs)
        h=card_h(g,has)
        maxh=800 if not has else 800
        key=tuple(imgs)
        if cur and cur['imgs']==key and len(cur['cards'])<(3 if not has else 2) and cur['h']+h+20<=maxh:
            cur['cards'].append((i,g));cur['h']+=h+20
        else:
            cur={'cards':[(i,g)],'imgs':key,'h':h};slides.append(cur)
    out=[]
    for k,s in enumerate(slides):
        cards=[{'t':round(tmap(L.GT[i]),3),'html':card_html(g,kws)} for i,g in s['cards']]
        imgs=[]
        for n in s['imgs']:
            ti=L.IMG[n][2]
            imgs.append({'src':prep_img(n),'t':round(tmap(ti),3) if ti else cards[0]['t']})
        wide=bool(imgs) and any(card_h(g,True)>560 for _,g in s['cards'])
        out.append({'cards':cards,'imgs':imgs,'wide':wide})
    return out
def scena_html(pid,label,title,kws,slides,dur,page0,out_html):
    # tempi slide
    for k,s in enumerate(slides):
        s['t0']=0 if k==0 else max(0,s['cards'][0]['t']-0.45)
    for k,s in enumerate(slides):
        s['t1']=slides[k+1]['t0'] if k+1<len(slides) else dur+5
        s['page']=page0+k
    D=dict(slides=slides,dur=dur,kws=kws,title=title,label=label,materia=L.MATERIA,tondo=(pid!='none'))
    tpl=open('/work/build/tpl_prof.html').read()
    open(out_html,'w').write(tpl.replace('/*DATA*/','const D='+json.dumps(D,ensure_ascii=False)+';'))
    return slides
