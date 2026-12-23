import json,os,sys,subprocess,html,hashlib
from PIL import Image,ImageFilter
from playwright.sync_api import sync_playwright
B='/work/build'; os.makedirs(B+'/ip',exist_ok=True)
PP=json.load(open(B+'/piano_prof.json')); PEZ=json.load(open(B+'/pezzi.json'))
MAT="IDEAZIONE, PROGETTAZIONE E INDUSTRIALIZZAZIONE DEI PRODOTTI DI MODA"
MATB="Ideazione, progettazione e industrializzazione dei prodotti di moda"
ARG={'A1':'IL COSTUME ARABO-ISLAMICO','A2':'IL COSTUME CINESE','A3':'IL COSTUME GIAPPONESE'}
def prep(f):
    o=f'{B}/ip/{os.path.splitext(f)[0]}.png'
    if os.path.exists(o): return o
    im=Image.open(f'{B}/{f}').convert('RGB'); w,h=im.size
    long=max(w,h)
    if long<1400:
        k=1400/long; im=im.resize((int(w*k),int(h*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=90,threshold=2))
    elif long>2200:
        k=2200/long; im=im.resize((int(w*k),int(h*k)),Image.LANCZOS)
    im.save(o); return o
def mapt(pz,t):
    """tempo originale -> tempo nel pezzo montato"""
    acc=0
    for s,e in pz['keep']:
        if t<s: return acc
        if t<=e: return acc+(t-s)
        acc+=e-s
    return acc
CSS=open(B+'/base.css').read() if os.path.exists(B+'/base.css') else ''
def page(ch,pz,pag,mode,titolo,arg):
    cards=ch['cards']; imgs=PP['IMGS'][str(ch['slide'])]; imgs=[prep(i) for i in imgs]
    if mode=='side': cw,ix,iw=720,820,560
    elif mode=='below': cw,ix,iw=1320,60,1320
    elif mode=='none': cw=1320; ix=iw=0
    else: cw=1320; ix=60; iw=1320
    ch_html=''.join(f'<div class="card" id="c{i}">{html.escape(tx)}</div>' for i,(t,tx) in enumerate(cards) if tx)
    im_html=''.join(f'<img src="file://{p}">' for p in imgs)
    if mode=='side': imb=f'<div id="imgs" style="left:{ix}px;top:215px;width:{iw}px;height:780px">{im_html}</div>'
    elif mode=='below': imb=f'<div id="imgs" style="left:60px;top:640px;width:1320px;height:360px;flex-direction:row">{im_html}</div>'
    elif mode=='full': imb=f'<div id="imgs" style="left:60px;top:215px;width:1320px;height:785px">{im_html}</div>'
    else: imb=''
    n=max(1,len(imgs)); imh=(780-16*(n-1))//n if mode=='side' else (360 if mode=='below' else 785)
    kws=''.join(f'<li>{html.escape(k)}</li>' for k in ch['kw'])
    kwb=f'<div id="kwt">Parole chiave</div><ul id="kw">{kws}</ul>' if kws else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}}
