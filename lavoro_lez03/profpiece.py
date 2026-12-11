# Pezzo del docente: slide sincronizzate + tondo + audio pulito. uso: profpiece.py ID S E PAGE0 (tempi pulito, s)
import sys,json,os,subprocess,math
sys.path.insert(0,'/home/user/w/b')
from cfg import *
from playwright.sync_api import sync_playwright
S_=json.load(open('/home/user/w/b/slides.json'))
u2s={u:i for i,s in enumerate(S_) for u in s['units']}
CUT=(910.86,911.50)
def clean(t): return t-(CUT[1]-CUT[0]) if t>=CUT[1] else min(t,CUT[0])
TC={u:clean(T[u]) for u in range(len(T)) if u not in DROP}
def run(pid,s,e,pages):  # pages: dict slide_idx->numero pagina
    W=f'/home/user/w/b/png/{pid}/';os.makedirs(W,exist_ok=True)
    us=sorted([u for u in TC if s-0.3<=TC[u]<e],key=lambda u:TC[u])
    ev=[]  # (t, slide, active, p)
    cur=None;lst=[]
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file:///home/user/w/b/html/slide.html');pg.wait_for_timeout(500)
        def shot(si,a,pr,tag):
            fn=W+f'{tag}.png'
            if not os.path.exists(fn):
                sl=S_[si]
                pg.evaluate("d=>setSlide(d)",{'title':sl['title'],'cards':[card_html(U[x]) for x in sl['units']],'kw':kws([U[x] for x in sl['units']]),'materia':MATERIA,'page':pages[si],'prof':True})
                pg.evaluate(f"setState({a},{pr},false)");pg.screenshot(path=fn)
            return fn
        # sequenza di (tempo, file)
        seq=[]
        first=True
        for u in us:
            si=u2s[u];a=S_[si]['units'].index(u);ta=max(TC[u]-0.2,s)
            if first and TC[u]-0.2<=s+0.01:
                seq.append((s,shot(si,a,1,f's{si}a{a}p4')))
            else:
                if first: # prima del primo parlato: slide con card nascoste
                    seq.append((s,shot(si,-1,0,f's{si}n')))
                for k,pr in enumerate((0.25,0.5,0.75)):
                    seq.append((ta+0.075*k,shot(si,a,pr,f's{si}a{a}p{k}')))
                seq.append((ta+0.225,shot(si,a,1,f's{si}a{a}p4')))
            first=False
        # durate
        lines=[];
        for i,(t,f) in enumerate(seq):
            t2=seq[i+1][0] if i+1<len(seq) else e
            if t2-t>0.001: lines.append((f,t2-t))
        br.close()
    open(W+'list.txt','w').write(''.join(f"file '{f}'\nduration {d:.4f}\n" for f,d in lines)+f"file '{lines[-1][0]}'\n")
    compose(pid,s,e,['-f','concat','-safe','0','-i',W+'list.txt'])

def compose(pid,s,e,inp):
    n=int(round((e-s)*30))
    out=f'/home/user/w/b/clips/{pid}.mkv'
    # audio: clean48 [s,e], dissolvenze 15 ms
    ss=round(s*30)/30;dur=n/30
    srcs=ss if ss<CUT[0] else ss+(CUT[1]-CUT[0])
    dl=(CUT[1]-CUT[0])
    # tondo dal video sorgente (a 30 fps): la pausa tagliata e' tolta con select
    rel0=CUT[0]-srcs; rel1=CUT[1]-srcs
    sel=f",select='lt(t,{rel0:.4f})+gte(t,{rel1:.4f})',setpts=N/30/TB" if (ss<CUT[0]<ss+dur) else ""
    srcdur=dur+(dl if sel else 0)+0.2
    tond=f"[1:v]crop=57:57:781:409{sel},trim=end_frame={n},setpts=PTS-STARTPTS,scale=300:300:flags=lanczos,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.05:saturation=1.06:brightness=0.01,format=gray,format=yuv420p[tt];"
    tond=tond.replace("format=gray,","")
    tond+= "[tt]format=yuva420p[ta];[3:v]format=gray[m];[ta][m]alphamerge[t];"
    aud=f'[2:a]atrim=start={ss}:duration={dur},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={dur-0.015}:d=0.015,pan=stereo|c0=c0|c1=c0[a]'
    fc=tond+'[0:v][t]overlay=1488:158:format=auto,format=yuv420p[v];'+aud
    subprocess.run(['nice','-n','5','ffmpeg','-v','error','-y',*inp,'-ss',f'{srcs:.4f}','-t',f'{srcdur:.3f}','-i','/home/user/w/lez03/Lezione 3 -Seta.mp4','-i','/home/user/w/b/prof/clean48.wav','-loop','1','-i','/home/user/w/b/prof/mask.png',
      '-filter_complex',fc,'-map','[v]','-map','[a]','-r','30','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','16','-c:a','pcm_s16le','-ar','48000',out],check=True)
    print(pid,'ok',n,'fotogrammi',flush=True)
if __name__=='__main__':
    pid,s,e=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
    pages=json.load(open('/home/user/w/b/pages.json'))
    run(pid,s,e,{int(k):v for k,v in pages.items()})
