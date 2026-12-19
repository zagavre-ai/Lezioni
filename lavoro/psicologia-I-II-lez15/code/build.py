import sys,os,json,subprocess,numpy as np,multiprocessing as mp,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scenes import *
OUT=W+'b/seg/'; os.makedirs(OUT,exist_ok=True)
def sigla_scene(name,path):
    d=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],capture_output=True,text=True).stdout
    nf=round(float(d)*30); a=dec(path)[:nf*1600]; a=np.pad(a,(0,max(0,nf*1600-len(a))))
    def gen():
        p=subprocess.Popen(['ffmpeg','-v','error','-i',path,'-vf','fps=30,scale=1920:1080','-frames:v',str(nf),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=10**8)
        last=None
        for i in range(nf):
            r=p.stdout.read(1920*1080*3)
            if len(r)<1920*1080*3: r=last if last is not None else bytes(1920*1080*3)
            last=r; yield np.frombuffer(r,np.uint8).reshape(1080,1920,3)
    return dict(name=name,kind='sigla',frames=nf,audio=a.astype(np.float32),gen=gen)
SEQ=[('SIGLA',),('COVER',),('INTRO',),('ARG',),
 ('TIT',1),('P','D1a'),('A','A1_APPROF'),('P','D1b'),('M','M1'),('M','M6'),('PILL',1),('QUIZ',1),
 ('TIT',2),('P','D2a'),('A','A2_APPROF'),('P','D2b'),('A','A3_APPROF'),('M','M2'),('M','M3'),('PILL',2),('QUIZ',2),
 ('TIT',3),('P','D3a'),('A','A4_APPROF'),('P','D3b1'),('A','A5_APPROF'),('P','D3b2'),('M','M4'),('M','M5'),('M','M8'),('PILL',3),('QUIZ',3),
 ('GL',),('RF',),('M','M7'),('VER',),('SIGF',),('CI',),('COMP',)]
OWN={'TIT','PILL','QUIZ','CI','SIGLA','SIGF','COVER','INTRO','ARG','P'}
def build_all(only=None):
    sc=[]
    for i,s in enumerate(SEQ):
        prev=SEQ[i-1] if i else None; nxt=SEQ[i+1] if i+1<len(SEQ) else None
        tin=prev is not None and (prev[0]=='P' or prev[0] in('SIGF','COVER') or prev[0] in('A','M','GL','RF','VER','COMP')) 
        tout=nxt is not None and nxt[0]=='P'
        k=s[0]
        if only and not (k in only or (len(s)>1 and str(s[1]) in only) or (k+str(s[1] if len(s)>1 else '')) in only): 
            sc.append(None); continue
        if k=='SIGLA': x=sigla_scene('SIGLA',W+'sigla.mp4')
        elif k=='SIGF': x=sigla_scene('SIGF','/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
        elif k=='COVER': x=cover_scene()
        elif k=='INTRO': x=prof_scene('INTRO')
        elif k=='ARG': x=args_scene()
        elif k=='TIT': x=title_scene(s[1],False)
        elif k=='P': x=prof_scene(s[1])
        elif k=='A': x=approf_scene(s[1],tin,tout)
        elif k=='M': x=map_scene(s[1],tin)
        elif k=='PILL': x=pill_scene(s[1])
        elif k=='QUIZ': x=quiz_scene(s[1])
        elif k=='GL': x=gloss_scene(True)
        elif k=='RF': x=ripfin_scene()
        elif k=='VER': x=verifica_scene()
        elif k=='CI': x=compiti_intro()
        elif k=='COMP': x=compiti_scene()
        x['idx']=i; sc.append(x)
    return sc
SC=None
def enc(i):
    x=SC[i]; f=OUT+f's{i:02d}.mp4'
    if os.path.exists(f+'.ok'): return i
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60','-threads','2','-an',f],stdin=subprocess.PIPE)
    first=None;last=None;n=0
    for fr in x['gen']():
        if first is None: first=fr.copy()
        last=fr; p.stdin.write(np.ascontiguousarray(fr).tobytes()); n+=1
    p.stdin.close(); p.wait()
    assert n==x['frames'],(x['name'],n,x['frames'])
    Image.fromarray(first).save(OUT+f's{i:02d}_first.png'); Image.fromarray(last).save(OUT+f's{i:02d}_last.png')
    open(f+'.ok','w').write('ok'); return i
def dissolves(idx):
    for a,b in zip(idx,idx[1:]):
        f=OUT+f'd{a:02d}.mp4'
        if os.path.exists(f+'.ok'): continue
        A=np.array(Image.open(OUT+f's{a:02d}_last.png')).astype(np.float32); B=np.array(Image.open(OUT+f's{b:02d}_first.png')).astype(np.float32)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-g','60','-an',f],stdin=subprocess.PIPE)
        for k in range(12):
            t=(k+1)/13; p.stdin.write(((A*(1-t)+B*t)).astype(np.uint8).tobytes())
        p.stdin.close(); p.wait(); open(f+'.ok','w').write('ok')
if __name__=='__main__':
    mode=sys.argv[1]; only=sys.argv[2:] or None
    SC=build_all(only)
    idx=[i for i,x in enumerate(SC) if x]
    for i in idx: print(i,SC[i]['name'],SC[i]['frames']/30)
    meta=[dict(name=x['name'],kind=x['kind'],frames=x['frames'],voice=x.get('voice'),piece=(list(x['piece'][:3])+[x['piece'][3]]) if x.get('piece') else None,mapkey=x.get('mapkey')) if x else None for x in SC]
    json.dump(meta,open(W+'b/meta.json','w'),default=str); json.dump(sorted(DISP),open(W+'b/disp.json','w'))
    if mode=='dry': sys.exit()
    if mode=='audio':
        for i in idx: np.save(OUT+f'a{i:02d}.npy',SC[i]['audio'])
        sys.exit()
    nw=int(os.environ.get('NW','3'))
    with mp.get_context('fork').Pool(nw) as pool:
        for i in pool.imap_unordered(enc,idx): print('fatto',i,SC[i]['name'],flush=True)
    dissolves(idx)
