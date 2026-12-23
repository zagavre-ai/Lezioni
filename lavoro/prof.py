# Pezzi della prof: slide a card intere sincronizzate, tondo ripulito, audio pulito
import json,os,re,sys,bisect,subprocess,math,shutil
from lezione import *
from grafica import *
from PIL import Image,ImageFilter,ImageDraw
import numpy as np
FPS=30
def fr(t): return round(t*FPS)/FPS
OUT=f'{W}/prof'; os.makedirs(OUT,exist_ok=True)
PX=f'{S}/lez/px/ppt/media'
# ---------- immagini del PDF, ingrandite con qualità ----------
def img_prep(i):
    out=f'{OUT}/img{i}.png'
    if os.path.exists(out): return out
    src=f'{PX}/image{i}.'+('jpeg' if i in (1,3,4,21) else 'png')
    im=Image.open(src).convert('RGB'); w,h=im.size
    f=max(1.0,min(3.0,1400/max(w,h*1.0)))
    if f>1.05:
        im=im.resize((int(w*f),int(h*f)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=70,threshold=2))
    im.save(out); return out
# ---------- frasi -> card ----------
def carica_frasi():
    F=json.load(open(f'{W}/../../../../../home/user/Lezioni/lavoro/frasi.json')) if False else json.load(open('/home/user/Lezioni/lavoro/frasi.json'))
    segs=json.load(open(f'{W}/trasc.json')); starts=[s['inizio'] for s in segs]
    # unisci frammento "a squame ..." alla voce armilla
    out=[]
    for f in F:
        if f['t'].startswith('a squame con occhi') and out: out[-1]['t']=out[-1]['t'].rstrip('.;')+', '+f['t']; continue
        out.append(dict(f))
    for f in out:
        t=f['t'].strip()
        t=t[0].upper()+t[1:]
        if t.endswith(';'): t=t[:-1]+'.'
        if t.endswith(':') is False and t[-1] not in '.?!:': t+='.'
        f['card']=t
        # aggancia l'inizio all'inizio del segmento di parlato più vicino
        k=bisect.bisect_right(starts,f['ini']+0.6)-1
        cand=[starts[j] for j in range(max(0,k-1),min(len(starts),k+2))]
        f['t0']=min(cand,key=lambda x:abs(x-f['ini']))
    return out
# ---------- misura altezze con il browser ----------
_n=[0]
def carica(pg,html):
    _n[0]+=1; fn=f'{OUT}/_tmp_{os.getpid()}.html'
    open(fn,'w').write(html); pg.goto('file://'+fn); pg.wait_for_timeout(120)
class Misura:
    def __init__(s):
        from playwright.sync_api import sync_playwright
        s.p=sync_playwright().start(); s.br=s.p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        s.pg=s.br.new_page(viewport={'width':1920,'height':1080})
    def altezze(s,testi,larg):
        h=''.join(f'<div class="card" style="position:relative;width:{larg}px;left:0">{esc(t)}</div>' for t in testi)
        carica(s.pg,pagina(f'<div id="c">{h}</div>'))
        return s.pg.evaluate("[...document.querySelectorAll('.card')].map(e=>e.getBoundingClientRect().height)")
    def chiudi(s): s.br.close(); s.p.stop()
GAP=22; TOP0=150; BOT=1000
def raggruppa(frasi_pezzo,M):
    """Gruppi di max 3 card per slide (2 se c'è un'immagine)."""
    slides=[];cur=[]
    def img_di(f): return IMG_PAG.get(f['p0'],[])
    def chiudi():
        if cur: slides.append(list(cur)); cur.clear()
    for f in frasi_pezzo:
        cur.append(f)
        imgs=img_di(cur[0]); larg=820 if imgs else 1300
        hs=M.altezze([c['card'] for c in cur],larg)
        tot=sum(hs)+GAP*(len(cur)-1)+0
        maxc=2 if imgs else 3
        if len(cur)>maxc or TOP0+tot>BOT:
            last=cur.pop(); chiudi(); cur.append(last)
        elif f.get('p0')!=cur[0].get('p0') and len(cur)>1 and IMG_PAG.get(f['p0'])!=IMG_PAG.get(cur[0]['p0']):
            last=cur.pop(); chiudi(); cur.append(last)
    chiudi(); return slides
def pausa_map(da,a):
    """intervalli tenuti dell'originale (pause >1,2 s accorciate a 0,6 s)"""
    keep=[];t=da
    for x,y in sorted(PAUSE):
        if da<x<a and y-x>1.2:
            keep.append((t,x+0.3)); t=y-0.3
    keep.append((t,a)); return [(fr(p),fr(q)) for p,q in keep]
