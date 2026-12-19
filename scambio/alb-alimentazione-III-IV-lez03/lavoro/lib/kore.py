# scene animate con voce Kore: onset delle frasi dalla trascrizione della voce
import sys, json, subprocess, os, re, html
sys.path.insert(0,'/home/work/lib')
from playwright.sync_api import sync_playwright
from align import norm, sim, tokens
VOX='/home/work/vox'
def dur(w): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',w],capture_output=True,text=True).stdout)
def trascrivi(wav):
    out=wav.replace('.wav','_tr'); 
    if not os.path.exists(out+'.json'): subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',wav,out],check=True,capture_output=True)
    S=json.load(open(out+'.json')); W=[]
    for s in S:
        for t,p in s['parole']:
            if p.startswith(' ') or not W: W.append([t,p.strip()])
            else: W[-1][1]+=p
    return W,' '.join(s['testo'] for s in S)
def onset(lines,W):
    nw=[norm(w) for _,w in W]; res=[]; p0=0
    for L in lines:
        tk=[x for x in (norm(a) for a in L.split()) if len(x)>=3][:3] or [norm(L.split()[0])]
        best=None
        for p in range(p0,len(nw)):
            if all(any(sim(x,nw[min(len(nw)-1,p+q)])>=0.75 for q in range(0,4)) for x in tk[:2]): best=p; break
        if best is None: best=min(p0,len(nw)-1)
        res.append(W[best][0]); p0=best+1
    return res
