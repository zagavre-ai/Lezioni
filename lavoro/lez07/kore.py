# Motore delle scene animate con voce Kore (schede bianche a card, schede blu, mappe, copertina)
import sys,json,os,subprocess,bisect
sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from comune import *
from pw import lancia,sync_playwright
H='/home/user/Lezioni/lavoro/lez07/'
VT=json.load(open('/work/dati/vt.json')); T=json.load(open('/work/dati/testi_voci.json'))
SND='/home/user/Lezioni/kit/suoni/'; WK='/work/kore'; os.makedirs(WK,exist_ok=True)
GAIN=json.load(open('/work/dati/vox_gain.json')) if os.path.exists('/work/dati/vox_gain.json') else {}
YMAX=1005; FPS=30
def url(f): return 'file://'+H+f
class Br:
    def __enter__(self):
        self.p=sync_playwright().start(); self.b=lancia(self.p); return self
    def pagina(self,f):
        pg=self.b.new_page(viewport={'width':1920,'height':1080}); pg.goto(url(f)); pg.wait_for_timeout(300); return pg
    def __exit__(self,*a): self.b.close(); self.p.stop()
def inizi(n,off=0.0):
    return [max(0.0,t-off) for t in VT[n]['inizi']]
def encode(nome,frames,D,audio,tail_fade=True):
    """frames: [(file,durata)], audio: [(wav, ritardo_s, gain_db, inizio_taglio_s)]"""
    d=f'{WK}/{nome}'; os.makedirs(d,exist_ok=True)
    open(f'{d}/frames.txt','w').write('\n'.join(f"file '{fn}'\nduration {du:.4f}" for fn,du in frames)+f"\nfile '{frames[-1][0]}'\n")
    cmd=['ffmpeg','-y','-v','error','-threads','2','-f','concat','-safe','0','-i',f'{d}/frames.txt']
    fl=[]
    for i,(w,dl,g,ss) in enumerate(audio):
        cmd+=['-i',w]
        fl.append(f"[{i+1}:a]atrim=start={ss},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume={g}dB,adelay={int(dl*1000)}|{int(dl*1000)}[a{i}]")
    if audio:
        fl.append(''.join(f'[a{i}]' for i in range(len(audio)))+f"amix=inputs={len(audio)}:normalize=0:duration=longest,apad,atrim=0:{D:.3f}[a]")
    else:
        fl.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{D:.3f}[a]")
    cmd+=['-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-vf','fps=30,format=yuv420p','-t',f'{D:.3f}','-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',f'{WK}/{nome}.mkv']
    subprocess.run(cmd,check=True)
def voce(n,delay=0.0,ss=0.0):
    return (f'/work/vox/{n}.wav',delay,GAIN.get(n,0.0),ss)
def jingle(n,delay,g=0.0): return (SND+n+'.wav',delay,g,0)
def frames_eventi(shot,renderfn,D,finestre):
    """finestre: [(inizio,durata)] in cui l'immagine cambia continuamente; fuori il fotogramma e' fermo finche' non cambia lo stato (conteggio confini)"""
    b=sorted({a for a,l in finestre}|{a+l for a,l in finestre}); fr=[];last=None;N=int(round(D*FPS))
    for n in range(N):
        t=n/FPS
        inw=any(a<=t<a+l for a,l in finestre)
        key=('a',n) if inw else ('s',bisect.bisect_right(b,t))
        if key!=last:
            renderfn(t); fn=shot(f'f{n:06d}'); last=key; fr.append([fn,0.0])
        fr[-1][1]+=1/FPS
    return [tuple(x) for x in fr]
# ---------- scheda bianca a card ----------
def slides_gruppi(pg,items,larg,titolo,kicker=KICK,max_card=3):
    pg.evaluate("setup(%s)"%json.dumps(dict(kicker=kicker,materia=MAT,pagina=1,titolo=titolo,cards=[],chiavi=[],cerchio=False,larg=larg)))
    top=pg.evaluate("document.getElementById('col').getBoundingClientRect().top")
    out=[];cur=[];hs=[];lastg=None
    for i,it in enumerate(items):
        h=pg.evaluate("misura(%s)"%json.dumps([it['h']]))[0]
        if cur and (len(cur)>=max_card or it.get('g')!=lastg or sum(hs)+18*len(hs)+h>YMAX-top): out.append(cur);cur=[];hs=[]
        cur.append(i);hs.append(h);lastg=it.get('g')
    if cur: out.append(cur)
    return out