@font-face{{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}}
@font-face{{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}}
@font-face{{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}}
html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530}}
.k{{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}}
.rule{{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}}
.foot{{position:absolute;left:60px;bottom:24px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em}}
#tt{{position:absolute;left:60px;top:104px;width:1320px;font:800 60px/1.05 Bri;color:#2060AF}}
#cards{{position:absolute;left:60px;top:215px;width:{cw}px;display:flex;flex-direction:column;gap:22px}}
.card{{box-sizing:border-box;padding:18px 28px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.35 Fig;color:#0B1530;opacity:0;transform:translateY(16px);box-shadow:0 6px 18px rgba(80,90,110,.12)}}
.card.on{{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}}
.card.on::before{{content:"";display:inline-block;width:16px;height:16px;border-radius:50%;background:#FFE600;border:2px solid #0B1530;margin-right:14px;vertical-align:middle;position:relative;top:-3px}}
.card.old{{opacity:.62!important}}
#imgs{{position:absolute;display:flex;flex-direction:column;gap:16px;align-items:center;justify-content:flex-start;opacity:0}}
#imgs img{{max-width:100%;max-height:{imh}px;width:auto;height:auto;flex:0 1 auto;box-shadow:0 8px 22px rgba(80,90,110,.28);border-radius:6px;background:#fff}}
#imgs[style*="row"] img{{max-width:32%;min-width:0}}
#ring{{position:absolute;left:1510px;top:120px;width:280px;height:280px;border-radius:50%;box-shadow:0 8px 24px rgba(80,90,110,.35)}}
#band{{position:absolute;left:1470px;top:422px;width:360px;box-sizing:border-box;padding:12px 14px;background:#FFE600;color:#0B1530;text-align:center;border-radius:6px;transform:rotate(-1.5deg);box-shadow:0 6px 14px rgba(80,90,110,.3)}}
#band b{{display:block;font:700 28px FigB}}#band span{{display:block;font:600 18px/1.2 FigS;margin-top:4px}}
#kwt{{position:absolute;left:1450px;top:600px;font:700 22px FigB;letter-spacing:.12em;color:#2060AF;text-transform:uppercase}}
#kw{{position:absolute;left:1450px;top:640px;width:400px;margin:0;padding:0;list-style:none}}
#kw li{{font:700 28px/1.2 FigB;background:#EAF1FB;border:3px solid #2060AF;border-radius:12px;padding:6px 14px;margin:0 0 10px;display:inline-block;margin-right:8px}}
.fade{{opacity:1}}
</style></head><body>
<div class="k">{arg}</div><div class="rule"></div>
<div class="foot">{MAT} · Pagina {pag}</div>
<div id="ring"></div><div id="band"><b>Prof.ssa Piera Caputi</b><span>{MATB}</span></div>
<div id="wrap"><div id="tt">{html.escape(titolo)}</div><div id="cards">{ch_html}</div>{imb}{kwb}</div>
<script>
const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
let T=[],D=1;
function setup(t,d){{T=t;D=d}}
function render(t){{
 const w=document.getElementById('wrap');
 w.style.opacity=Math.min(ease(t/0.3),ease((D-t)/0.3));
 const im=document.getElementById('imgs'); if(im) im.style.opacity=1;
 let cur=-1; T.forEach((x,i)=>{{if(t>=x)cur=i}});
 T.forEach((x,i)=>{{const e=document.getElementById('c'+i); if(!e)return; const p=ease((t-x+0.05)/0.4);
   e.style.opacity=p;e.style.transform='translateY('+(16*(1-p))+'px)';
   e.classList.toggle('on',i==cur);e.classList.toggle('old',i<cur&&i!=cur);}});
}}
</script></body></html>'''
def rendi(piece,pag0,out_prefix):
    pz=PEZ[piece['pezzo']]; ch=piece['chunks']; tot=pz['dur']
    arg=ARG[piece['pezzo'][:2]]
    seq=[]  # (png,nframes)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        cache={}; fr=0
        # tempi di inizio chunk nel pezzo
        st=[max(0,mapt(pz,c['cards'][0][0])) for c in ch]
        st[0]=0.0
        for k,c in enumerate(ch):
            t0=st[k]; t1=st[k+1] if k+1<len(ch) else tot
            T=[mapt(pz,t)-t0 for t,_ in c['cards']]
            tx=[x for x in c['cards']]
            if c['cards'][0][1]=='': T=[0.0]  # solo immagine
            mode=PP['MODE'][str(c['slide'])]; titolo=PP['TIT'][str(c['slide'])]
            pag=pag0+k
            open(f'{B}/pg.html','w').write(page(c,pz,pag,mode,titolo,arg)); pg.goto(f'file://{B}/pg.html'); pg.wait_for_timeout(300)
            D=t1-t0; pg.evaluate(f"setup({json.dumps(T)},{D})")
            n=round(D*30)
            wins=[(0,0.35),(D-0.35,D)]+[(x-0.1,x+0.5) for x in T]
            for f in range(n):
                t=f/30
                anim=any(a<=t<=b for a,b in wins)
                cur=sum(1 for x in T if t>=x)
                key=('s',k,cur) if not anim else ('a',k,f)
                if key not in cache:
                    pg.evaluate(f"render({t})"); fn=f'{B}/fr/{out_prefix}_{k:02d}_{f:05d}.png'; pg.screenshot(path=fn); cache[key]=fn
                fn=cache[key]
                if seq and seq[-1][0]==fn: seq[-1][1]+=1
                else: seq.append([fn,1])
        br.close()
    # fotogrammi mancanti in coda per arrivare a tot
    need=round(tot*30)-sum(n for _,n in seq)
    if need>0: seq[-1][1]+=need
    lst=f'{B}/fr/{out_prefix}.txt'
    with open(lst,'w') as f:
        for fn,n in seq: f.write(f"file '{fn}'\nduration {n/30:.5f}\n")
        f.write(f"file '{seq[-1][0]}'\n")
    return lst,len(ch)
if __name__=='__main__':
    os.makedirs(B+'/fr',exist_ok=True)
    nome=sys.argv[1]; pag0=int(sys.argv[2])
    pc=[x for x in PP['PL'] if x['pezzo']==nome][0]
    lst,n=rendi(pc,pag0,nome)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','14','-preset','veryfast',f'{B}/pz/{nome}_s.mp4'],check=True)
    print(nome,n,'pagine ok')
