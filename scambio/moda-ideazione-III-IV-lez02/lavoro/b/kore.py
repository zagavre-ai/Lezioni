import sys,os,re,json,math,subprocess,glob,unicodedata; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from lib import *
from content import *
S='/tmp/claude-0/s/185325064225/scratchpad'
TAG='moda-ideazione-III-IV-lez02'
VOXD=f'{S}/voci/scambio/{TAG}/vox'; IMGD=f'{S}/voci/scambio/{TAG}/img'
SU='/home/user/Lezioni/kit/suoni'
os.makedirs(W+'/ph',exist_ok=True); os.makedirs(W+'/vt',exist_ok=True); os.makedirs(W+'/vn',exist_ok=True); os.makedirs(W+'/s',exist_ok=True)
TV={x['nome']:x['testo'] for x in json.load(open(f'{S}/voci/scambio/{TAG}/testi_voci.json'))}
def norm(w):
    w=unicodedata.normalize('NFKD',w.lower()); w=''.join(c for c in w if not unicodedata.combining(c)); return re.sub(r'[^a-z0-9]','',w)
def V(name):
    real=os.path.exists(f'{VOXD}/{name}.wav')
    if real:
        vn=f'{W}/vn/{name}.wav'
        if not os.path.exists(vn):
            m=subprocess.run(['ffmpeg','-i',f'{VOXD}/{name}.wav','-af','loudnorm=I=-16:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
            j=json.loads(m[m.rindex('{'):m.rindex('}')+1])
            subprocess.run(['ffmpeg','-v','error','-y','-i',f'{VOXD}/{name}.wav','-af',f"loudnorm=I=-16:TP=-1.5:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000",'-ac','1',vn],check=True)
        tj=f'{W}/vt/{name}.json'
        if not os.path.exists(tj):
            subprocess.run(['python3','/home/user/Lezioni/kit/tools/trascrivi.py',vn,f'{W}/vt/{name}'],check=True,capture_output=True)
        seg=json.load(open(tj)); words=[]
        for s in seg:
            cur=None
            for t,pc in s['parole']:
                if pc.startswith(' ') or cur is None:
                    if cur: words.append(cur)
                    cur=[t,pc.strip()]
                else: cur[1]+=pc
            if cur: words.append(cur)
        return {'path':vn,'dur':dur(vn),'words':words,'real':True}
    ph=f'{W}/ph/{name}.wav'; txt=TV[name]; nw=len(txt.split()); d=nw/2.55+0.4
    if not os.path.exists(ph): subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',ph],check=True)
    ws=txt.split(); words=[[0.2+ i*(d-0.4)/nw, w] for i,w in enumerate(ws)]
    return {'path':ph,'dur':d,'words':words,'real':False}
def tkey(v,key,after=0.0,default=None):
    k=norm(key)[:6]
    for t,w in v['words']:
        if t>=after and norm(w).startswith(k): return t
    return default
def img(name):
    p=f'{IMGD}/{name}.png'
    if os.path.exists(p): return p
    if name.startswith('/'): return name
    ph=f'{W}/ph/{name}.png'
    if not os.path.exists(ph):
        from PIL import Image,ImageDraw
        im=Image.new('RGB',(1376,768),'#EEF3FB'); d=ImageDraw.Draw(im); d.rectangle((40,40,1336,728),outline='#9FB4E0',width=6); im.save(ph)
    return ph
def mix(items,total,out,fadecol=None):
    """items: (wav, start_s, gain_db, fadeout_from)"""
    ins=[];fl=[]
    for i,(p,st,g,*r) in enumerate(items):
        ins+=['-i',p]; f=f'[{i}:a]aresample=48000,aformat=channel_layouts=mono,volume={g}dB'
        if r and r[0] is not None: f+=f',afade=t=out:st={r[0]}:d=1.0'
        f+=f',adelay={int(st*1000)}:all=1[a{i}]'; fl.append(f)
    fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(items)))+f'amix=inputs={len(items)}:normalize=0:duration=longest,atrim=0:{total:.3f},apad=whole_dur={total:.3f}[A]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[A]','-ar','48000','-ac','1',out+'.wav'],check=True)
def finish(vid,wav,name,total,fadecol,fin=0.3,fout=0.3):
    out=f'{W}/s/{name}.mp4'
    vf=f"fade=t=in:st=0:d={fin}:color={fadecol},fade=t=out:st={total-fout:.3f}:d={fout}:color={fadecol}"
    subprocess.run(['ffmpeg','-v','error','-y','-i',vid,'-i',wav,'-vf',vf,'-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',f'{total:.3f}','-shortest',out],check=True)
    return out
TR=(SU+'/trans.wav',0.0,-6)
def mapwords(nw): pass