def tmap(keep):
    segs=[];acc=0.0
    for p,q in keep: segs.append((p,q,acc)); acc+=q-p
    def f(t):
        for p,q,a in segs:
            if t<=q: return a+max(0,t-p)
        return acc
    return f,acc
# ---------- HTML della slide ----------
def slide_html(arg,cards,active,page,imgs):
    larg=820 if imgs else 1300
    cs=''
    for i,c in enumerate(cards):
        cs+=f'<div class="card{" on" if i==active else ""}" style="position:relative;left:0;width:{larg}px">{esc(c)}</div>'
    col=f'<div style="position:absolute;left:60px;top:{TOP0}px;width:{larg}px;display:flex;flex-direction:column;gap:{GAP}px">{cs}</div>'
    im=''
    if imgs:
        n=len(imgs); x0=930; wmax=1380-x0; hmax=840
        ims=[Image.open(img_prep(i)).size for i in imgs]
        if n==1:
            w,h=ims[0]; s=min(wmax/w,hmax/h); w2,h2=int(w*s),int(h*s)
            im+=f'<img class="img" src="file://{img_prep(imgs[0])}" style="left:{x0+(wmax-w2)//2}px;top:{TOP0}px;width:{w2}px;height:{h2}px">'
        else:
            hh=(hmax-20*(n-1))//n
            for k,i in enumerate(imgs):
                w,h=ims[k]; s=min(wmax/w,hh/h); w2,h2=int(w*s),int(h*s)
                im+=f'<img class="img" src="file://{img_prep(i)}" style="left:{x0+(wmax-w2)//2}px;top:{TOP0+k*(hh+20)}px;width:{w2}px;height:{h2}px">'
    t=arg['titolo']; due=' due' if len(t)>34 else ''
    body=(f'<div class="lab">{esc(TITOLO)}</div><div class="tit{due}">{esc(t)}</div>'+col+im+
          f'<div class="foot">{esc(MATERIA)} · Pagina {page}</div>'+bandhtml()+kwhtml(arg['kw']))
    return pagina(body)
