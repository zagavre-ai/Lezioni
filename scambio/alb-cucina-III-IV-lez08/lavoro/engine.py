import json,os,re,subprocess,hashlib,unicodedata,math
from playwright.sync_api import sync_playwright
ROOT='/tmp/claude-0/s/954063192707/scratchpad'
SC=os.environ.get('SCDIR',f'{ROOT}/sc'); os.makedirs(SC,exist_ok=True)
VOX=os.environ.get('VOX',f'{ROOT}/vox')   # cartella con NOME.wav (voci Kore)
KIT='/home/user/Lezioni/kit/suoni'
FOOT='LABORATORIO DEI SERVIZI ENOGASTRONOMICI · SETTORE CUCINA · Pagina '
TEXTS={v['nome']:v['testo'] for v in json.load(open(f'{ROOT}/mk/testi_voci.json'))}
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def stem(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9]','',w)[:5]
# ---- voci: durata e parole
def vdur(n):
    f=f'{VOX}/{n}.wav'
    if os.path.exists(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    return max(2.0,len(TEXTS[n].split())/2.55)      # segnaposto stimato
def vwords(n):
    """[(t,parola)] dalla trascrizione della voce reale; stima proporzionale se manca"""
    f=f'{VOX}/{n}.wav'; c=f'{ROOT}/vw/{n}.json'; os.makedirs(f'{ROOT}/vw',exist_ok=True)
    if os.path.exists(f):
        if not os.path.exists(c):
            subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',f,f'{ROOT}/vw/{n}'],check=True,capture_output=True)
            S=json.load(open(c)); W=[]
            for s in S:
                cur=None
                for t,w in s['parole']:
                    if cur is None or w.startswith(' '):
                        if cur: W.append(cur)
                        cur=[t,w.strip()]
                    else: cur[1]+=w
                if cur: W.append(cur)
            json.dump(W,open(c,'w'))
        return json.load(open(c))
    ws=TEXTS[n].split(); d=vdur(n); tot=sum(len(w)+2 for w in ws); t=0; out=[]
    for w in ws: out.append([t,w]); t+=d*(len(w)+2)/tot
    return out
def cue(n,phrase,start_idx=0):
    """tempo in cui la voce n comincia a dire 'phrase'; ritorna (t,indice)"""
    W=vwords(n); ps=[stem(x) for x in phrase.split()][:3]
    for i in range(start_idx,len(W)):
        if all(i+k<len(W) and stem(W[i+k][1])==p for k,p in enumerate(ps)): return W[i][0],i+1
    for i in range(start_idx,len(W)):   # prova solo prima parola
        if stem(W[i][1])==ps[0]: return W[i][0],i+1
    raise Exception(f'cue non trovata {n}: {phrase}')
# ---- rendering stati
class R:
    def __init__(s):
        s.pw=sync_playwright().start(); s.br=s.pw.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox'])
        s.pg=s.br.new_page(viewport={'width':1920,'height':1080}); s.pg.goto(f'file://{ROOT}/mk/scn.html'); s.pg.wait_for_timeout(500)
    def png(s,S):
        h=hashlib.md5(json.dumps(S,sort_keys=True).encode()).hexdigest()[:16]; f=f'{SC}/{h}.png'
        if not os.path.exists(f):
            s.pg.evaluate("S=>draw(S)",S); s.pg.screenshot(path=f,omit_background=True)
        return f
FPS=15
def make(R_,name,dur,state,bg,audio,out):
    """state(t)->dict ; bg='white'|'blue' ; audio=[(file,start,gain)]"""
    try:
        FF=f'{SC}/finals.json'; fin=json.load(open(FF)) if os.path.exists(FF) else {}
        st_=state(max(0,dur-0.7)); st_['_bg']=bg; fin[os.path.basename(out)]=st_; json.dump(fin,open(FF,'w'))
    except Exception as e: print('finals',e)
    if os.path.exists(out): return out
    n=int(round(dur*FPS)); L=[];prev=None
    for i in range(n):
        f=R_.png(state(i/FPS))
        if L and L[-1][0]==f: L[-1][1]+=1/FPS
        else: L.append([f,1/FPS])
    lst=f'{SC}/{name}.txt'
    with open(lst,'w') as fh:
        for f,d in L: fh.write(f"file '{f}'\nduration {d:.4f}\n")
        fh.write(f"file '{L[-1][0]}'\n")
    bgin=['-f','lavfi','-i',f'color=c=white:s=1920x1080:r=30'] if bg=='white' else ['-stream_loop','-1','-i',f'{ROOT}/bg_blue.mp4']
    ins=[];fl=[]
    for k,(f,st,g) in enumerate(audio):
        ins+=['-i',f]; fl.append(f'[{k+2}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,adelay={int(st*1000)}|{int(st*1000)},volume={g}[a{k}]')
    mix=''.join(f'[a{k}]' for k in range(len(audio)))
    fc=';'.join(fl+[f'{mix}amix=inputs={len(audio)}:normalize=0,apad,atrim=0:{dur},afade=t=out:st={dur-0.25:.3f}:d=0.25[A]']) if audio else f'anullsrc=r=48000:cl=stereo,atrim=0:{dur}[A]'
    vf=f"[0:v]fps=30,format=yuva420p[fg];[1:v]fps=30,format=yuv420p[b];[b][fg]overlay=format=auto,fade=t=in:st=0:d=0.3,fade=t=out:st={dur-0.3:.3f}:d=0.3,format=yuv420p[V]"
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst]+bgin+ins+['-filter_complex',vf+';'+fc,'-map','[V]','-map','[A]','-t',f'{dur}','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-sc_threshold','0','-c:a','aac','-b:a','192k','-ar','48000',out]
    subprocess.run(cmd,check=True); return out