CSS="""html,body{margin:0;width:1920px;height:1080px;overflow:hidden;font-family:Figtree;color:#0B1530}
body.blu{background:#0B1530}body.bia{background:#fff}
#bg{position:absolute;inset:0}
.blu #bg{background:radial-gradient(circle at 30% 30%,#1c4a9a 0,#0B1530 70%)}
.b{position:absolute;border-radius:50%;background:rgba(255,230,0,.10)}.b2{background:rgba(96,150,230,.16)}
#k{position:absolute;left:100px;top:56px;font:700 26px Figtree;letter-spacing:.18em;color:#2060AF}
.blu #k{color:#FFE600}
#t{position:absolute;left:100px;top:96px;width:1700px;font:800 70px/1.08 "Bricolage Grotesque";color:#2060AF}
.blu #t{color:#fff}
.l{position:absolute;left:100px;box-sizing:border-box;padding:16px 28px;border-radius:16px;font:400 42px/1.35 Figtree;opacity:0}
.bia .l{background:#F4F6FA;border:3px solid #CBD5E1;box-shadow:0 6px 18px rgba(80,90,110,.16)}
.blu .l{background:rgba(255,255,255,.09);border:3px solid rgba(255,255,255,.25);color:#fff}
.l.on{box-shadow:0 0 0 7px #FFE600}.bia .l.on{border-color:#2060AF;background:#fff}.blu .l.on{border-color:#FFE600}
.l b{font-weight:700}
#img{position:absolute;opacity:0;border-radius:18px;object-fit:contain}
#f{position:absolute;left:60px;bottom:22px;font:600 20px Figtree;letter-spacing:.05em;color:#2060AF}.blu #f{color:#9db7e8}
</style>"""
def build(kind,kick,title,lines,img=None,layout='lista',imgs=None):
    if kind=='cap': return build_cap(kick,title,lines,imgs or [img]*len(lines))
    cls='blu' if kind in('pillola','ripasso','copertina') else 'bia'
    n=len(lines)
    if img: left=1000; w=800
    else: left=100; w=1700
    # posizioni: lista verticale uniforme
    top=250; avail=700; hh=min(150,(avail-(n-1)*16)//max(n,1)); fs=42 if n<=6 else (36 if n<=9 else 32)
    ls=''.join(f'<div class="l" id="l{i}" style="top:{top+i*(hh+16)}px;width:{w if not img else 800}px;height:{hh}px;display:flex;align-items:center;font-size:{fs}px;left:{100}px">{html.escape(x)}</div>' for i,x in enumerate(lines))
    im=f'<img id="img" src="file://{img}" style="left:1000px;top:200px;width:800px;height:760px">' if img else ''
    bs=''.join(f'<div class="b {"b2" if i%2 else ""}" id="b{i}" style="width:{60+i*37}px;height:{60+i*37}px"></div>' for i in range(9)) if cls=='blu' else ''
    js="""<script>const e=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};let ST=[];function setSteps(s){ST=s}
function render(t){for(let i=0;i<9;i++){const el=document.getElementById('b'+i);if(!el)break;el.style.left=((i*230+t*(30+i*9))%2200-150)+'px';el.style.top=(900-((t*(22+i*7)+i*190)%1100))+'px'}
 const k=document.getElementById('k'),T=document.getElementById('t');k.style.opacity=e((t-0.1)/0.4);T.style.opacity=e((t-0.2)/0.5);T.style.transform=`translateY(${30*(1-e((t-0.2)/0.5))}px)`;
 const im=document.getElementById('img');if(im){im.style.opacity=e((t-0.3)/0.8);im.style.transform=`scale(${1+0.04*Math.min(t,40)/40})`}
 let act=-1;for(let i=0;i<ST.length;i++){if(t>=ST[i][0])act=i}
 for(let i=0;i<ST.length;i++){const el=document.getElementById('l'+i);const a=ST[i][0];const p=e((t-a)/0.45);el.style.opacity=p;el.style.transform=`translateY(${20*(1-p)}px)`;el.classList.toggle('on',i===act)}}
</script>"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</head><body class="{cls}"><div id="bg"></div>{bs}<div id="k">{html.escape(kick.upper())}</div><div id="t">{html.escape(title)}</div>{ls}{im}<div id="f">SCIENZA E CULTURA DELL\'ALIMENTAZIONE</div>{js}</body></html>'
def scena(kind,kick,title,lines,voce_wav,out,img=None,lead=0.8,coda=1.5,suoni=(),imgs=None,fade=0.4):
    W,_=trascrivi(voce_wav); ons=onset(lines,W); d=dur(voce_wav); tot=lead+d+coda
    steps=[[lead+o,0] for o in ons]
    open('/home/work/kore.html','w').write(build(kind,kick,title,lines,img,imgs=imgs))
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file:///home/work/kore.html'); pg.wait_for_timeout(300); pg.evaluate(f"setSteps({json.dumps(steps)})")
        vid=out.replace('.mp4','_m.mp4')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',vid],stdin=subprocess.PIPE)
        for i in range(int(tot*30)):
            pg.evaluate(f"render({i/30})"); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait(); br.close()
    ins=['-i',vid,'-i',voce_wav]; fl=[f'[1:a]aresample=48000,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04,adelay={int(lead*1000)}|{int(lead*1000)}[v]']; lab=['[v]']
    for j,(sp,st,g) in enumerate(suoni):
        st = st if st>=0 else tot+st
        ins+=['-i',sp]; fl.append(f'[{j+2}:a]aresample=48000,volume={g},adelay={int(st*1000)}|{int(st*1000)}[s{j}]'); lab.append(f'[s{j}]')
    fl.append(''.join(lab)+f'amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{tot:.3f}[a]')
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fl),'-map','0:v','-vf',f'fade=t=in:d={fade},fade=t=out:st={tot-fade:.3f}:d={fade}','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
    os.remove(vid); return tot,steps

def build_cap(kick,title,lines,imgs):
    ims=''.join(f'<img class="im" id="im{i}" src="file://{p}" style="position:absolute;left:80px;top:290px;width:1020px;height:700px;object-fit:contain;opacity:0">' for i,p in enumerate(imgs))
    ls=''.join(f'<div class="cp" id="l{i}">{html.escape(x)}</div>' for i,x in enumerate(lines))
    css=CSS.replace('</style>','')+""".cp{position:absolute;left:1160px;top:300px;width:660px;box-sizing:border-box;padding:26px 32px;border-radius:18px;background:#fff;border:3px solid #2060AF;box-shadow:0 0 0 7px #FFE600;font:500 42px/1.35 Figtree;opacity:0}
</style>"""
    js="""<script>const e=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};let ST=[],IM=[];function setSteps(s){ST=s}
function render(t){const k=document.getElementById('k'),T=document.getElementById('t');k.style.opacity=e((t-0.1)/0.4);T.style.opacity=e((t-0.2)/0.5);T.style.transform=`translateY(${30*(1-e((t-0.2)/0.5))}px)`;
 let act=-1;for(let i=0;i<ST.length;i++){if(t>=ST[i][0])act=i}
 let prevsrc=null;
 for(let i=0;i<ST.length;i++){const el=document.getElementById('l'+i);const a=ST[i][0];const nx=i+1<ST.length?ST[i+1][0]:1e9;const on=t>=a&&t<nx;const p=on?e((t-a)/0.4):0;el.style.opacity=p;el.style.transform=`translateY(${18*(1-p)}px)`;
  const im=document.getElementById('im'+i);const q=on?e((t-a)/0.6):0;im.style.opacity=(on||(t<a&&false))?1:0; if(on){im.style.transform=`scale(${1+0.05*Math.min(1,t/60)})`}}
 if(act<0){const im=document.getElementById('im0');im.style.opacity=e((t-0.3)/0.6)}}
</script>"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</head><body class="bia"><div id="bg"></div><div id="k">{html.escape(kick.upper())}</div><div id="t" style="font-size:58px">{html.escape(title)}</div>{ims}{ls}<div id="f">SCIENZA E CULTURA DELL\'ALIMENTAZIONE</div>{js}</body></html>'
