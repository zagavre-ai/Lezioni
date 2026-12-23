# -*- coding: utf-8 -*-
import json,re,subprocess,os,sys
sys.path.insert(0,'/work/build')
from prof import *
from PIL import Image, ImageDraw, ImageFilter
XF=0.35
def ring():
    p=O+'/ring.png'
    if os.path.exists(p): return p
    S=4; im=Image.new('RGBA',(340*S,340*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.ellipse((30*S,36*S,330*S,336*S),fill=(100,116,139,110)); im=im.filter(ImageFilter.GaussianBlur(9*S))
    d=ImageDraw.Draw(im); d.ellipse((24*S,24*S,324*S,324*S),outline=(255,255,255,255),width=7*S); d.ellipse((17*S,17*S,331*S,331*S),outline=(32,96,175,255),width=4*S)
    im=im.resize((340,340),Image.LANCZOS); im.save(p)
    m=Image.new('L',(280*S,280*S),0); ImageDraw.Draw(m).ellipse((0,0,280*S-1,280*S-1),fill=255); m.resize((280,280),Image.LANCZOS).save(O+'/mask.png'); return p
def paginate(br,cards):
    pg=br.new_page(viewport={'width':1920,'height':1080}); open(O+'/_m.html','w').write(f'<meta charset=utf-8><style>{CSS}</style><div id=x></div>'); pg.goto('file://'+O+'/_m.html'); pg.wait_for_timeout(300)
    for c in cards:
        h=pg.evaluate("h=>{const e=document.createElement('div');e.className='card';e.style.position='relative';e.innerHTML=h;document.getElementById('x').appendChild(e);return e.offsetHeight}",c['h']); c['H']=h
    pg.close(); slides=[];cur=[];tot=0
    for c in cards:
        if cur and (len(cur)>=3 or tot+c['H']+22>780): slides.append(cur);cur=[];tot=0
        cur.append(c);tot+=c['H']+22
    if cur: slides.append(cur)
    return slides
def stato_html(n,slide,k,imgs,page,titolo):
    # slide: lista card; k: indice card corrente
    y=235 if len(titolo)<26 else 250; html=f'<div class="tt">{titolo}</div>'
    for j,c in enumerate(slide[:k+1]):
        cls='on' if j==k else 'dim'; html+=f'<div class="card {cls}" style="top:{y}px">{c["h"]}</div>'; y+=c['H']+22
    if imgs: html+='<div class="imgs">'+''.join(f'<img src="file://{p}" style="max-height:{420 if len(imgs)>1 else 800}px">' for p in imgs)+'</div>'
    html+=colonna(KEY[n])
    return pagina(html,f'{titolo} · la professoressa spiega',page)
def build(n,page0,br):
    A=[a for a in ARG if a['n']==n][0]; cards=cards_topic(n); slides=paginate(br,cards)
    states=[]  # (t_out, html)
    pg=page0
    for si,sl in enumerate(slides):
        for k,c in enumerate(sl):
            t=out_time(n,c['t'])
            ims=[im for im in IMG.get(n,[]) if im[1]<=c['t']+0.01][-2:]
            # una sola immagine se la precedente e' vecchia di oltre 75 s
            ims=[im for im in ims if c['t']-im[1]<90]
            ps=[imgpath(f) for f,_ in ims]
            states.append((t,stato_html(n,sl,k,ps,pg,A['titolo']),si,k))
        pg+=1
    # immagini che entrano a meta' card: stato aggiuntivo
    ev=[]
    for si,sl in enumerate(slides): pass
    # render
    pgw=br.new_page(viewport={'width':1920,'height':1080}); files=[]
    for i,(t,h,si,k) in enumerate(states):
        open(O+'/_s.html','w').write(h); pgw.goto('file://'+O+'/_s.html'); pgw.wait_for_timeout(250); f=f'{O}/st/s{n}_{i:02d}.png'; pgw.screenshot(path=f); files.append(f)
    pgw.close()
    total=P[str(n)]['dur']
    return states,files,total,pg
def compose(n,states,files,total):
    iv=P[str(n)]['iv']; ring()
    ts=[0.0]+[max(0.5,s[0]-0.05) for s in states[1:]]
    # evita tempi non crescenti
    for i in range(1,len(ts)):
        if ts[i]<ts[i-1]+XF+0.1: ts[i]=ts[i-1]+XF+0.1
    inp=[];fc=[]
    for i,f in enumerate(files):
        L=(ts[i+1]-ts[i]+XF) if i<len(files)-1 else (total-ts[i]+0.5)
        inp+=['-loop','1','-framerate','30','-t',f'{L:.3f}','-i',f]
    k=len(files); lab='[0:v]'
    for i in range(1,k):
        fc.append(f'{lab}[{i}:v]xfade=transition=fade:duration={XF}:offset={ts[i]:.3f}[x{i}]'); lab=f'[x{i}]'
    fc.append(f'{lab}format=yuv420p,trim=duration={total:.3f},setpts=PTS-STARTPTS[base]')
    inp+=['-i','/work/prof.mp4','-i',O+'/mask.png','-i',O+'/ring.png']
    vi=k; mi=k+1; ri=k+2
    vs=[];as_=[]
    for j,(a,b) in enumerate(iv):
        fc.append(f'[{vi}:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,crop=60:60:780:407,scale=280:280:flags=lanczos,unsharp=5:5:0.8,eq=contrast=1.05:saturation=1.08:brightness=0.01[pv{j}]')
        fc.append(f'[{vi}:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0,b-a-0.012):.3f}:d=0.012[pa{j}]')
        vs.append(f'[pv{j}]');as_.append(f'[pa{j}]')
    fc.append(''.join(vs)+f'concat=n={len(iv)}:v=1:a=0,format=rgba[pvall]')
    fc.append(f'[{mi}:v]format=gray[mk];[pvall][mk]alphamerge[rd]')
    fc.append(f'[base][{ri}:v]overlay=1500:104:format=auto[b2]')
    fc.append('[b2][rd]overlay=1530:134:shortest=0[vout]')
    fc.append(''.join(as_)+f'concat=n={len(iv)}:v=0:a=1,highpass=f=80,afftdn=nr=6:nf=-50,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:d=0.2,afade=t=out:st={total-0.25:.3f}:d=0.25[aout]')
    out=f'{O}/pz/prof{n}.mp4'
    cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-r','30','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{total:.3f}',out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-1500:]); raise SystemExit(1)
    return out
if __name__=='__main__':
    topics=[int(a) for a in sys.argv[1:]] or [a['n'] for a in ARG]
    meta={}
    if os.path.exists(O+'/meta_prof.json'): meta=json.load(open(O+'/meta_prof.json'))
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        page=1
        for a in ARG:
            n=a['n']
            if n not in topics:
                page=meta.get(str(n),{}).get('page_fine',page); continue
            page=json.load(open(O+'/pagine.json'))[str(n)]
            st,fl,tot,page2=build(n,page,br); out=compose(n,st,fl,tot)
            meta[str(n)]=dict(page_ini=page,page_fine=page2,stati=[(round(s[0],2),s[2],s[3]) for s in st],dur=tot); page=page2
            json.dump(meta,open(O+'/meta_prof.json','w'),indent=1); print('pezzo',n,out,'%.1fs'%tot,len(fl),'stati',flush=True)
        br.close()
