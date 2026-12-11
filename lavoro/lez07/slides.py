# Costruisce un pezzo della prof: slide a card sincronizzate + tondo + voce. uso: python3 slides.py NOME [NOME..]
import sys,json,os,subprocess,re
sys.path.insert(0,'.')
from comune import *; from piano import PEZZI
from pw import lancia,sync_playwright
HTML='file://'+os.path.abspath('slide.html'); W='/work/pezzi'; os.makedirs(W,exist_ok=True)
FU=frasi_unite()
YMAX=1005
def slides_di(pg,fa,fb,titolo):
    S=[f for f in FU if f['id']>=fa and f['id']<=fb]
    pg.evaluate(f"setup({json.dumps(dict(kicker=KICK,materia=MAT,pagina=1,titolo=titolo,cards=[],chiavi=[],cerchio=True))})")
    top=pg.evaluate("document.getElementById('col').getBoundingClientRect().top")
    out=[];cur=[];hs=[]
    for f in S:
        h=pg.evaluate("misura(%s)"%json.dumps([bold(f['testo'])]))[0]
        if cur and (len(cur)>=3 or sum(hs)+18*len(hs)+h>YMAX-top): out.append(cur);cur=[];hs=[]
        cur.append(f);hs.append(h)
    if cur: out.append(cur)
    return out
def costruisci(nome,pagina0):
    n,arg,fa,fb=[p for p in PEZZI if p[0]==nome][0]
    titolo=ARGS.get(arg,'') if arg else TITOLO
    cop=(arg==0)
    t_a=newt(src_inizio(fa)); t_b=newt(src_fine(fb)); D_=t_b-t_a
    with sync_playwright() as p:
        br=lancia(p); pg=br.new_page(viewport={'width':1920,'height':1080}); pg.goto(HTML); pg.wait_for_timeout(300)
        sl=slides_di(pg,fa,fb,titolo) if not cop else []
        d=f'{W}/{nome}'; os.makedirs(d,exist_ok=True)
        frames=[]  # (file, durata)
        def shot(k,state,pc):
            fn=f'{d}/{k}.png'
            if not os.path.exists(fn): pg.screenshot(path=fn)
            return fn
        if cop:
            pg.goto('file://'+os.path.abspath('cover.html')); pg.wait_for_timeout(300); pg.evaluate("setCirc(true);render(99)")
            fn=f'{d}/cover.png'; pg.screenshot(path=fn); frames=[(fn,D_)]; clic=[]
        else:
            t=t_a; pag=pagina0; clic=[]
            seq=[]  # (t_inizio, file)
            for si,cards in enumerate(sl):
                pg.evaluate(f"setup({json.dumps(dict(kicker=KICK,materia=MAT,pagina=pag+si,titolo=titolo,cards=[bold(f['testo']) for f in cards],chiavi=chiavi(' '.join(f['testo'] for f in cards)),cerchio=True))})")
                for k,f in enumerate(cards):
                    ts=newt(f['t0']) if f is not None else t
                    ts=max(ts,t_a+0.35)
                    for j in range(5): 
                        pg.evaluate(f"render({k},{(j+1)/6})"); seq.append((ts+j/30,shot(f'{si}_{k}_{j}',None,None)))
                    pg.evaluate(f"render({k},1)"); seq.append((ts+5/30,shot(f'{si}_{k}',None,None)))
            # fotogramma iniziale: titolo senza card
            pg.evaluate(f"setup({json.dumps(dict(kicker=KICK,materia=MAT,pagina=pag,titolo=titolo,cards=[],chiavi=[],cerchio=True))})")
            ini=shot('vuoto',None,None)
            seq=[(t_a,ini)]+seq
            for i,(ts,fn) in enumerate(seq):
                te=seq[i+1][0] if i+1<len(seq) else t_b
                if te-ts>1e-4: frames.append((fn,te-ts))
            # riconcilia durata
            tot=sum(x[1] for x in frames); frames[-1]=(frames[-1][0],frames[-1][1]+(D_-tot))
        br.close()
    open(f'{d}/frames.txt','w').write('\n'.join(f"file '{fn}'\nduration {du:.4f}" for fn,du in frames)+f"\nfile '{frames[-1][0]}'\n")
    out=f'{W}/{nome}.mkv'
    subprocess.run(['ffmpeg','-y','-v','error','-threads','2','-f','concat','-safe','0','-i',f'{d}/frames.txt','-ss',f'{t_a:.3f}','-t',f'{D_:.3f}','-i','/work/prof/prof_clean.mkv','-loop','1','-i','mask.png',
      '-filter_complex','[1:v]crop=266:266:7:7,format=yuv420p[pv];[pv][2:v]alphamerge[c];[0:v]fps=30,format=yuv420p[b];[b][c]overlay=1517:137:shortest=1[v];[1:a]aformat=channel_layouts=stereo,aresample=48000[a]','-map','[v]','-map','[a]','-t',f'{D_:.3f}',
      '-c:v','libx264','-preset','veryfast','-crf','14','-c:a','pcm_s16le',out],check=True)
    return dict(nome=nome,durata=D_,slides=len(sl) if not cop else 0,t_a=t_a,t_b=t_b)
if __name__=='__main__':
    pag0=int(os.environ.get('PAG0','1'))
    for nome in sys.argv[1:]:
        print(json.dumps(costruisci(nome,pag0)),flush=True)