def conta_bianca(br,items,larg,titolo):
    pg=br.pagina('slide.html'); r=len(slides_gruppi(pg,items,larg,titolo)); pg.close(); return r
def bianca(br,nome,titolo,items,tstart,D,pag0,larg=1330,imgs=None,chiavi_on=True,audio=None,kicker=KICK):
    """items: [{'h':html,'g':gruppo}] tstart: tempi di inizio di ogni item (nel video della scena); imgs: {gruppo: file png}"""
    pg=br.pagina('slide.html'); gr=slides_gruppi(pg,items,larg,titolo,kicker)
    d=f'{WK}/{nome}'; os.makedirs(d,exist_ok=True); seq=[]
    def shot(k):
        fn=f'{d}/{k}.png'
        if not os.path.exists(fn): pg.screenshot(path=fn)
        return fn
    def setup(si,cards):
        g=items[gr[si][0]].get('g'); im=(imgs or {}).get(g)
        pg.evaluate("setup(%s)"%json.dumps(dict(kicker=kicker,materia=MAT,pagina=pag0+si,titolo=titolo,cards=cards,
            chiavi=chiavi(' '.join(items[i]['h'] for i in gr[si])) if (chiavi_on and not im) else [],cerchio=False,larg=larg,img=('file://'+im) if im else None)))
    setup(0,[]); seq.append((0.0,shot('vuoto0')))
    for si,idx in enumerate(gr):
        setup(si,[items[i]['h'] for i in idx])
        for k,i in enumerate(idx):
            ts=tstart[i]
            if k==0 and si>0:
                pass
            for j in range(5):
                pg.evaluate(f"render({k},{(j+1)/6})"); seq.append((ts+j/FPS,shot(f's{si}_{k}_{j}')))
            pg.evaluate(f"render({k},1)"); seq.append((ts+5/FPS,shot(f's{si}_{k}')))
    seq.sort(key=lambda x:x[0]); fr=[]
    for i,(ts,fn) in enumerate(seq):
        te=seq[i+1][0] if i+1<len(seq) else D
        if te-ts>1e-4: fr.append((fn,te-ts))
    pg.close(); encode(nome,fr,D,audio or [])
    return dict(nome=nome,dur=D,pagine=len(gr))
# ---------- scheda blu ----------
def blu(br,nome,kicker,titolo,sotto,righe,tt,D,pag,audio,tinizio=0.15):
    pg=br.pagina('blu.html'); d=f'{WK}/{nome}'; os.makedirs(d,exist_ok=True)
    pg.evaluate("setup(%s)"%json.dumps(dict(kicker=kicker,titolo=titolo,sotto=sotto,righe=righe,t=tt,materia=MAT,pagina=pag)))
    def shot(k):
        fn=f'{d}/{k}.png'
        if not os.path.exists(fn): pg.screenshot(path=fn)
        return fn
    fin=[(tinizio,0.9)]+[(t-0.0,0.6) for t in tt]
    fr=frames_eventi(shot,lambda t:pg.evaluate(f"render({t:.4f})"),D,fin)
    pg.close(); encode(nome,fr,D,audio); return dict(nome=nome,dur=D,pagine=1)
# ---------- mappa ----------
def mappa(br,nome,m,tt,D,pag,audio,tail=4.0):
    pg=br.pagina('mappa.html'); d=f'{WK}/{nome}'; os.makedirs(d,exist_ok=True)
    m=dict(m);m['pagina']=pag; pg.evaluate("setMap(%s)"%json.dumps(m,ensure_ascii=False))
    n=len(m['nodi']); ends=tt[1:]+[D]
    steps=[[tt[i+1],max(0.5,ends[i+1 if i+1<len(ends) else i]-tt[i+1]-0.3)] for i in range(n)]
    # nodo i <- frase i+1 (frase 0 = domanda), l'ultima frase finisce a D
    steps=[]
    for i in range(n):
        a=tt[i+1]; b=(tt[i+2] if i+2<len(tt) else D); steps.append([a,b-a-0.1])
    def shot(k):
        fn=f'{d}/{k}.png'
        if not os.path.exists(fn): pg.screenshot(path=fn)
        return fn
    fin=[]
    for a,du in steps: fin+=[(a-0.5,1.2),(a+du+0.1,0.3)]
    fr=frames_eventi(shot,lambda t:pg.evaluate(f"render({t:.4f},{json.dumps(steps)})"),D+tail,fin)
    pg.close(); encode(nome,fr,D+tail,audio); return dict(nome=nome,dur=D+tail,pagine=1)