# ---------- stati, transizioni, composizione ----------
TX,TY,TD=1650,178,124      # centro e diametro del tondo
def asset_tondo():
    m=f'{OUT}/mask.png'
    if not os.path.exists(m):
        k=4; im=Image.new('L',(TD*k,TD*k),0); ImageDraw.Draw(im).ellipse([0,0,TD*k-1,TD*k-1],fill=255); im.resize((TD,TD),Image.LANCZOS).save(m)
    r=f'{OUT}/ring.png'
    if not os.path.exists(r):
        k=4; R=150; im=Image.new('RGBA',(R*k,R*k),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.ellipse([6*k,6*k,(R-6)*k,(R-6)*k],outline=(255,230,0,255),width=9*k)
        im=im.resize((R,R),Image.LANCZOS); im.save(r)
    return m,r
def render_stati(piano_pezzo,idx,pagine):
    """PNG di tutti gli stati; ritorna per slide: [png_senza_evidenza,png_card0,...]"""
    from playwright.sync_api import sync_playwright
    arg=[a for a in ARG if a['n']==piano_pezzo['arg']][0]
    res=[]
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        for si,s in enumerate(piano_pezzo['slides']):
            row=[]
            for j in range(-1,len(s['cards'])):
                fn=f'{OUT}/st_{idx}_{si}_{j+1}.png'
                if not os.path.exists(fn):
                    carica(pg,slide_html(arg,s['cards'],j,pagine[si],s['imgs']))
                    pg.screenshot(path=fn)
                row.append(fn)
            res.append(row)
        br.close()
    return res
def blend(a,b,n,tag,idx,prefix):
    A=Image.open(a).convert('RGB');B=Image.open(b).convert('RGB');out=[]
    for k in range(1,n+1):
        al=k/(n+1); al=al*al*(3-2*al)
        fn=f'{OUT}/bl_{prefix}_{tag}_{k}.png'
        if not os.path.exists(fn): Image.blend(A,B,al).save(fn)
        out.append(fn)
    return out
def timeline_pezzo(pp,idx,stati,f):
    """lista (png,durata_frame) per tutto il pezzo (tempo locale, senza pad)"""
    tot=f(pp['a'])
    ev=[]   # (t_locale, png, tipo)
    for si,s in enumerate(pp['slides']):
        t0s=[f(t) for t in s['t0']]
        for j,t in enumerate(t0s):
            ev.append((t,stati[si][j+1],'slide' if j==0 else 'hi'))
    seq=[(0.0,stati[0][0])]   # parte dalla prima slide senza evidenza
    ev.sort()
    frames=[];cur=stati[0][0];tcur=0.0
    # trasforma eventi in cambi con transizione
    cambi=[]
    for t,png,tipo in ev:
        d=0.30 if tipo=='slide' else 0.22
        start=max(0.0,t-d/2)
        cambi.append((start,d,png,tipo))
    # costruzione per fotogramma
    nF=int(round(tot*FPS)); out=[]  # png per fotogramma
    ci=0;cur=stati[0][0];nxt=None
    timeline=[]
    pos=0
    for k,(st,d,png,tipo) in enumerate(cambi):
        f0=int(round(st*FPS)); nb=max(1,int(round(d*FPS)))
        if f0<pos: f0=pos
        timeline.append((cur,max(0,f0-pos)))   # tiene l'attuale fino all'inizio della transizione
        bl=blend(cur,png,nb,f'{k}',idx,f'p{idx}')
        for b in bl: timeline.append((b,1))
        cur=png; pos=f0+nb
    timeline.append((cur,max(1,nF-pos)))
    return timeline,nF
def componi(pp,idx,pagine):
    keep=pausa_map(pp['da'],pp['a']); f,tot=tmap(keep)
    stati=render_stati(pp,idx,pagine)
    tl,nF=timeline_pezzo(pp,idx,stati,f)
    # pad 0,4 s in testa e in coda
    pad=int(0.4*FPS)
    tl=[(tl[0][0],pad)]+tl+[(tl[-1][0],pad)]
    lst=f'{OUT}/lista_{idx}.txt'
    with open(lst,'w') as fh:
        for png,n in tl:
            if n>0: fh.write(f"file '{png}'\nduration {n/FPS:.6f}\n")
        fh.write(f"file '{tl[-1][0]}'\n")
    m,r=asset_tondo()
    t0=keep[0][0]; off=max(0,t0-1.0)
    vf=[];af=[]
    for i,(p,q) in enumerate(keep):
        vf.append(f"[1:v]trim=start={p-off:.4f}:end={q-off:.4f},setpts=PTS-STARTPTS[v{i}]")
        fi=0.03 if i>0 else 0.0; fo=0.03 if i<len(keep)-1 else 0.0
        a=f"[1:a]atrim=start={p-off:.4f}:end={q-off:.4f},asetpts=PTS-STARTPTS"
        if fi: a+=f",afade=t=in:d={fi}"
        if fo: a+=f",afade=t=out:st={q-p-fo:.4f}:d={fo}"
        af.append(a+f"[a{i}]")
    n=len(keep)
    cat=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[vc]'
    acat=''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[ac]'
    cx,cy=TX_ORIG[0]-30,TX_ORIG[1]-30
    fc=';'.join(vf+af+[cat,acat,
      f"[vc]crop=60:60:{cx}:{cy},scale={TD}:{TD}:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.05:saturation=1.08:gamma=1.02,tpad=start_duration=0.4:stop_duration=0.4:start_mode=clone:stop_mode=clone,format=rgba[tc]",
      f"[tc][2:v]alphamerge[tm]",
      f"[0:v]fps=30,format=rgba[bs]",f"[bs][tm]overlay={TX-TD//2}:{TY-TD//2}:shortest=1[o1]",
      f"[o1][3:v]overlay={TX-75}:{TY-75}:shortest=1,format=yuv420p[vo]",
      f"[ac]highpass=f=80,afftdn=nr=6:nf=-45,adelay=400|400,apad=pad_dur=0.4,aresample=48000[ao]"])
    out=f'{OUT}/pezzo_{idx}.mkv'
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-ss',f'{off:.3f}','-t',f'{keep[-1][1]-off+0.5:.3f}','-i',VIDEO,
         '-loop','1','-framerate','30','-i',m,'-loop','1','-framerate','30','-i',r,'-filter_complex',fc,'-map','[vo]','-map','[ao]',
         '-r','30','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar','48000','-t',f'{tot+0.8:.3f}',out]
    r_=subprocess.run(cmd,capture_output=True,text=True)
    if r_.returncode: print(r_.stderr[-1500:]); raise SystemExit(1)
    return out,tot+0.8,tl
TX_ORIG=(810,439)
if __name__=='__main__':
    piano=json.load(open(f'{W}/piano_prof.json'))
    idx=int(sys.argv[1]); pp=piano[idx]
    import struttura
    pagine=[struttura.PAG[f'D{idx}_{i}'] for i in range(len(pp['slides']))]
    import time;t=time.time()
    out,dur,tl=componi(pp,idx,pagine)
    print(out,round(dur,2),'in',round(time.time()-t),'s')
